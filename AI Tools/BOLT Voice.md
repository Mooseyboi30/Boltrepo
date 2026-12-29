# BOLT Voice

Shared **Say** works without the helper. For **Nearby chat**, **Ask BOLT** or private Windows speech, run **Start BOLT Voice.cmd** after restarting Windows. Leave the window open. The launcher starts LM Studio on 127.0.0.1 port 1234 and runs the local helper. Use **Stop BOLT Voice.cmd** to close the helper, including a background copy. This leaves LM Studio running. An in-progress request can take up to a minute to finish.

Reupload `Nextbot/bolt_robot_dog.txt` in Garry's Mod. Enable HUD, input, cursor, input locking, file read/write and local BASS playback when requested. Use **Shift+B → Voice**.

- **Say** speaks a typed line with the voice selected below the input field.
- **Reactions** cycles between quick lines (default), LM Studio and Off for pickups, bumps and hard shoves. BOLT skips reactions during speech or a pending reply. AI replies filter sniffing and routine “what’s going on” questions before display and speech. **Say** keeps your own wording.
- **Ask BOLT** sends your question and BOLT's movement mode to the local model. BOLT displays the answer and speaks it using the selected voice. Shared voices send the answer to the server and public TTS service. Avoid private questions because the answer can repeat them.
- **Enter** submits up to 200 typed characters. Shared speech is limited to 200 UTF-8 bytes. **Alt** cancels. Starfall normally requires ten seconds between input locks, shared with driving.
- **Stop** silences playback and ignores an incoming response. An already submitted LM Studio request can still finish.
- **Clear memory** resets the last three exchanges held in helper memory, replaces the last response and attempts to remove both cached audio files. This does not clear LM Studio's own logs.

## Nearby chat

In **Shift+B → Voice**, click **Nearby chat** to cycle **Off → All → Name only → Off**. All accepts public messages within 1,000 units of BOLT, including your own. Name only requires the word BOLT, ignoring capitalization. A message wrapped in asterisks has a 300-unit detection range. This limits detection only. Shared replies can still be heard up to 1,000 units away.

Team chat, dead players, empty lines and commands starting with !, /, ~ or @ are skipped. The owner's chat-box hooks show a listening indicator while typing. Only a server-confirmed public message triggers a reply. A custom chat addon that suppresses Starfall's server PlayerChat event may prevent detection.

Messages go to the owner's local LM Studio helper. Let other players know when listening is enabled. Each speaker gets up to three recent exchanges, separate from the menu and other players. Context expires after three minutes of inactivity, with up to 16 speakers. **Clear memory** resets all histories. BOLT keeps at most one recent follow-up while busy. Use **Off** to stop listening.

The helper uses Python 3, pywin32, Windows SAPI and the installed `qwen/qwen3-vl-4b` model. For a different local model, set the environment variable `BOLT_MODEL` to its LM Studio API identifier before starting the helper. If automatic loading is disabled, load the model in LM Studio. No model output is executed.

## Voice choices

**Google** is the default. Google and **SAM** send spoken text to nearby listeners, who need BASS URL permission for the chosen service. SAM may be blocked by the server whitelist. **DECtalk** uses one server HTTP request to tts.cyzon.us every eight seconds at most. The server sends the WAV to listeners, who need File Write and BASS Load File. See MULTI_VOICE_TTS.md for service usage limits. Shared voices follow BOLT within 1,000 units. The owner can also listen from farther away. The server needs Find permission to locate other players. No separate TTS chip is required.

**Local** uses Windows speech for the owner only. Select it before submitting anything private. The helper processes one request at a time. Its request, latest response and two rotating WAV files live in `garrysmod/data/sf_filedata` under the `bolt_` prefix. Other chips with local file permissions could access these files. Avoid sensitive messages. No microphone, camera frames or API keys are used.

To test both the model and speech synthesis, run `python bolt_voice.py --test` in this folder while LM Studio's server is running.
