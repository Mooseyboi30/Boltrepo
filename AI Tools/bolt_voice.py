"""BOLT's local Starfall mailbox. No HTTP listener or remote services."""
import argparse
import ctypes
import http.client
import json
import os
import re
from pathlib import Path
import time
import wave

import win32com.client

DATA = Path(r"C:\Program Files (x86)\Steam\steamapps\common\GarrysMod\garrysmod\data\sf_filedata")
MODEL = os.environ.get("BOLT_MODEL", "qwen/qwen3-vl-4b")
MODES = ("Idle", "Follow", "Stay", "Lie down", "Recall", "Wander", "Extended Wander", "Mapwide Wander")
PERSONA = ("You are BOLT, a friendly robot dog in Garry's Mod. Speak in character, "
           "in one or two short plain English sentences, under 180 characters. "
           "Answer the latest message directly. Vary your wording. Skip generic check-in "
           "questions, animal noises and narrated actions. Speak only dialogue. "
           "No markdown, emojis or stage directions. You can talk but cannot perform actions "
           "or see the game. Only the movement mode is provided.")


def clean_reply(raw):
    text = " ".join(raw[:1500].split())
    # Keep emphasized words inside dialogue, e.g. "That was a *big* bump!"
    def unmark(match):
        words = match.group().strip("*_ ")
        if re.search(r"\b(?:sniff|wag|bark|tilt|pant|whin|growl|beep|chirp|nuzzl|perks?|twitch|whirr)\w*\b", words, re.I):
            return " "
        return words
    text = re.sub(r"\*+[^*]+\*+|_[^_]+_", unmark, text)
    text = re.sub(r"\[[^\]]*]|\([^)]*\bsniff\w*\b[^)]*\)", " ", text, flags=re.I)
    text = re.sub(r"\bsniff(?:s|ing)?\b[*_.,!?-]*", " ", text, flags=re.I)
    text = re.sub(r"\bwhat\s*(?:['’]?s|is)\s+going\s+on\b[^.!?]*[.!?]*", " ", text, flags=re.I)
    text = re.sub(r"\s+([,.?!])", r"\1", text)
    if not any(c.isalnum() for c in text):
        return ""
    text = " ".join(text.split())
    return text.lstrip(" *_\"“.,!?-:").rstrip(' *_"”')[:240]


def generate(messages, timeout):
    body = json.dumps({"model": MODEL, "messages": messages,
                       "temperature": 0.65, "max_tokens": 128, "stream": False})
    connection = http.client.HTTPConnection("127.0.0.1", 1234, timeout=timeout)
    try:
        connection.request("POST", "/v1/chat/completions", body, {"Content-Type": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError("LM Studio returned HTTP " + str(response.status))
        text = json.loads(response.read(65536))["choices"][0]["message"]["content"]
        return clean_reply(text)
    finally:
        connection.close()


def ask(prompt, mode, history):
    system = {"role": "system", "content": PERSONA + " Current mode: " + mode}
    user = {"role": "user", "content": prompt}
    started = time.monotonic()
    text = generate([system] + history + [user], 60)
    if not text and time.monotonic() - started < 8:
        # Retry without prior exchanges so the model can break out of a loop.
        system["content"] += " Give a specific spoken answer with no greeting or follow-up question."
        text = generate([system, user], 50)
    if not text:
        choices = ("I'm listening.", "You have my attention.", "I'm all ears.", "Right here.")
        if prompt.startswith("Someone just picked you up."):
            choices = ("Mind the landing!", "My paws are off duty.", "Going up!", "Easy there!")
        elif prompt.startswith(("Someone just bumped you", "A hard shove")):
            choices = ("Watch the paint!", "Whoa!", "Easy on the chassis!", "Hey, careful!")
        text = next(line for line in choices if all(m["content"] != line for m in history[1::2]))
    history.extend((user, {"role": "assistant", "content": text}))
    del history[:-6]
    return text


def speak(text, path):
    voice = win32com.client.Dispatch("SAPI.SpVoice")
    stream = win32com.client.Dispatch("SAPI.SpFileStream")
    stream.Format.Type = 22  # 22.05 kHz, 16-bit mono
    stream.Open(str(path), 3, False)
    try:
        voice.AudioOutputStream = stream
        voice.Rate = 1
        voice.Speak(text, 16)  # SVSFIsNotXML: always read plain text
    finally:
        stream.Close()
    with wave.open(str(path), "rb") as wav:
        if not wav.getnframes() or wav.getnchannels() != 1:
            raise ValueError("Invalid speech file")


def handle(request, folder, history, nearby=None):
    fields = request.split("|", 3)
    if len(fields) != 4:
        return None
    token, action, mode, prompt = fields
    if not (token.isascii() and token.isdigit() and 1 <= len(token) <= 22
            and action in ("ask", "reply", "say", "clear", "nearby", "nearvoice")
            and mode in "01234567" and len(mode) == 1):
        return None
    if action == "clear":
        history.clear()
        if nearby is not None:
            nearby.clear()
        for index in (0, 1):
            try:
                (folder / f"bolt_voice_{index}.wav").unlink(missing_ok=True)
            except OSError:
                pass
        return token + "|info|Conversation cleared."
    if action in ("nearby", "nearvoice"):
        # No private menu exchanges or other players' messages enter this context.
        speaker, separator, prompt = prompt.partition("|")
        if not separator or not speaker.isascii() or not speaker.isdigit() or len(speaker) > 10:
            return None
        history = []
        if nearby is not None:
            now = time.monotonic()
            for key, (expiry, _) in list(nearby.items()):
                if expiry <= now:
                    del nearby[key]
            if speaker in nearby:
                history = nearby.pop(speaker)[1]
            elif len(nearby) >= 16:
                del nearby[next(iter(nearby))]
            nearby[speaker] = (now + 180, history)
        action = "reply" if action == "nearby" else "ask"
    text = " ".join(prompt.split())[:240]
    if not text:
        return None
    if action in ("ask", "reply"):
        try:
            text = ask(text, MODES[int(mode)], history)
        except Exception:
            return token + "|error|Check LM Studio on port 1234 and the loaded model."
        if action == "reply":
            return token + "|reply|" + text
    name = "bolt_voice_" + str(int(token[-1]) % 2)
    try:
        temp = folder / (name + ".part.wav")
        speak(text, temp)
        temp.replace(folder / (name + ".wav"))
    except Exception:
        return token + "|text|" + text
    return token + "|voice|" + text


def serve(folder):
    folder.mkdir(parents=True, exist_ok=True)
    request = folder / "bolt_request.txt"
    reply = folder / "bolt_reply.txt"
    temp = folder / "bolt_reply.part"
    stop = folder / "bolt_voice_stop.txt"
    stop.unlink(missing_ok=True)
    history = []
    nearby = {}
    print("BOLT voice ready. Model:", MODEL, "  Ctrl+C to stop.", flush=True)
    while True:
        time.sleep(0.25)
        try:
            if stop.is_file():
                stop.unlink()
                return
            if not request.is_file():
                continue
            if time.time() - request.stat().st_mtime > 30 or request.stat().st_size > 1024:
                request.unlink()
                continue
            data = request.read_text(encoding="utf-8", errors="replace")
            if not data:
                continue
            request.unlink()
            result = handle(data, folder, history, nearby)
            if result:
                temp.write_text(result, encoding="utf-8")
                temp.replace(reply)
        except OSError:
            time.sleep(0.5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            history = []
            for request in ("100|say|2|BOLT online.", "101|ask|7|What mode are you in?"):
                result = handle(request, Path(folder), history)
                print(result)
                assert "|voice|" in result
            assert len(history) == 2
            assert "|info|" in handle("102|clear|1|", Path(folder), history) and not history
    else:
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateMutexW.restype = ctypes.c_void_p
        mutex = kernel.CreateMutexW(None, False, "Local\\BoltStarfallVoice")
        if not mutex or ctypes.get_last_error() == 183:
            raise SystemExit("BOLT voice is already running.")
        try:
            serve(DATA)
        except KeyboardInterrupt:
            pass
