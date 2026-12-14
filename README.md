# FusionCodex

Codex project for parametric Autodesk Fusion design and Blender product renders. Includes three local skills, engineering references, a searchable starter catalogue and a background render test. Uses Fusion's own HTTP MCP server and Blender's Python runtime. No third-party bridge, pip packages or global Codex changes required.

## Start on macOS

Install Git, Python 3.9+, Codex, current Autodesk Fusion with desktop MCP support and Blender (tested with 5.3.1). Sign in to Codex and Fusion. Applications and licences are separate.

```sh
git clone https://github.com/researchsat/fusionCodex.git
cd fusionCodex
python3 tools/setup_project.py --offline
sh tools/codex.sh mcp get autodesk-fusion
```

1. In Fusion open an empty design. Enable **Preferences → General → API → Fusion MCP Server**. Keep it local. [Autodesk instructions](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html).
2. Open this repository as a trusted Codex project and start a new session. The project configuration lives in .codex/config.toml. If your client skips project settings, run `sh tools/codex.sh` here. Set CODEX_BIN to override the CLI path. The launcher passes the endpoint for this session only.
3. Check /mcp and approve the expected local connection. The command above verifies configuration only. Ask Codex to list live Fusion tools and report the active document without editing. If unavailable, check the server setting, port 27182 and client localhost permissions, then restart the session.
4. Try `$fusion-modeling Create a new scratch part, a 40 × 25 × 8 mm plate with named dimensions. Verify one solid, change width to 30 mm and back, check the timeline and export STEP and STL under local-data/plate. Leave existing designs untouched.`
5. Then try `$blender-product-rendering Import the plate STL, verify dimensions in mm and save a studio PNG and .blend under local-data/plate.` Use $fusion-rendering for Fusion stills.

## Local tests and assets

```sh
python3 tools/assembly_catalog.py search enclosure
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python tools/blender_test.py
```

Look for PASS and open preview.png in the printed folder. This creates a separate Blender test block, renders it and reopens the file to check dimensions. It does not test Fusion. On Windows use the Blender executable on PATH and Codex project config.

Run `python3 tools/setup_project.py` with internet for optional checksum-verified starter assets (~66 MB). Keep designs, downloaded assets and client information out of Git. Review staged changes before sharing.

## Provenance

Adapted from [mattward5500/fusion-modeling-agent](https://github.com/mattward5500/fusion-modeling-agent/tree/85ca304ea9516c0cbfc609aea3d97658f9478316) under the included MIT licence. The catalogue is a shortlist. Autodesk Gallery geometry is subject to separate non-commercial research terms. Use original or appropriately licensed geometry for commercial designs. Review external asset terms separately.
