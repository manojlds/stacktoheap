"""Diagrams for src/content/blog/pi-roam-plugins.mdx. Run: python3 scripts/diagrams/pi-roam-plugins.py"""
import base64

from lib import *

MONO = "middle", True


def lines(x, y, items, size=19, fill=INK, gap=30, anchor="start", mono=False, weight=400):
    return "".join(t(x, y + i * gap, s, size, fill, weight, anchor, mono) for i, s in enumerate(items))


def plain(x, y, w, h, stroke=INK, fill="#ffffff", dash=False, sw=4, rx=16):
    d = ' stroke-dasharray="12 9"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


# 1. The layers: Chord and Durable, Roam's base, the API line, 44 built-in plugins and yours.
BUILT_IN = (
    "sign-in chrome things host-bridge control runner "
    "agent-to-agent auth backup canvas coding commands context debug docs environments files git harness home "
    "html-widgets layout markdown-documents mcp mentions model-tools onboarding ports preferences prompt providers "
    "public-address radius search secrets sessions shell-env ssh subagents terminals tools transcript translations vcs"
).split()
assert len(BUILT_IN) == 44
b = t(40, 50, "Plugins", 28, INK, 700, "start") + t(160, 50, "44 built in, 259,000 lines, plus yours", 20, GREY, 400, "start")
for i, name in enumerate(BUILT_IN + ["your plugin"]):
    x, y = 40 + (i % 8) * 166, 74 + (i // 8) * 52
    need, mine = i < 6, name == "your plugin"
    b += plain(x, y, 156, 42, ACC if need or mine else LINE, "#e6f3f4" if need else "#ffffff", mine, 3, 9)
    b += t(x + 78, y + 27, name, 13, ACC if need or mine else INK, 700 if need or mine else 400, *MONO)
b += plain(884, 340, 26, 26, ACC, "#e6f3f4", False, 3, 6) + t(922, 360, "the six the base can't run without", 19, GREY, 400, "start")
b += f'<line x1="40" y1="414" x2="1360" y2="414" stroke="{ACC}" stroke-width="5"/>'
b += t(40, 448, "/v1", 24, ACC, 700, "start", True) + t(96, 448, "the versioned API: the only way down, for built-ins and for yours", 20, ACC, 700, "start")
b += plain(40, 474, 650, 116) + t(365, 522, "Roam's base", 26, INK, 700) + t(365, 556, "processes, sockets, config, plugin loading, the API", 19, GREY)
b += plain(710, 474, 650, 116) + t(1035, 522, "The things layer", 26, INK, 700) + t(1035, 556, "places, things, people, roles, one store", 19, GREY)
b += plain(40, 612, 650, 116, "none", BEIGE) + t(365, 660, "Chord", 26, INK, 700) + t(365, 694, "live objects, links, registries, reload", 19, GREY)
b += plain(710, 612, 650, 116, "none", BEIGE) + t(1035, 660, "Pi Durable", 26, INK, 700) + t(1035, 694, "conversations, tasks and scripts that survive a crash", 19, GREY)
write("pi-roam-plugins-layers", 1400, 760, "The layers of Pi Roam",
      "At the bottom, two libraries: Chord, with live objects, links, registries and reload, and Pi Durable, with "
      "conversations, tasks and scripts that survive a crash. On them, Roam's base, with processes, sockets, config, plugin loading "
      "and the API, and the things layer, with places, things, people, roles and one store. A line marks the versioned "
      "API /v1, the only way down. Above it are the 44 built-in plugins, six of them marked as required: sign-in, "
      "chrome, things, host-bridge, control and runner. Your plugin sits among them.", b)

# 2. One plugin folder, three processes.
b = panel(40, 30, 1320, 190, "demo.board", "one folder, one file per process")
b += chip(80, 98, "server.ts", "once per Pi", w=290, stroke=ACC, col=ACC)
b += chip(555, 98, "worker.ts", "one per session", w=290, stroke=ACC, col=ACC)
b += chip(1030, 98, "web.tsx", "one per browser tab", w=290, stroke=ACC, col=ACC)
for x in (225, 700, 1175):
    b += arrow(f"M{x} 190V292")
b += t(715, 252, "esbuild makes one script per file", 18, GREY, 400, "start")
for x, name, sub, who, does in (
    (40, "Server process", "one per Pi", "acts as the server, trusted", ["Gets tasks from the channel", "Decides who may call what", "Keeps the claims"]),
    (515, "Session worker", "one per session", "acts as the session's agent", ["Gives the agent tools:", "tasks, thread, add, claim,", "reply and complete"]),
    (990, "Page", "one per tab", "acts as the signed-in person", ["Draws the columns", "and moves the cards"]),
):
    b += plain(x, 300, 370, 250)
    b += t(x + 185, 346, name, 26, INK, 700) + t(x + 185, 374, sub, 18, GREY)
    b += lines(x + 185, 420, does, 19, INK, 29, "middle")
    b += t(x + 185, 526, who, 18, ACC, 700)
b += arrow("M470 425H508", "k") + arrow("M455 425H417", "k") + t(462, 404, "IPC link", 18, INK, 700)
b += arrow("M700 610H1175V558", "k") + arrow("M700 610H225V558", "k") + t(700, 642, "WebSocket link", 18, INK, 700)
b += plain(40, 700, 1320, 92, ACC, "#e6f3f4", False, 3)
b += t(70, 754, "contract.ts", 24, ACC, 700, "start", True)
b += t(270, 740, "Data only: the board's name, version, state, methods and permissions.", 20, INK, 400, "start")
b += t(270, 768, "All three files import it, so all three agree on what a board is.", 20, INK, 400, "start")
write("pi-roam-plugins-facets", 1400, 820, "One plugin in three processes",
      "The folder demo.board has one file per process: server.ts, worker.ts and web.tsx. esbuild makes one script from "
      "each. server.ts runs in the server process, once per Pi, as trusted code: it gets the tasks from the Vercel Board channel, decides who may "
      "call what and keeps the claims. worker.ts runs in each session's worker as that session's agent, and "
      "gives it the tools tasks, thread, add, claim, reply and complete. web.tsx runs in each browser tab as the signed-in person and draws the "
      "columns and moves the cards. Workers reach the server over IPC and pages over a WebSocket. A fourth file, "
      "contract.ts, is data only and is imported by all three.", b)

# 3. One object, two callers.
b = box(40, 70, 320, 130, "Ann, in a browser", "Participant")
b += box(40, 330, 320, 130, "A session's agent", "Viewer")
b += panel(620, 30, 420, 470, "Server", "")
b += plain(650, 90, 360, 210, ACC)
b += t(830, 134, "Permission check", 25, ACC, 700)
b += t(830, 178, "Viewer: read", 18, INK, 400, *MONO) + t(830, 208, "Participant: read, work", 18, INK, 400, *MONO)
b += t(830, 254, "the kind's rules, from contract.ts", 17, GREY)
b += plain(650, 370, 360, 100) + t(830, 414, "Board object", 25, INK, 700) + t(830, 446, "one channel's tasks", 19, GREY)
b += arrow("M830 300V362") + t(846, 338, "allowed", 18, ACC, 700, "start")
b += box(1130, 355, 230, 130, "Vercel Board", "over HTTP")
b += arrow("M1010 420H1122", "k")
b += arrow("M360 110H642") + step(500, 94, ["1 add a task"])
b += arrow("M650 160H368", "g", True) + t(500, 190, "2 every open page", 18, GREY, 700) + t(500, 214, "gets the new task", 18, GREY, 700)
b += arrow("M360 370H470V270H642", "r") + t(556, 258, "3 claim", 21, RED, 700)
b += arrow("M650 290H520V430H368", "r", True) + t(500, 470, "4 refused: it may", 18, RED, 700) + t(500, 494, "read, not work", 18, RED, 700)
write("pi-roam-plugins-object", 1400, 530, "One object, two callers",
      "1. Ann, a Participant, adds a task from her browser. The server checks the permissions declared in contract.ts, "
      "where a Viewer may read and a Participant may read and work on tasks, and lets the call through to the board "
      "object, which makes the task on Vercel Board over HTTP. 2. Every open page gets the new task. 3. A session's "
      "agent, only a Viewer here, tries to claim a task on the same object. 4. The call is refused: it may read, not work.", b)

# 4. A registry.
b = t(190, 44, "Contributors", 22, GREY, 700)
for y, name, sub in ((70, "pi.files", "the Files pane"), (200, "pi.vcs", "the Changes pane"), (330, "your plugin", "a pane of your own")):
    mine = name.startswith("your")
    b += plain(40, y, 300, 100, ACC if mine else INK, "#ffffff", False)
    b += t(190, y + 44, name, 22, ACC if mine else INK, 700, *MONO) + t(190, y + 74, sub, 18, GREY)
    b += arrow(f"M340 {y+50}H{452 if y == 200 else 400}" + ("" if y == 200 else f"V{235 if y < 200 else 265}H452"), "c" if mine else "k")
b += panel(460, 70, 500, 360, "SessionParts", "owned by pi.transcript")
b += row(490, 145, 440, "pi.files", "its parts", "done") + row(490, 200, 440, "pi.vcs", "its parts", "done") + row(490, 255, 440, "your plugin", "its parts", "pending")
b += t(710, 344, "compose(table) → value", 21, ACC, 700, *MONO)
b += t(710, 376, "written by the registry's owner, which", 18, GREY) + t(710, 402, "decides order, conflicts and defaults", 18, GREY)
b += arrow("M960 250H1062") + box(1070, 185, 290, 130, "A session's screen", "draws every part")
b += t(700, 480, "A plugin that is turned off takes its entry with it, and the value is composed again.", 20, INK)
write("pi-roam-plugins-registry", 1400, 510, "How a registry works",
      "Three contributors each add parts to the registry SessionParts: pi.files adds the Files pane, pi.vcs the "
      "Changes pane, and your plugin a pane of its own. The registry keeps a table with one entry per contributor. "
      "Its owner, pi.transcript, supplies a compose function that turns the table into one value and decides order, "
      "conflicts and defaults. A session's screen draws every part of that value. A plugin that is turned off takes "
      "its entry with it, and the value is composed again.", b)

# 5. The map of surfaces.
COLS = (
    ("server.ts", "what exists", [
        ("New kinds of thing", "thingServer"), ("New kinds of place", "workspaceServer"),
        ("One contract, many kinds", "thingInterface"), ("HTTP routes under /x/", "Http"),
        ("Sign-in methods", "SignInProviders"), ("Machines to work on", "MachineHosts"),
        ("Model providers", "ModelProviderTypes"), ("Secret storage", "VaultBackends"),
        ("Config files", "configFile"), ("How workers are run", "WorkerRunners")]),
    ("worker.ts", "what the agent is and does", [
        ("Tools on a kind", "thingTools"), ("Tools while a thing applies", "thingHarness"),
        ("Prompt sections", "part.prompt"), ("Gates before a tool runs", "hooks"),
        ("Durable background tasks", "part.tasks"), ("Where commands run", "part.env"),
        ("Model providers", "part.providers"), ("Always-on extensions", "HarnessPlugins"),
        ("What an @mention expands to", "thingMention"), ("Rewriting a /message", "SlashRewrites")]),
    ("web.tsx", "what people see", [
        ("A page for a kind", "thingPage"), ("A view of a place", "workspaceView"),
        ("A whole app", "appView"), ("Built-in components", "Components"),
        ("Sidebar groups and actions", "CodingRailSections"), ("Composer buttons", "ComposerParts"),
        ("Session header and side panes", "SessionParts"), ("How a tool call looks", "toolCard"),
        ("How a file type opens", "fileViewer"), ("Commands and keys", "command"),
        ("Languages and wording", "Translations"), ("The root of the page", "PageRoot")]),
)
b = ""
for i, (name, sub, items) in enumerate(COLS):
    x = 30 + i * 454
    b += plain(x, 30, 432, 710, "none", BEIGE, rx=20)
    b += t(x + 26, 78, name, 26, ACC, 700, "start", True) + t(x + 26, 108, sub, 19, GREY, 400, "start")
    for j, (what, how) in enumerate(items):
        y = 130 + j * 49
        b += plain(x + 16, y, 400, 43, LINE, "#ffffff", False, 2, 8)
        b += t(x + 28, y + 27, what, 16, INK, 700, "start") + t(x + 406, y + 27, how, 13, ACC, 400, "end", True)
write("pi-roam-plugins-surfaces", 1400, 770, "The plugin surfaces of Pi Roam",
      "Three columns, one per file. "
      + " ".join(f"{n}, {s}: " + "; ".join(f"{a} ({h})" for a, h in items) + "." for n, s, items in COLS), b)

# 6. The three ways into a page.
b = ""
for i, (title, sub) in enumerate((("1. Replace", "the page decides when"), ("2. Add at a place", "the place's owner decides"), ("3. Declare in place", "your component decides"))):
    x = 40 + i * 450
    b += t(x + 210, 50, title, 27, ACC, 700) + t(x + 210, 80, sub, 19, GREY)
    b += plain(x, 104, 420, 330, INK, "#ffffff", False, 3)
    b += f'<path d="M{x} 154H{x+420}M{x+130} 154V434" stroke="{LINE}" stroke-width="3"/>'


def block(x, y, w, h, s, mine=False):
    return plain(x, y, w, h, ACC if mine else LINE, "#e6f3f4" if mine else BEIGE, False, 3, 7) + t(x + w / 2, y + h / 2 + 6, s, 15, ACC if mine else GREY, 700 if mine else 400)


b += block(52, 114, 396, 30, "title bar") + block(52, 384, 106, 38, "your foot", True) + block(52, 168, 106, 34, "sessions") + block(52, 210, 106, 34, "sessions") + block(184, 168, 262, 254, "session")
b += block(502, 114, 396, 30, "title bar") + block(502, 168, 106, 34, "projects") + block(502, 210, 106, 34, "your group", True) + block(502, 252, 106, 34, "archive") + block(502, 384, 106, 38, "foot") + block(634, 168, 262, 254, "session")
b += block(952, 114, 230, 30, "title bar") + block(1194, 114, 154, 30, "your button", True) + block(952, 168, 106, 34, "sessions") + block(952, 384, 106, 38, "foot") + block(1084, 168, 262, 254, "your view", True)
b += arrow("M1270 168V152")
for x, code, note in ((250, "componentOf(…, { replaces: true })", "gets the part's data, or its built-in"), (700, "contribute(CodingRailSections, …)", "gets what the slot passes"), (1150, "&lt;TitleBarItem&gt;", "keeps its own state")):
    b += t(x, 474, code, 16, INK, 700, *MONO) + t(x, 504, note, 18, GREY)
write("pi-roam-plugins-page", 1400, 530, "Three ways to change a page",
      "1. Replace: your foot is drawn in place of the sidebar's built-in foot, wherever the page draws that part. It "
      "gets the part's data, or the built-in to wrap. 2. Add at a place: your group is one more entry in the sidebar, "
      "between projects and the archive, and its owner decides the order. 3. Declare in place: your view renders a "
      "button that shows in the title bar for as long as the view is mounted.", b)

# 7. A rollout, and one where the server's new code throws.
b = ""
for y, label, bad in ((40, "A good edit", False), (330, "The server file throws", True)):
    b += t(40, y + 12, label, 25, RED if bad else INK, 700, "start")
    b += box(40, y + 50, 210, 130, "Build", "changed files only")
    b += arrow(f"M250 {y+115}H322")
    b += box(330, y + 50, 300, 130, "1 Server", "keeps the old code" if bad else "new code", stroke=RED if bad else ACC, tcol=RED if bad else ACC)
    b += arrow(f"M630 {y+115}H692")
    b += box(700, y + 50, 300, 130, "2 Session workers", "new code", stroke=ACC)
    b += arrow(f"M1000 {y+115}H1062")
    b += box(1070, y + 50, 290, 130, "3 Pages", "new code", stroke=ACC)
b += t(40, 260, "Same process, same open page. The column got its new name and the session kept its task.", 20, INK, 400, "start")
b += t(40, 550, "Nothing went down, but the page now runs newer code than the server behind it.", 20, RED, 700, "start")
write("pi-roam-plugins-apply", 1400, 580, "What pi-roam apply does",
      "Top, a good edit: the changed files are built, then the server takes the new code, then the running session "
      "workers, then the open pages. The process and the open page stayed the same, the column got its new name "
      "and the session kept its task. Bottom, the server file throws: the server keeps its old code while the later "
      "steps take the new code, so the page runs newer code than the server.", b)

# 8. Who draws what, over a real screenshot (public/images/pi-roam-plugins-start.png, 2560x1600 at 2x).
shot = base64.b64encode((IMAGES / "pi-roam-plugins-start.png").read_bytes()).decode()
SX, SY, SC = 250, 30, 900 / 1280
b = f'<image x="{SX}" y="{SY}" width="900" height="562.5" href="data:image/png;base64,{shot}"/>'
b += plain(SX, SY, 900, 562.5, INK, "none", False, 3, 4)


def tag(side, y, name, px, py):
    """A label at the left or right edge with a line to (px, py), given in the screenshot's CSS pixels."""
    tx, ty = SX + px * SC, SY + py * SC
    x, end = (20, 220) if side == "l" else (1180, 1180)
    return (f'<path d="M{end} {y+17}L{tx:.0f} {ty:.0f}" stroke="{ACC}" stroke-width="2.5" fill="none"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="5" fill="{ACC}"/>'
            + plain(x, y, 200, 34, ACC, "#ffffff", False, 3, 8) + t(x + 100, y + 23, name, 16, ACC, 700, *MONO))


for i, (name, py) in enumerate((("pi.coding", 20), ("pi.harness", 168), ("pi.prompt", 200), ("pi.mcp", 232), ("pi.sessions", 296),
                                ("pi.backup", 360), ("pi.radius", 392), ("pi.environments", 424), ("pi.public-address", 456), ("pi.secrets", 488))):
    b += tag("l", 30 + i * 40, name, 12, py)
b += tag("r", 34, "pi.chrome", 1265, 34)
b += tag("r", 240, "pi.transcript", 1185, 340)
b += tag("r", 310, "pi.providers", 524, 410)
b += tag("r", 380, "pi.onboarding", 880, 459)
write("pi-roam-plugins-who-draws-what", 1400, 622, "Which plugin draws what on Roam's start screen",
      "A screenshot of Roam's coding app with labels for the plugin behind each part: pi.coding for the app and its "
      "sidebar, pi.harness for the agent tools, pi.prompt for AGENTS.md files, skills and "
      "prompt templates, pi.mcp for mcp.json, pi.sessions for session defaults, pi.backup, pi.radius, pi.environments "
      "for this device, pi.public-address, pi.secrets for the vault, pi.chrome for the title bar, pi.transcript for "
      "the message box, pi.providers for the model picker and pi.onboarding for the Show me around button.", b)

# 9. Roam's terms, each where it belongs.
def term(x, y, s, anchor="start"):
    return t(x, y, s, 22, ACC, 700, anchor)


def thing(x, y, name, kind, mine=False, w=190):
    return (plain(x, y, w, 62, ACC if mine else LINE, "#e6f3f4" if mine else "#ffffff", False, 3, 10)
            + t(x + w / 2, y + 27, name, 18, INK, 700) + t(x + w / 2, y + 49, kind, 15, GREY))


b = term(40, 52, "Parties") + t(40, 78, "who can be given a role", 17, GREY, 400, "start")
for y, who, role in ((110, "You", "owner"), (222, "Ann", "Viewer here"), (334, "A session's agents", "Editor of their session")):
    b += plain(40, y, 230, 84) + t(155, y + 36, who, 20, INK, 700) + t(155, y + 64, role, 17, GREY)
b += arrow("M270 264H332") + t(301, 248, "role", 18, ACC, 700)
b += plain(340, 20, 1020, 640, INK, "#ffffff", False, 4, 22)
b += term(366, 58, "Your Pi") + t(462, 58, "the Roam server you run", 17, GREY, 400, "start")
b += plain(364, 78, 972, 560, "none", BEIGE, rx=18)
b += term(390, 116, "Global") + t(476, 116, "the top place; its things apply everywhere", 17, GREY, 400, "start")
b += thing(390, 134, "House rules", "Instructions") + thing(596, 134, "Model sign-in", "Model provider")
b += thing(802, 134, "build-box", "SSH host") + t(1012, 172, "things, each of a kind", 18, ACC, 700, "start")
b += plain(390, 220, 920, 396, LINE, "#ffffff", False, 3, 16)
b += term(414, 258, "Project") + t(500, 258, "a place in Global", 17, GREY, 400, "start")
b += thing(414, 276, "Launch plan", "Document") + thing(620, 276, "Sales chart", "Widget")
b += plain(414, 362, 872, 230, ACC, BEIGE, False, 3, 14)
b += term(438, 400, "Session") + t(530, 400, "a place with its own agents and its own worker process", 17, GREY, 400, "start")
b += thing(438, 420, "Sketch", "Board", True) + thing(644, 420, "Notes", "Document")
b += plain(850, 420, 410, 62, INK, "#ffffff", False, 3, 10) + t(1055, 447, "Main agent and subagents", 18, INK, 700) + t(1055, 469, "each in its own conversation", 15, GREY)
b += plain(438, 508, 822, 60, LINE, "#ffffff", True, 3, 10)
b += term(460, 545, "Location") + t(562, 545, "This device, /home/me/shop", 17, INK, 400, "start", True)
b += t(1240, 545, "a machine and a folder on it", 16, GREY, 400, "end")
b += plain(40, 440, 230, 220, ACC, "#e6f3f4", False, 3, 16)
b += term(60, 474, "Plugin") + t(60, 502, "pi.canvas", 18, INK, 400, "start", True) + t(60, 527, "adds the kind Board", 16, GREY, 400, "start")
b += t(60, 566, "Facets", 18, ACC, 700, "start") + t(130, 566, "one per process", 15, GREY, 400, "start")
b += lines(60, 592, ["server.ts", "worker.ts", "web.tsx"], 16, INK, 23, "start", True)
b += arrow("M270 463H430")
b += plain(40, 730, 1320, 164, "none", BEIGE, rx=18)
b += term(66, 790, "Machines") + lines(66, 820, ["actual computers that", "the agents can work on"], 17, GREY, 25)
b += plain(340, 752, 500, 120, INK, "#ffffff", False, 4, 14) + plain(866, 752, 470, 120, INK, "#ffffff", False, 4, 14)
b += plain(360, 770, 220, 48, INK, BEIGE, False, 3, 10) + t(470, 800, "Roam server", 17, INK, 700)
b += plain(600, 770, 220, 48, LINE, "#ffffff", True, 3, 10) + t(710, 800, "/home/me/shop", 17, INK, 400, *MONO)
b += t(360, 852, "This device", 19, INK, 700, "start") + t(478, 852, "the computer you run Roam on", 16, GREY, 400, "start")
b += plain(886, 770, 220, 48, LINE, "#ffffff", True, 3, 10) + t(996, 800, "/srv/shop", 17, INK, 400, *MONO)
b += t(886, 852, "build-box", 19, INK, 700, "start") + t(990, 852, "another computer, added over SSH", 16, GREY, 400, "start")
b += arrow("M470 660V762") + t(484, 702, "runs on", 18, ACC, 700, "start")
b += arrow("M710 568V762") + t(724, 702, "agents work here", 18, ACC, 700, "start")
write("pi-roam-plugins-terms", 1400, 914, "Pi Roam's terms and where they belong",
      "Your Pi is the Roam server you run. In it is Global, the top place, holding things that apply everywhere: instructions, a model sign-in and an SSH host. Each thing is of a kind. Inside Global is a project, a place with a document and a widget. Inside the project is a session, a place with its own agents and worker process, holding a board and a document. Its main agent and subagents each have a conversation. On the left are parties, who can be given a role: you as owner, Ann as a viewer, and a session's agents. Below them is the plugin pi.canvas, which adds the kind Board through three facets. At the bottom are two machines, which are actual computers. This device runs the Roam server and has the folder the session's location points to. The other is build-box, the SSH host.", b)
