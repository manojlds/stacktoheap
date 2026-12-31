"""Diagrams for src/content/blog/pi-roam-what-roams.mdx. Run: python3 scripts/diagrams/pi-roam-what-roams.py"""
from lib import *

OLD = "#9c9a92"  # where something was before it moved

# 1. The three connections that can change.
def project(x, name):
    return (f'<rect x="{x}" y="110" width="400" height="220" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
            + t(x + 200, 148, name, 24, INK, 700) + t(x + 200, 176, "project", 18, GREY))
b = panel(400, 30, 960, 340, "Roam server", "on dev-box, doesn't move") + project(440, "webshop") + project(920, "infra")
b += box(480, 206, 320, 96, "session", "main and its subagents", stroke=OLD, dash=True, sw=3)
b += box(960, 206, 320, 96, "session", "main and its subagents", stroke=ACC)
b += arrow("M808 254H952") + step(1120, 78, ["3. a session moves to another project"])
b += panel(400, 500, 440, 210, "dev-box", "This device") + panel(920, 500, 440, 210, "build-box", "SSH host")
b += box(440, 580, 360, 96, "commands", "work on dev-box's files", stroke=OLD, dash=True, sw=3)
b += box(960, 580, 360, 96, "commands", "work on build-box's files", stroke=ACC)
b += arrow("M808 628H952") + step(880, 442, ["2. an agent's commands move to another machine, whichever project it is in"])
b += box(40, 110, 250, 100, "laptop", "you, in a browser", stroke=OLD, dash=True, sw=3)
b += box(40, 310, 250, 100, "phone", "you, in a browser", stroke=ACC)
b += arrow("M165 218V302") + step(182, 254, ["1. you move to", "another browser"], "start")
b += arrow("M298 340H392", "k")
write("pi-roam-what-roams-map", 1400, 740, "What roams in Pi Roam",
      "1. You move from the browser on a laptop to one on a phone. 2. An agent's commands move from dev-box to build-box; "
      "the files on each machine stay. 3. A session moves from the project webshop to infra, on the same Roam server.", b)

# 2. The main agent's move there and back, as it ran.
b = panel(40, 30, 1320, 170, "Roam server", "the agent stays here, in the session's worker")
b += box(520, 88, 360, 92, "agent", "one conversation", stroke=ACC)
b += panel(40, 380, 560, 370, "dev-box", "This device") + panel(800, 380, 560, 370, "build-box", "SSH host")
b += arrow("M888 134H1080V452") + step(1100, 270, ["1. moves itself to", "build-box"], "start")
b += box(890, 460, 380, 92, "command", "still running") + arrow("M1080 560V612", "k") + box(890, 620, 380, 92, "command", "finished on build-box")
b += step(1100, 594, ["3. ends where it started"], "start")
b += arrow("M512 134H320V612") + step(340, 270, ["2. I move it back while the", "command is still running"], "start")
b += box(130, 620, 380, 92, "next command", "hostname: dev-box", stroke=ACC) + step(340, 580, ["4. runs on dev-box"], "start")
write("pi-roam-what-roams-move", 1400, 780, "Moving an agent while it runs a command",
      "The agent stays on the Roam server. 1. It moves itself to build-box and runs a command there. 2. It is moved back to "
      "dev-box while that command is running. 3. The command finishes on build-box. 4. The next command runs on dev-box.", b)
