# BOLT

BOLT is a robot dog for Garry’s Mod. He follows you over stairs, steps around obstacles, and tries to get back on his feet after a fall. You can also explore through his head camera or give him a voice.

**Start with the [Starfall chip](Nextbot/bolt_robot_dog.txt).** You only need StarfallEx to take BOLT for a walk. You can add voice, local AI, and NPC defense later.

[Install](#install-bolt) · [First walk](#take-your-first-walk) · [Camera](#drive-through-the-head-camera) · [Voice](#give-bolt-a-voice) · [Local AI](#set-up-local-ai-on-windows) · [Troubleshooting](#troubleshooting)

## Install BOLT

1. **Check the server.** In a game with StarfallEx enabled, open the spawn menu with **Q** and look for **Starfall - Processor** under Tools. On multiplayer servers you need permission to spawn a processor.
2. **[Download BOLT as a ZIP](https://github.com/Mooseyboi30/Boltrepo/archive/refs/heads/main.zip)** and extract it. Inside `Boltrepo-main` you’ll find `Nextbot` and `AI Tools`. Keep the extracted folder if you plan to use local AI.
3. **Find your game folder.** In Steam, right-click **Garry’s Mod → Manage → Browse local files**. Open `garrysmod`, then `data`, then `starfall`. Create `starfall` and `Nextbot` if they’re missing.
4. **Copy the chip.** Put `bolt_robot_dog.txt` from the extracted `Nextbot` folder here on your PC.

   ```text
   GarrysMod/
   └── garrysmod/
       └── data/
           └── starfall/
               └── Nextbot/
                   └── bolt_robot_dog.txt
   ```

5. **Upload it.** Equip **Starfall - Processor**. Right-click to open the editor, open `Nextbot/bolt_robot_dog.txt`, and leave BOLT as the active tab. Close the editor and left-click a clear patch of flat ground with the tool.
6. **Open the controls.** Allow holograms, mesh, materials, and offscreen rendering for the visuals. Allow HUD, input, and cursor access for the menu. Close the spawn menu and press **E on the processor** or **Shift+B**.

**Updating an existing BOLT?** Replace the file, reopen the updated copy in the editor, then left-click your existing processor with the tool. If you use the Windows helper, stop it before replacing its files and start it again afterward.

## Take your first walk

BOLT starts in **Follow**. Walk a few steps away, then try this quick check.

1. Press **Shift+B → Controls → Stay**. Close the menu and walk away. BOLT should hold his position.
2. Select **Follow** to have him walk back toward you. Try a short staircase or a low prop.
3. Select **Lie down** to fold his legs. Choose **Follow** to get moving again.
4. If he gets stuck or wanders out of sight, stand somewhere open and choose **Recall**. BOLT returns near you and resumes following.

| To try this | Choose in Controls | What to expect |
| --- | --- | --- |
| Explore nearby | **Wander** | Picks destinations 105–260 units from you |
| Explore farther | **Extended** | Picks destinations 330–900 units from you |
| Roam freely | **Mapwide** | Travels without a leash. A HUD marker shows direction and distance |
| Use map paths | **Navmesh** | Uses an existing navigation mesh when available and falls back to local navigation |
| Light the way | **Flashlight** | Cycles through Auto, On, and Off. Auto responds to ambient light |

Open **Paint** to change the shell, trim, and eye colors. Other players see the new scheme too.

## Drive through the head camera

Choose **Controls → Mapwide**. When **Head camera** appears at the bottom of the panel, click it. Allow **Render CalcView** for the camera and **Input Lock Controls** for driving.

| Key | Action |
| --- | --- |
| **R** | Take control or return to automatic roaming |
| **W / S** | Drive forward or backward |
| **A / D** | Turn left or right |
| **Alt** | Release driving controls while staying in the camera |
| **Shift+B** | Exit the camera |

Defense pauses while you drive. To bring BOLT home, exit the camera, press **Shift+B** again, and choose **Recall**.

## Give BOLT a voice

### Try a spoken line first

Open **Shift+B → Voice**, select **Google**, and click **Say**. Type `hello world` and press **Enter**. You should see a bubble above BOLT and hear the line. **Alt** cancels typing and **Stop** cuts off playback.

| Feature | What you need |
| --- | --- |
| **Say** with Google, SAM, or DECtalk | A permitted shared TTS service |
| **Reactions → Quick lines** | A working voice. Pick BOLT up or give him a push to test it |
| **Local** voice | Windows helper and Windows speech. Only you hear it |
| **Ask BOLT**, **Nearby chat**, or **Reactions → LM Studio** | Windows helper and a model running in LM Studio |

Google, SAM, and DECtalk send spoken text to external services. Nearby players can hear shared replies. Select **Local** before asking a private question. Public game chat remains public.

## Set up local AI on Windows

Run the helper on the same PC as Garry’s Mod. Keep the files in [AI Tools](AI%20Tools/) together, outside the Starfall editor.

1. Install Python 3 and LM Studio. In LM Studio, download and load `qwen/qwen3-vl-4b`. If you already have another model, see the [voice guide](AI%20Tools/BOLT%20Voice.md) for the `BOLT_MODEL` setting.
2. Open the extracted **AI Tools** folder in File Explorer. Click the address bar, type `cmd`, and press **Enter**. Run these commands in that window.

   ```bat
   python --version
   python -m pip install pywin32
   ```

3. Check your Steam library location. The helper expects the folder below. If yours differs, edit `DATA` in `bolt_voice.py` and the folder in `Stop BOLT Voice.cmd` to point to your copy of `garrysmod\data\sf_filedata`.

   ```text
   C:\Program Files (x86)\Steam\steamapps\common\GarrysMod\garrysmod\data\sf_filedata
   ```

4. Double-click **Start BOLT Voice.cmd**. Leave the window open. The launcher starts the LM Studio server on `127.0.0.1:1234` and then starts the helper. Look for `BOLT voice ready`.
5. In Garry’s Mod, allow **File Read**, **File Write**, and **BASS Load File**. Choose **Voice → Local → Ask BOLT**, type `what mode are you in`, and press **Enter**. Look for thinking dots, then a reply bubble and spoken answer.

**To chat with nearby players**, tell them their messages will be processed on your PC. Click **Voice → Nearby chat** twice from **Off** to reach **Name only**. Stand near BOLT and type `BOLT, how are you?` in public game chat. **All** accepts public messages within 1,000 units without requiring BOLT’s name. Switch back to **Off** to stop listening.

**To shut down**, run **Stop BOLT Voice.cmd**. This closes the helper and leaves LM Studio running. Start the helper again next time you want AI replies or Local speech.

## Optional NPC defense

The server needs Wiremod and permission to spawn scripted entities and trigger Wire inputs. Open **Defense** to choose a shotgun, SMG, or marksman rifle and a range. Toggle **Controls → Defense** to arm or disarm BOLT. Test in an open area with a clear backdrop. Pellets can hit objects beyond an NPC.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| The editor can’t find the chip | Check the folder tree above. Watch for an extra `Boltrepo-main` folder or a doubled `.txt.txt` extension. |
| The processor appears but BOLT is invisible | Check the console for `BOLT` messages. Free up at least 14 holograms and check hologram, mesh, and material permissions. |
| **Shift+B** does nothing | Close chat and the spawn menu. Enable HUD, input, and cursor permissions, then press **E** on the processor. |
| **Head camera** is missing or **R** won’t work | Choose **Mapwide**, stay alive, and check camera and input permissions. Wait 10 seconds after typing or releasing input before trying again. |
| A bubble appears but there’s no sound | Google and SAM require BASS URL permission for each listener. A server may block SAM. For DECtalk, check server HTTP access, File Write, and BASS Load File. Allow eight seconds between DECtalk lines. |
| The launcher can’t find `lms.exe` | It expects `%USERPROFILE%\.lmstudio\bin\lms.exe`. Start the local server in LM Studio on port 1234, then run `python bolt_voice.py` in the **AI Tools** command window. |
| **Ask BOLT** keeps waiting | With LM Studio running, run `python bolt_voice.py --test` in **AI Tools**. Two lines containing `voice` confirm the model and speech tests passed. If they pass, check the game data path and Starfall file permissions. |
| **Ask BOLT** works but nearby chat doesn’t | Check the listening mode and distance. Use public chat while alive. Some custom chat addons suppress Starfall’s chat event. |

See the [BOLT Voice guide](AI%20Tools/BOLT%20Voice.md) for speech permissions, chat ranges, and conversation memory.
