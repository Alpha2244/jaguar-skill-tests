# Jaguar skill tests

One folder per skill under tests/. Same flow every time:
1. Put the prompt in prompt.txt and give it to Claude Code (with that skill installed).
2. Save the script Claude writes into the test folder.
3. Push to GitHub, then Actions -> "Render test" -> Run workflow.
4. Download `result-video`, watch it, fill in checklist.md.

Notes
- Runs headless (no MCP). Blender 3.6.5, Workbench, 854x480.
- Use a PUBLIC repo for free Actions minutes.
- Test 01 uses a sphere as the jaguar stand-in. Swap in your .glb later.
