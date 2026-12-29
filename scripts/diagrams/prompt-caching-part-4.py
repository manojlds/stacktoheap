"""Diagram for src/content/blog/prompt-caching-part-4.mdx. Run: python3 scripts/diagrams/prompt-caching-part-4.py"""
from lib import *

X0, END, H = 300, 1130, 64
TAIL = 150  # the last ~2,050 tokens of the previous request, drawn wider than scale


def seg(x, y, w, label, kind):
    """Read from the cache, or processed at the full input price (Gemini reports no writes)."""
    fill, stroke, col = (ACC, "#ffffff", "#ffffff") if kind == "read" else ("#ffffff", INK, INK)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            + t(x + w / 2, y + H / 2 + 7, label, 19, col, 700 if kind == "read" else 400))


b = ''
START = 520  # tools + system prompt
rows = [
    ("Request 1", "user message 1", 0, START + 110, "reads 0 of 11,837"),
    ("Request 2", "after a tool call", START - TAIL, START + 270, "reads 9,642 of 12,143"),
    ("Request 3", "user message 2", START + 270 - TAIL, START + 460, "reads 10,096 of 12,603"),
]
prev = None
for i, (name, sub, read, total, note) in enumerate(rows):
    y = 90 + i * 170
    b += t(40, y + 28, name, 23, INK, 700, "start") + t(40, y + 56, sub, 19, GREY, 400, "start")
    if i == 0:
        b += seg(X0, y, START, "tools + system prompt", "full") + seg(X0 + START, y, 125, "message 1", "full")
    else:
        b += seg(X0, y, read, "from the cache", "read")
        stop = START if i == 1 else prev
        b += seg(X0 + read, y, stop - read, "again", "full")
        b += seg(X0 + stop, y, total - stop, "message 1, tool call, result" if i == 1 else "answer, message 2", "full")
        b += (f'<path d="M{X0 + read + 3} {y - 8}V{y - 18}H{X0 + stop - 3}V{y - 8}" fill="none" stroke="{RED}" stroke-width="3"/>'
              + t(X0 + (read + stop) / 2, y - 28, "about 2,050 tokens", 18, RED, 700))
    b += t(X0, y + 94, note, 19, GREY, 400, "start")
    prev = total
y = 90 + 3 * 170
b += t(40, y + 28, "A new session", 23, INK, 700, "start") + t(40, y + 56, "same folder", 19, GREY, 400, "start")
b += seg(X0, y, START - 40, "the same tools + system prompt", "full")
b += f'<rect x="{X0 + START - 40}" y="{y}" width="40" height="{H}" rx="8" fill="#ffffff" stroke="{RED}" stroke-width="4"/>' + t(X0 + START - 20, y + 39, "ID", 19, RED, 700)
b += seg(X0 + START, y, 185, "another message", "full")
b += t(X0 + START - 20, y - 14, "a new conversation ID", 18, RED, 700)
b += t(X0, y + 94, "reads 0 of 11,832", 19, RED, 400, "start")
ly = 760
b += f'<rect x="40" y="{ly}" width="60" height="40" rx="8" fill="{ACC}"/>' + t(114, ly + 27, "read from the cache, 0.05× the input price", 18, GREY, 400, "start")
b += f'<rect x="560" y="{ly}" width="60" height="40" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' + t(634, ly + 27, "processed at the full input price", 18, GREY, 400, "start")
b += t(1360, ly + 27, "Not to scale", 17, GREY, 400, "end")
write("prompt-caching-agy-turns", 1400, 830, "What each agy request reads from Gemini's cache",
      "Four Antigravity CLI requests. Request 1 sends the tools, the system prompt and user message 1, and reads 0 of 11,837 tokens. Request 2 adds a tool call and its result and reads 9,642 of 12,143 tokens: the tools and system prompt except for about their last 2,050 tokens, which are processed again. Request 3 adds the answer and user message 2 and reads 10,096 of 12,603 tokens: all of request 2 except about its last 2,050. A new session in the same folder has the same tools and system prompt up to a new conversation ID near the end of the system prompt, and reads 0 of 11,832 tokens.", b)
