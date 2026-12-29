"""Diagrams for src/content/blog/prompt-caching-part-3.mdx. Run: python3 scripts/diagrams/prompt-caching-part-3.py"""
from lib import *

FILL = {"read": (ACC, "#ffffff", "#ffffff"), "write": ("#d5ecee", ACC, INK), "none": ("#ffffff", "#9c9a92", GREY)}


def seg(x, y, w, label, kind, h=64):
    """One block of a prompt: read from the cache, written to it, or uncached. Same look as in Part 2."""
    fill, stroke, col = FILL[kind]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            + t(x + w / 2, y + h / 2 + 7, label, 19, col, 400 if kind == "none" else 700))


def flag(x, y):
    """A hollow flag: a breakpoint OpenAI places. Part 2's solid ones are placed by the harness."""
    return f'<path d="M{x} {y}V{y - 29}L{x + 21} {y - 22}L{x} {y - 15}" fill="#ffffff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'


# Implicit mode, request by request, and a new session with another key
b = ''
X0, TAIL = 300, 34
HEAD, ENV = ("", "tools + developer messages", 300), ("user", "environment", 140)
P1 = ("user", "prompt 1", 110)
CALL = [("", "model's output", 160), ("", "tool result", 125)]
rows = [
    ("Request 1", "session A", [HEAD, ENV, P1], 0, "writes 11,180"),
    ("Request 2", "session A", [HEAD, ENV, P1] + CALL, 3, "reads 11,180, writes 100"),
    ("Request 3", "session A", [HEAD, ENV, P1] + CALL + [("", "output + result", 160)], 5, "reads 11,280, writes 147"),
    ("A new session", "session B", [HEAD, ENV, ("user", "another prompt", 170)], 0,
     "the same first 10,827 tokens, but another key: reads 0, writes 11,180"),
]
prev_end = None
for i, (name, key, segs, nread, note) in enumerate(rows):
    y, new = 80 + i * 175, i == 3
    b += t(40, y + 30, name, 23, INK, 700, "start")
    b += t(40, y + 58, f"key: {key}", 19, RED if new else GREY, 700 if new else 400, "start")
    x = X0
    for j, (role, label, w) in enumerate(segs):
        b += seg(x, y, w, label, "read" if j < nread else "write")
        if role:
            b += t(x + w / 2, y - 10, role, 18, GREY)
        x += w
    b += seg(x + 3, y, TAIL, "3", "none") + flag(x, y)
    if i in (1, 2):
        b += arrow(f"M{x - 6} {y - 36}C{x - 50} {y - 70} {prev_end + 50} {y - 70} {prev_end + 6} {y - 12}", "g", True, 3)
        b += t((x + prev_end) / 2, y - 72, f"finds request {i}'s entry", 19, GREY)
    prev_end = x
    b += t(X0, y + 98, note, 19, RED if new else GREY, 400, "start")
ly = 770
b += seg(40, ly, 110, "read", "read", 44) + t(162, ly + 29, "from the cache", 18, GREY, 400, "start")
b += seg(340, ly, 110, "written", "write", 44) + t(462, ly + 29, "to the cache", 18, GREY, 400, "start")
b += seg(625, ly, TAIL, "3", "none", 44) + t(671, ly + 29, "3 uncached tokens", 18, GREY, 400, "start")
b += flag(890, ly + 38) + t(924, ly + 29, "the implicit breakpoint, placed by OpenAI", 18, GREY, 400, "start")
b += t(1360, ly + 72, "Not to scale", 17, GREY, 400, "end")
write("prompt-caching-codex-turns", 1400, 860, "Codex in implicit mode, request by request",
      "Four Codex requests in implicit mode, where OpenAI places one breakpoint near the end of each request and Codex places none. Request 1, with session A's prompt_cache_key, sends the tools and developer messages, the environment and prompt 1. It writes 11,180 tokens, and the last 3 stay uncached. Request 2 adds the model's output and a tool result. It finds request 1's entry, reads 11,180 tokens and writes 100. Request 3 adds another tool call and its result, finds request 2's entry, reads 11,280 tokens and writes 147. A new session sends the same tools and developer messages with its own key, reads nothing and writes 11,180 tokens again.", b)


# /compact: the order of the request before and after
def bracket(x, y, w, label, col=INK):
    """A bracket above a run of blocks, with its label."""
    return (f'<path d="M{x + 3} {y - 8}V{y - 18}H{x + w - 3}V{y - 8}" fill="none" stroke="{col}" stroke-width="3"/>'
            + t(x + w / 2, y - 28, label, 18, col, 700))


b = ''
TOOLS, SYS, SKILLS, SUBS = ("tools", 75), ("system prompt", 156), ("skills", 80), ("sub-agents", 124)
ENVS, PR1 = ("environment", 146), ("prompt 1", 100)
START = [TOOLS, SYS, SKILLS, SUBS, ENVS, PR1]
rows = [
    ("Last request", "before /compact", START + [("the conversation", 185), ("result", 80)], 7, ("3", TAIL),
     "reads 12,060, writes 288", 4, "developer messages at the start"),
    ("Compaction", "asks for a summary", START + [("the conversation", 185), ("result", 80)], 8, ("trigger", 90),
     "reads 12,348, writes 0, 78 uncached", 4, "developer messages at the start"),
    ("First request", "after /compact", [TOOLS, SYS, PR1, SKILLS, SUBS, ENVS, ("prompt 2", 100), ("compaction", 125), ("prompt 3", 100)],
     0, ("3", TAIL), "reads 0, writes 11,508: nothing was stored that ends where the first developer messages now end", 2, "they now end here"),
]
for i, (name, sub, segs, nread, tail, note, ndev, blabel) in enumerate(rows):
    y, after = 90 + i * 185, i == 2
    b += t(40, y + 30, name, 23, INK, 700, "start") + t(40, y + 58, sub, 19, GREY, 400, "start")
    x = X0
    for j, (label, w) in enumerate(segs):
        b += seg(x, y, w, label, "read" if j < nread else "write")
        if after and j == 2:
            moved = (x, w)
        x += w
    b += seg(x + 3, y, tail[1], tail[0], "none")
    b += bracket(X0, y, sum(w for _, w in segs[:ndev]), blabel, RED if after else INK)
    if after:
        mx, mw = moved
        b += f'<rect x="{mx}" y="{y}" width="{mw}" height="64" rx="8" fill="none" stroke="{RED}" stroke-width="4"/>'
        b += t(mx + 8, y - 14, "prompt 1 moved here", 18, RED, 700, "start")
    b += t(X0, y + 98, note, 19, RED if after else GREY, 400, "start")
ly = 620
b += seg(40, ly, 110, "read", "read", 44) + t(162, ly + 29, "from the cache", 18, GREY, 400, "start")
b += seg(340, ly, 110, "written", "write", 44) + t(462, ly + 29, "to the cache", 18, GREY, 400, "start")
b += seg(625, ly, 110, "uncached", "none", 44) + t(747, ly + 29, "neither read nor written", 18, GREY, 400, "start")
b += t(1360, ly + 29, "Not to scale", 17, GREY, 400, "end")
write("prompt-caching-codex-compaction", 1400, 700, "What Codex sends around /compact",
      'Three Codex requests around /compact. The last request before it starts with the tools, the system prompt, skills and the sub-agent messages, then the environment, prompt 1 and the rest of the conversation. It reads 12,060 tokens and writes 288. The compaction request is the same conversation with a trigger item at the end. It reads 12,348 tokens, writes nothing and leaves 78 uncached. In the first request after compaction, prompt 1 comes right after the system prompt, before the skills, the sub-agent messages and the environment. Prompt 2, the compaction item and prompt 3 follow. The block of developer messages at the start now ends after the system prompt, where no entry was stored, so the request reads 0 and writes 11,508 tokens.', b)
