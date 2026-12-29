# BOLT

BOLT is a physics-driven robot dog for Garry's Mod and StarfallEx. He can follow you, roam the map, climb stairs, jump obstacles and react when players pick him up or push him.

## Spawn BOLT

1. Install StarfallEx on the server. NPC defense also needs Wiremod, SENT spawning and Wire trigger permissions.
2. Copy [bolt_robot_dog.txt](Nextbot/bolt_robot_dog.txt) into `garrysmod/data/starfall/Nextbot/`.
3. Open the chip in the Starfall editor and upload it to a processor near open ground.
4. Press **E** on the processor or **Shift+B** to open the menu. Grant the permissions needed for the features you use.

## Controls

- Choose **Mapwide Wander** for long trips and a HUD marker. Open **Controls → Head camera** to ride along. Press **R** to toggle driving, **W/S** to move, **A/D** to turn, **Alt** to release input and **Shift+B** to leave the camera.
- Use **Paint** to change the shell, trim and eyes. The flashlight has Auto, On and Off settings.
- Use **Defense** to select a weapon and range. Pellets can hit objects beyond the target.
- Under **Voice → Reactions**, pick quick lines, LM Studio or Off. Quick lines are the default.

## Optional Windows voice helper

Shared **Say** and quick lines work without the helper. For AI responses or private Windows speech, keep the files in [AI Tools](AI%20Tools/) together.

1. Install Python 3 and run `python -m pip install pywin32`.
2. For AI replies, install LM Studio and download `qwen/qwen3-vl-4b` or set `BOLT_MODEL` to your model's API identifier.
3. If your Steam library is outside the default Windows location, update the data folder in `bolt_voice.py` and `Stop BOLT Voice.cmd`.
4. Run **Start BOLT Voice.cmd** and leave the window open. The launcher expects the LM Studio CLI at `%USERPROFILE%\.lmstudio\bin\lms.exe`.

Shared voices send speech text to external TTS services. Choose **Local** for owner-only speech. Nearby chat starts off. Tell players before enabling it, since their public messages are processed on the owner's PC.

See the [voice guide](AI%20Tools/BOLT%20Voice.md) for permissions, chat detection and troubleshooting.
