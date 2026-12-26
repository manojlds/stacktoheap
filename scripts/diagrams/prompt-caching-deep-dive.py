"""Diagrams for src/content/blog/prompt-caching-deep-dive.mdx. Run: python3 scripts/diagrams/prompt-caching-deep-dive.py"""
from lib import *

READ, WRITE = ACC, "#d5ecee"


def seg(x, y, w, label, kind, h=64):
    """One block of a prompt: read from cache, written to cache, uncached, or changed."""
    if kind == "read":
        r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{READ}" stroke="#ffffff" stroke-width="3"/>'
        return r + t(x + w / 2, y + h / 2 + 7, label, 19, "#ffffff", 700)
    if kind == "write":
        r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{WRITE}" stroke="{ACC}" stroke-width="3"/>'
        return r + t(x + w / 2, y + h / 2 + 7, label, 19, INK, 700)
    if kind == "miss":
        r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fbf1ef" stroke="{RED}" stroke-width="3"/>'
        return r + t(x + w / 2, y + h / 2 + 7, label, 19, RED, 700)
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>'
    return r + t(x + w / 2, y + h / 2 + 7, label, 19, GREY, 400)


def flag(x, y):
    """A cache breakpoint: a small flag on a pole at the end of a block."""
    return (f'<path d="M{x} {y - 30}V{y}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x} {y - 30}l22 7l-22 7z" fill="{INK}"/>')


# 1. Three requests in one session
b = ''
X0 = 200
rows = [
    ("Request 1", [("tools", 150, "write"), ("system", 220, "write"), ("user", 110, "write")], [X0 + 370, X0 + 480],
     "writes 4,200 tokens"),
    ("Request 2", [("tools", 150, "read"), ("system", 220, "read"), ("user", 110, "read"),
                   ("assistant", 140, "write"), ("tool result", 150, "write")], [X0 + 370, X0 + 770],
     "reads 4,200, writes 900"),
    ("Request 3", [("tools", 150, "read"), ("system + date", 220, "miss"), ("user", 110, "miss"),
                   ("assistant", 140, "miss"), ("tool result", 150, "miss"), ("user", 100, "miss")], [X0 + 370, X0 + 870],
     "reads only the tools"),
]
for i, (name, segs, flags, note) in enumerate(rows):
    y = 90 + i * 170
    b += t(40, y + 40, name, 24, INK, 700, "start")
    x = X0
    for label, w, kind in segs:
        b += seg(x, y, w, label, kind)
        x += w
    for fx in flags:
        b += flag(fx, y)
    b += t(X0, y + 98, note, 19, GREY, 400, "start")
b += step(X0 + 520, 115, ["1. Each flag is a breakpoint:", "cache everything up to here"], "start")
b += step(X0 + 810, 285, ["2. The same tokens", "up front: read"], "start")
b += step(X0 + 910, 455, ["3. One changed byte:", "everything after misses"], "start", RED)
# legend
ly = 600
b += seg(40, ly, 120, "read", "read", 44) + t(172, ly + 29, "from the cache, 0.05-0.1x", 18, GREY, 400, "start")
b += seg(440, ly, 120, "written", "write", 44) + t(572, ly + 29, "to the cache, 1.25x (5 min) or 2x (1 h)", 18, GREY, 400, "start")
b += seg(960, ly, 120, "changed", "miss", 44) + t(1092, ly + 29, "full price, written again", 18, GREY, 400, "start")
write("prompt-caching-prefix", 1400, 680, "Three requests in one agent session",
      "Request 1 sends tools, system and a user message, with breakpoints after the system prompt and after the user "
      "message, and writes all of it to the cache. Request 2 starts with the same tokens, reads them from the cache and "
      "writes only the new assistant turn and tool result. Request 3 has a date added to the system prompt: only the "
      "tools before it are read, and the system prompt and every message after it are processed at full price and "
      "written again.", b)

# 2. One mark through LiteLLM
b = ''
b += box(40, 300, 300, 140, "Your request", "OpenAI format, cache_control")
b += f'<rect x="420" y="250" width="260" height="240" rx="18" fill="#fff" stroke="{ACC}" stroke-width="5"/>'
b += t(550, 340, "LiteLLM", 30, ACC, 700) + t(550, 378, "One mark in,", 19, GREY) + t(550, 404, "five behaviours out", 19, GREY)
b += arrow("M340 370H412", "k")
targets = [
    ("Anthropic", "cache_control kept, ttl too"),
    ("Bedrock Converse", "becomes cachePoint blocks"),
    ("OpenAI to 5.5, DeepSeek", "marks removed: automatic"),
    ("OpenAI 5.6+", "prompt_cache_breakpoint"),
    ("Gemini", "creates a cachedContents"),
]
for i, (name, sub) in enumerate(targets):
    y = 30 + i * 138
    stroke = RED if name == "Gemini" else INK
    b += box(840, y, 520, 112, name, sub, stroke=stroke, tcol=RED if name == "Gemini" else None)
    b += arrow(f"M680 370C760 370 760 {y + 56} 832 {y + 56}", "c")
b += arrow("M550 490V560H190V448", "g", dash=True)
b += step(190, 600, ["Usage comes back in one field:", "prompt_tokens_details.cached_tokens"], "start", GREY)
b += t(1100, 742, "Storage is billed per hour; LiteLLM's cost does not count it", 18, RED, 400)
write("prompt-caching-litellm", 1400, 770, "One cache mark through LiteLLM",
      "An OpenAI-format request with cache_control marks goes into LiteLLM, which sends something different to each "
      "provider. Anthropic gets the cache_control marks as they are, TTL included. Bedrock Converse gets cachePoint "
      "blocks. OpenAI models up to GPT-5.5 and DeepSeek get no marks, because they cache automatically. OpenAI GPT-5.6 "
      "and later get prompt_cache_breakpoint marks on the Responses API. Gemini gets a separate cachedContents object "
      "created for the marked prefix, which Google bills storage for by the hour and LiteLLM's cost tracking does not "
      "count. Usage from all of them comes back in one OpenAI-shaped field, prompt_tokens_details.cached_tokens.", b)

# 3. Prefill, decode and the KV cache
b = ''
tokens = ["You", "are", "a", "careful", "…", "ass", "istant", "↵"]
TW, GAP, TX = 100, 12, 60
b += f'<rect x="36" y="216" width="{len(tokens) * (TW + GAP) + 36}" height="186" rx="20" fill="{BEIGE}"/>'
b += f'<text x="64" y="380" font-size="27" font-weight="700" fill="{ACC}">KV cache<tspan dx="16" font-size="19" font-weight="400" fill="{GREY}">kept for every layer, computed once for every prompt token</tspan></text>'
for i, tk in enumerate(tokens):
    if tk == "…":
        x = TX + i * (TW + GAP)
        b += t(x + TW / 2, 117, "…", 30, GREY, 700) + t(x + TW / 2, 304, "…", 30, GREY, 700)
        continue
    x = TX + i * (TW + GAP)
    b += f'<rect x="{x}" y="70" width="{TW}" height="76" rx="16" fill="#fff" stroke="{INK}" stroke-width="3"/>' + t(x + TW / 2, 117, tk, 23, INK, 700)
    b += arrow(f"M{x + TW / 2} 146V262", "g", w=3)
    b += f'<rect x="{x + 10}" y="270" width="{TW / 2 - 14}" height="54" rx="8" fill="{ACC}"/>' + t(x + 10 + (TW / 2 - 14) / 2, 304, "K", 21, "#ffffff", 700)
    b += f'<rect x="{x + TW / 2 + 4}" y="270" width="{TW / 2 - 14}" height="54" rx="8" fill="#d5ecee" stroke="{ACC}" stroke-width="2.5"/>' + t(x + TW / 2 + 4 + (TW / 2 - 14) / 2, 304, "V", 21, INK, 700)
b += step(TX, 40, ["1. Prefill: the whole prompt at once, keys and values for every token"], "start")
# decode
DX = 1060
b += box(DX, 70, 300, 76, "The", "the next token", stroke=ACC, sw=4)
b += step(DX + 140, 40, ["2. Decode: one at a time"])
b += arrow(f"M{DX} 108C{DX - 60} 150 {DX - 40} 230 {DX - 128} 262", "c")
b += step(DX + 20, 218, ["3. Its query reads", "every key, mixes", "the values"], "start")
# next request
b += box(36, 470, 470, 104, "The next request", "starts with the same tokens", sw=3)
b += arrow("M506 522H620V410", "c")
b += step(640, 470, ["4. Load the keys and values from the cache:", "no prefill for the part you already sent"], "start")
write("prompt-caching-prefill-decode", 1400, 610, "Prefill, decode and the KV cache",
      "Prefill reads the whole prompt at once, from You are a careful through to the assistant marker, and computes a key and a value for every prompt token in every layer. "
      "Those are kept as the KV cache. Decode then writes one token at a time, starting with The: each new token's query reads every key "
      "in the cache and mixes the values. The next request that starts with the same tokens loads those keys and "
      "values from the cache instead of running prefill on them again.", b)

# 4. Query, key and value on one sentence
b = ''
words = ["The", "cat", "sat", "on", "the", "mat", "because", "it"]
weights = [0.01, 0.80, 0.03, 0.01, 0.01, 0.12, 0.02]
CW, CG, CX = 132, 14, 40
col = lambda i: CX + i * (CW + CG)
IT = col(7)
# 1. the query
b += box(IT - 250, 20, 382, 84, "Query from “it”", "what do I refer to?", stroke=ACC, sw=4)
b += arrow(f"M{IT + CW / 2} 208V112", "c")
b += step(IT - 270, 46, ["1. “it” asks"], "end")
# 2. compare with every key
b += f'<path d="M{col(6) + CW / 2} 104V136H{col(0) + CW / 2}" stroke="{ACC}" stroke-width="3" stroke-dasharray="9 7" fill="none"/>'
for i in range(7):
    x = col(i)
    b += f'<path d="M{x + CW / 2} 136V146" stroke="{ACC}" stroke-width="3"/>'
    b += f'<rect x="{x + 22}" y="148" width="{CW - 44}" height="44" rx="8" fill="{ACC}"/>' + t(x + CW / 2, 178, "key", 19, "#ffffff", 700)
b += step(col(0), 118, ["2. Compare with every earlier token’s key"], "start")
# the sentence
for i, w in enumerate(words):
    x = col(i)
    stroke = ACC if w == "it" else INK
    b += f'<rect x="{x}" y="208" width="{CW}" height="70" rx="14" fill="#fff" stroke="{stroke}" stroke-width="{4 if w == "it" else 3}"/>' + t(x + CW / 2, 252, w, 25, ACC if w == "it" else INK, 700)
# 3. weights, and the values they pick
for i, wt in enumerate(weights):
    x = col(i)
    h = max(4, wt * 150)
    b += f'<rect x="{x + 36}" y="{450 - h}" width="{CW - 72}" height="{h}" rx="5" fill="{ACC}" opacity="{0.35 + 0.65 * wt}"/>'
    b += t(x + CW / 2, 440 - h, f"{wt:.2f}", 18, INK if wt > 0.1 else GREY, 700 if wt > 0.1 else 400)
    op = 0.25 + 0.75 * wt / 0.8
    b += f'<rect x="{x + 22}" y="470" width="{CW - 44}" height="44" rx="8" fill="#d5ecee" stroke="{ACC}" stroke-width="2.5" opacity="{op:.2f}"/>' + t(x + CW / 2, 500, "value", 19, INK, 700)
b += step(col(2) + 10, 340, ["3. The matches become weights", "that add up to 1"], "start")
# 4. the mix
b += box(IT - 50, 556, 336, 96, "“it”, updated", "now carries mostly “cat”", stroke=ACC, sw=4)
# Every value flows into the mix, each line as thick as its weight; they join one arrow into "it".
for i, wt in enumerate(weights):
    x = col(i) + CW / 2
    b += f'<path d="M{x} 514V604" stroke="{ACC}" stroke-width="{1.5 + wt * 9:.1f}" fill="none" opacity="{0.45 + 0.55 * wt / 0.8:.2f}"/>'
b += f'<path d="M{col(0) + CW / 2 - 4} 604H{IT - 96}" stroke="{ACC}" stroke-width="8" fill="none" stroke-linecap="round"/>'
b += arrow(f"M{IT - 100} 604H{IT - 58}", "c", w=8)
b += step(col(0), 650, ["4. Take that mix of all their values, each in proportion to its weight"], "start")
write("prompt-caching-qkv", 1400, 690, "Query, key and value on one sentence",
      "In the sentence The cat sat on the mat because it, the token it makes a query: what do I refer to? The query is "
      "compared with the key of every earlier token. The matches become weights that add up to 1: 0.80 for cat, 0.12 for "
      "mat, and almost nothing for the rest. The token it then takes that weighted mix of the earlier tokens' values, so "
      "it now carries mostly cat.", b)

# 5. One token through SmolLM2-135M
b = ''
SH = [ACC, "#4fa3a9", "#a6d3d6"]          # one shade per KV group
TX = ["#ffffff", "#ffffff", INK]
# row 1: token -> number -> table row -> 576 numbers
b += box(30, 40, 150, 84, "“ it”", "a token", sw=3)
b += arrow("M180 82H218", "k", w=3)
b += box(226, 40, 160, 84, "357", "its number", sw=3)
b += arrow("M386 82H426", "k", w=3)
tx, ty, tw, th = 434, 22, 200, 120
b += f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
for yy in range(ty + 8, ty + th - 4, 8):
    b += f'<path d="M{tx + 6} {yy}H{tx + tw - 6}" stroke="{LINE}" stroke-width="2"/>'
b += f'<rect x="{tx + 4}" y="{ty + 60}" width="{tw - 8}" height="10" fill="{ACC}"/>'
b += t(tx + tw / 2, ty + th + 28, "the embedding table: 49,152 rows,", 18, GREY) + t(tx + tw / 2, ty + th + 50, "one per token in the vocabulary", 18, GREY)
b += arrow(f"M{tx + tw} {ty + 65}H{tx + tw + 50}", "c", w=3)
VX, VW = 700, 660
b += t(VX, 54, "row 357, the embedding of “ it”: 576 numbers", 21, ACC, 700, "start")
for i in range(9):
    b += f'<rect x="{VX + i * VW / 9}" y="66" width="{VW / 9 - 4}" height="40" rx="5" fill="{ACC}" opacity="0.85"/>'
b += t(VX, 136, "576 is the hidden size: every layer takes 576 numbers and gives back 576", 17, GREY, 400, "start")

# row 2: one layer
PY = 200
b += panel(30, PY, 1340, 590, "One layer", "the same happens in each of the 30 layers")
SX, SW, SG = 70, 128, 14
b += step(SX, PY + 90, ["1. 9 heads, each with its own weights, turn all 576 numbers into a query of 64: nine lookups side by side"], "start")
for i in range(9):
    g = i // 3
    x = SX + i * (SW + SG)
    b += f'<rect x="{x}" y="{PY + 110}" width="{SW}" height="62" rx="10" fill="{SH[g]}"/>' + t(x + SW / 2, PY + 149, f"query {i + 1}", 20, TX[g], 700)
GW = 3 * SW + 2 * SG
for g in range(3):
    gx = SX + g * 3 * (SW + SG)
    for j in range(3):
        cx = gx + j * (SW + SG) + SW / 2
        b += f'<path d="M{cx} {PY + 172}L{gx + GW / 2} {PY + 238}" stroke="{SH[g] if g < 2 else "#7fbfc3"}" stroke-width="3"/>'
    kx = gx + (GW - 300) / 2
    b += f'<rect x="{kx}" y="{PY + 240}" width="146" height="66" rx="10" fill="#fff" stroke="{ACC}" stroke-width="3"/>' + t(kx + 73, PY + 268, "key", 21, INK, 700) + t(kx + 73, PY + 292, "64 numbers", 16, GREY)
    b += f'<rect x="{kx + 154}" y="{PY + 240}" width="146" height="66" rx="10" fill="#d5ecee" stroke="{ACC}" stroke-width="3"/>' + t(kx + 227, PY + 268, "value", 21, INK, 700) + t(kx + 227, PY + 292, "64 numbers", 16, GREY)
    b += t(gx + GW / 2, PY + 334, f"KV head {g + 1}", 19, ACC, 700)
    b += arrow(f"M{gx + GW / 2} {PY + 392}V{PY + 428}", "c", w=3)
b += step(SX, PY + 374, ["2. Every 3 heads share the same key and value weights: 3 KV heads"], "start")
b += f'<rect x="{SX}" y="{PY + 436}" width="{9 * (SW + SG) - SG}" height="62" rx="12" fill="#fff" stroke="{ACC}" stroke-width="4"/>'
b += t(SX + 24, PY + 475, "3. Kept in the KV cache:", 21, ACC, 700, "start")
b += t(SX + 290, PY + 475, "3 keys + 3 values of 64 = 384 numbers for this token, in this layer", 20, INK, 400, "start")
b += step(SX, PY + 546, ["4. Each head reads the cache of every earlier token; the 9 results join back into 576 numbers for the next layer"], "start")

# row 3: after 30 layers
RY = 830
for i in range(9):
    b += f'<rect x="{30 + i * 34}" y="{RY + 22}" width="30" height="40" rx="5" fill="{ACC}" opacity="0.85"/>'
b += t(30, RY + 92, "576 numbers after 30 layers", 18, GREY, 400, "start")
b += arrow(f"M{30 + 9 * 34 + 10} {RY + 42}H{400}", "c", w=3)
b += box(410, RY, 360, 84, "49,152 scores", "one for every token in the vocabulary", stroke=ACC, sw=3)
b += arrow(f"M770 {RY + 42}H830", "c", w=3)
b += box(840, RY, 300, 84, "the next token", "here, the highest score", stroke=ACC, sw=3)
write("prompt-caching-one-token", 1400, 940, "One token through SmolLM2-135M",
      "The token it is number 357 in SmolLM2's vocabulary of 49,152 tokens. The model looks up row 357 of a table with "
      "one row per token, the embedding table, and gets the token's embedding: 576 numbers, the model's hidden size. In each of the 30 layers, 9 heads, each with its own "
      "weights, turn those 576 numbers into a query of 64 numbers: nine lookups side by side. Every 3 heads share one key and one value of "
      "64 numbers each, so there are 3 KV heads. Those 3 keys and 3 values, 384 numbers, are kept in the KV cache for "
      "this token in this layer. Each head reads the cache of every earlier token, and the 9 results join back into 576 "
      "numbers for the next layer. After 30 layers, the 576 numbers become 49,152 scores, one per token in the "
      "vocabulary, and here the highest score is taken as the next token.", b)


# 6. Fixed and moving breakpoints, request by request, as Claude Code places them
b = ''
X0 = 300
HEAD = [("", "tools", 80), ("", "identity", 100), ("", "main prompt", 145)]
S1, S2 = X0 + 180, X0 + 325          # ends of the identity line and the main prompt
P1 = ("user", "prompt 1", 110)
ENV = ("system", "environment", 150)   # messages[1]: the environment and late tools, after the first prompt
CALL, RESULT = ("assistant", "Read call", 120), ("user", "tool result", 130)
rows = [
    ("Request 1", "your first prompt", HEAD + [P1, ENV], 3, [], "writes everything"),
    ("Request 2", "the model called Read", HEAD + [P1, ENV, CALL, RESULT], 5, [5],
     "reads request 1, writes the Read call and its result"),
    ("Request 3", "you asked again",
     HEAD + [P1, ENV, CALL, RESULT, ("assistant", "answer", 110), ("user", "prompt 2", 110)], 7, [7],
     "reads request 2, writes the answer and your next prompt"),
    ("A new session", "a different first prompt", HEAD + [("user", "another prompt", 170), ENV], 3, [],
     "reads only the tools and system prompt, through the fixed breakpoints"),
]
prev_end = None
for i, (name, sub, segs, nread, reply_idx, note) in enumerate(rows):
    y = 110 + i * 175
    b += t(40, y + 30, name, 23, INK, 700, "start")
    b += t(40, y + 56, sub, 19, GREY, 400, "start")
    x = X0
    ends = []
    for j, (role, label, w) in enumerate(segs):
        b += seg(x, y, w, label, "write" if (i == 0 or j >= nread) and not (i == 3 and j < 3) else "read")
        if role:
            b += t(x + w / 2, y - 10, role, 18, GREY, 400)
        x += w
        ends.append(x)
    end = x
    for fx in [S1, S2] + [ends[k] for k in reply_idx] + [end]:
        b += flag(fx, y)
    if i in (1, 2):
        b += arrow(f"M{end - 6} {y - 40}C{end - 60} {y - 78} {prev_end + 60} {y - 78} {prev_end + 4} {y - 42}", "g", True, 3)
        b += t((end + prev_end) / 2, y - 82, f"finds request {i}'s entry", 19, GREY, 400, "middle")
    prev_end = end
    b += t(X0, y + 98, note, 19, GREY, 400, "start")
b += step((S1 + S2) / 2, 50, ["2 fixed breakpoints"], "middle", INK)
b += step(S2 + 150, 50, ["up to 2 moving: the model's last reply and the last block"], "start", INK)
ly = 800
b += seg(40, ly, 120, "read", "read", 44) + t(172, ly + 29, "from the cache", 18, GREY, 400, "start")
b += seg(420, ly, 120, "written", "write", 44) + t(552, ly + 29, "to the cache", 18, GREY, 400, "start")
b += flag(820, ly + 44) + t(856, ly + 29, "a breakpoint: cache_control", 18, GREY, 400, "start")
write("prompt-caching-markers", 1400, 880, "Fixed and moving breakpoints",
      "Four requests, with the breakpoints Claude Code places. Two fixed breakpoints sit on the system prompt, after the identity line and the main prompt, in every request. Request 1 sends the tools, the system prompt, your first prompt and the environment message, with a third breakpoint on its last block, and writes everything. Request 2 adds the model's Read call and the tool result, with breakpoints on both, four in all; Anthropic looks back from the last one to request 1's entry, reads it, and writes only the two new blocks. Request 3 adds the model's answer and your next prompt, again with a breakpoint on each, reads request 2's entry and writes those two. A new session with a different first prompt can't use the conversation's entries; it reads only the tools and system prompt through the fixed breakpoints and writes its own prompt and the environment message again.", b)

# 7. Anatomy of Claude Code's first request
b = ''
SCALE = 540 / 18354
BX = 690
parts = [
    ("tools", "20 definitions: 12 built in, 7 from MCP servers, 1 placeholder", 18354, False),
    ("system[0]", "billing header: it changes, but doesn't stop a read", 24, False),
    ("system[1]", "the identity line: \"You are Claude Code, …\"", 20, True),
    ("system[2]", "the main prompt: harness, guidance, context management", 1707, True),
    ("messages[0], user", "block 1: a &lt;system-reminder&gt; with your email and git status", 360, False),
    ("", "block 2: your prompt, the only text you typed", 21, False),
    ("messages[1], system", "environment, agent types, MCP instructions, skills, the date", 11409, False),
    ("", "3 tool_addition blocks: tools from a server that connected late", 756, True),
]
for i, (name, sub, tok, marker) in enumerate(parts):
    y = [60, 156, 252, 348, 460, 530, 626, 714][i]          # a block with no name sits close to the message it belongs to
    b += t(40, y + 26, name, 22, INK, 700, "start", True) if name else ''
    b += t(40, y + (54 if name else 38), sub, 19, INK if sub.startswith("block 2") else GREY, 700 if sub.startswith("block 2") else 400, "start")
    w = max(4, tok * SCALE)
    typed = sub.startswith("block 2")
    b += (f'<rect x="{BX}" y="{y + 8}" width="{w:.0f}" height="46" rx="6" fill="{INK if typed else WRITE}" '
          f'stroke="{INK if typed else ACC}" stroke-width="2.5"/>')
    shown = round(tok, -2) if tok >= 1000 else round(tok, -1)
    b += t(BX + w + 14, y + 40, f"≈{shown:,}" + ("   ← what you typed" if typed else ""), 19, INK, 700 if typed else 400, "start")
    if marker:
        b += flag(BX + w, y + 8)
# brackets: shared prefix vs this session
for y0, y1, label in [(64, 406, "shared across sessions"), (464, 772, "this session")]:
    b += f'<path d="M1330 {y0}h18V{y1}h-18" fill="none" stroke="{GREY}" stroke-width="2.5"/>'
    b += f'<text x="1372" y="{(y0 + y1) / 2}" font-size="20" fill="{GREY}" text-anchor="middle" transform="rotate(90 1372 {(y0 + y1) / 2})">{label}</text>'
b += t(40, 824, "32,653 tokens, all but 2 written to the cache with a 1-hour TTL. Tools and system sizes are measured; the rest are estimates.", 19, GREY, 400, "start")
b += flag(40, 884) + t(76, 872, "a breakpoint, each with \"ttl\": \"1h\"", 18, GREY, 400, "start")
write("prompt-caching-claude-code-request", 1400, 904, "What Claude Code sent on the first turn",
      "The first request of an interactive Claude Code session, part by part, with bars sized by tokens. Tools: 20 definitions, about 18,400 tokens. system[0], the billing header, about 20, no breakpoint; it changes, but that doesn't stop a read. system[1], the identity line, about 20, with a breakpoint. system[2], the main prompt, about 1,700, with a breakpoint. These are shared across sessions. Then this session's part: the first user message, in two blocks: a system-reminder with the user's email and git status, about 360 tokens, then the prompt the user typed, about 20; a system message with the environment, agent types, MCP instructions, skills and the date, about 11,400; and three tool_addition blocks with tools from a server that connected late, about 760, with a breakpoint on the last. 32,653 tokens in all, 32,651 of them written with a 1-hour TTL.", b)

# 8. Compaction, request by request, drawn to scale, with the breakpoints from the capture
b = ''
X0 = 340
SCALE = 1000 / 36988          # the largest request, the compaction one, is 1000 px


def bar(x, y, w, kind):
    """A block too narrow for its label: the same colours as seg(), without the text."""
    fill, edge = {"read": (READ, "#ffffff"), "write": (WRITE, ACC), "uncached": ("#ffffff", GREY)}[kind]
    sw = 3 if w > 12 else 1.5
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="64" rx="{min(6, w / 3):.1f}" fill="{fill}" stroke="{edge}" stroke-width="{sw}"/>'


# label, tokens, kind, breakpoint after it ("l": the flag points left), and for narrow blocks (label x, line, anchor)
HEAD = [("tools + identity", 18398, "read", "r", None), ("main prompt", 1707, "read", "r", (806, 0, "end"))]
rows = [
    ("Before /compact", "the last request of turn 2",
     HEAD + [("the conversation", 13726, "read", "", None), ("Bash call", 640, "write", "l", (1240, 0, "end")),
             ("tool result", 96, "write", "r", (1286, 0, "start"))],
     "reads 33,831, writes 736: the model's Bash call and the tool result"),
    ("Compaction", "the same, plus the final",
     HEAD + [("the conversation", 14462, "read", "", None),
             ("final answer", 244, "write", "r", (1246, 0, "end")),
             ("instruction", 2177, "uncached", "", (1332, 0, "middle"))],
     "reads 34,567, writes 244, pays full price for 2,177; its breakpoints have no ttl, so 5 minutes"),
    ("After compaction", "the first request of turn 3",
     HEAD + [("summary", 1056, "write", "", (888, 1, "end")), ("last answer", 664, "write", "r", (930, 1, "start")),
             ("new prompt", 530, "write", "", (954, 0, "start")), ("environment, again", 11623, "write", "r", None)],
     "reads 20,105, writes 13,874: the summary, the last answer, your prompt, then the environment again"),
]
for i, (name, sub, segs, note) in enumerate(rows):
    y = 70 + i * 225
    b += t(40, y + 28, name, 23, INK, 700, "start")
    b += t(40, y + 56, sub, 19, GREY, 400, "start")
    if name == "Compaction":
        b += t(40, y + 82, "answer and an instruction", 19, GREY, 400, "start")
    x = X0
    for label, tok, kind, bp, small in segs:
        w = tok * SCALE
        if small:
            lx, line, anchor = small
            cx, ly = x + w / 2, y + 100 + line * 26
            b += bar(x, y, w, kind)
            tip = "" if anchor == "middle" else f"L{lx + (-5 if anchor == 'start' else 5)} {ly - 6}"
            b += f'<path d="M{cx:.1f} {y + 68}V{ly - 6 if line else y + 80}{tip}" fill="none" stroke="{GREY}" stroke-width="1.5"/>'
            b += t(lx, ly, label, 19, INK, 700, anchor)
        else:
            b += seg(x, y, w, label, kind)
        x += w
        if bp == "r":
            b += flag(x, y)
        elif bp == "l":
            b += f'<path d="M{x:.1f} {y - 30}V{y}" stroke="{INK}" stroke-width="3"/><path d="M{x:.1f} {y - 30}l-22 7l22 7z" fill="{INK}"/>'
    b += t(X0, y + 154, note, 19, GREY, 400, "start")
ly = 750
b += seg(40, ly, 120, "read", "read", 44) + t(172, ly + 29, "from the cache", 19, GREY, 400, "start")
b += seg(370, ly, 120, "written", "write", 44) + t(502, ly + 29, "to the cache", 19, GREY, 400, "start")
b += f'<rect x="680" y="{ly}" width="120" height="44" rx="8" fill="#ffffff" stroke="{GREY}" stroke-width="3"/>' + t(740, ly + 29, "uncached", 19, GREY, 700)
b += t(812, ly + 29, "full price", 19, GREY, 400, "start")
b += flag(970, ly + 44) + t(1006, ly + 29, "a breakpoint", 19, GREY, 400, "start") + t(1360, ly + 29, "Bars are to scale.", 19, GREY, 400, "end")
write("prompt-caching-compaction", 1400, 826, "What /compact sends",
      "Three requests, with bars drawn to scale by tokens and flags for the breakpoints. Every request has two fixed breakpoints, after the tools and identity line and after the main prompt. Before /compact, the last request of turn 2 reads the tools, the system prompt and the conversation, 33,831 tokens, and writes 736: the model's Bash call and the tool result, with a breakpoint on each. The compaction request reads all of that, 34,567 tokens, writes the model's final answer, 244 tokens, which has the last breakpoint, and pays full price for the 2,177-token summarise instruction after it. Its breakpoints have no ttl, so they last 5 minutes. After compaction, the next request reads only the tools and system prompt, 20,105 tokens, and writes 13,874: the summary, the last answer, the new prompt and the environment again, with breakpoints on the last answer and on the last block.", b)

# 8b. Where each harness puts the folder, and what a new session can read
b = ''
X0 = 300
FILL = {"all": (READ, "#ffffff", "#ffffff"), "folder": (WRITE, ACC, INK), "session": ("#ffffff", GREY, INK)}
rows = [
    ("Claude Code", "folder after the prompt",
     [("tools", 110, "all", 0), ("identity", 120, "all", 1), ("main prompt", 170, "all", 1), ("your prompt", 150, "session", 0),
      ("environment: folder, date", 290, "session", 1)],
     [("any folder", 3, "writes the environment again")]),
    ("pi", "folder in system prompt",
     [("tools", 110, "all", 1), ("system prompt: skills, model, folder", 390, "folder", 1), ("your prompt", 150, "session", 1)],
     [("same folder", 2, "writes only the prompt"), ("another folder", 1, "writes the system prompt again")]),
    ("OpenCode", "folder in system prompt",
     [("tools", 110, "all", 1), ("instructions", 160, "all", 1), ("skills, date, folder", 230, "folder", 1), ("your prompt", 150, "session", 1)],
     [("same folder", 3, "writes only the prompt"), ("another folder", 2, "writes the skills, date and folder again")]),
]
y = 70
for name, sub, segs, reads in rows:
    b += t(40, y + 30, name, 23, INK, 700, "start") + t(40, y + 58, sub, 19, GREY, 400, "start")
    x, ends = X0, []
    for label, w, kind, bp in segs:
        fill, edge, col = FILL[kind]
        b += f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="8" fill="{fill}" stroke="{edge}" stroke-width="3"/>' + t(x + w / 2, y + 39, label, 19, col, 700)
        x += w
        ends.append(x)
        if bp:
            b += flag(x, y)
    for k, (who, n, note) in enumerate(reads):
        ry = y + 94 + k * 38
        b += f'<path d="M{X0 + 2} {ry - 8}v16M{X0 + 2} {ry}H{ends[n - 1]}M{ends[n - 1]} {ry - 8}v16" fill="none" stroke="{INK}" stroke-width="3"/>'
        b += t(ends[n - 1] + 16, ry + 7, f'<tspan font-weight="700" fill="{INK}">{who}</tspan>: reads this much, {note}', 19, GREY, 400, "start")
    y += 146 + 38 * len(reads)
ly = y - 6
for lx, kind, label in [(40, "all", "same everywhere"), (330, "folder", "same in one folder"), (640, "session", "this session only")]:
    fill, edge, _ = FILL[kind]
    b += f'<rect x="{lx}" y="{ly}" width="54" height="40" rx="8" fill="{fill}" stroke="{edge}" stroke-width="3"/>' + t(lx + 68, ly + 27, label, 19, GREY, 400, "start")
b += flag(930, ly + 40) + t(966, ly + 27, "a breakpoint", 19, GREY, 400, "start") + t(1360, ly + 27, "Not to scale.", 19, GREY, 400, "end")
write("prompt-caching-new-session", 1400, ly + 76, "Where each harness puts the folder, and what a new session reads",
      "The order of the blocks in the first request of each harness, with the breakpoints, and how much a new session can read. Claude Code: tools, identity line and main prompt, which are the same everywhere, with breakpoints after the identity line and the main prompt; then this session's prompt, then the environment with the folder and date, with the last breakpoint. A new session reads up to the main prompt, whatever the folder, and writes the environment again. pi: tools, the same everywhere; the system prompt with the folder, the same in one folder; then the prompt; a breakpoint after each. A new session in the same folder reads up to the system prompt; in another folder it reads only the tools. OpenCode: tools and its own instructions, the same everywhere; then the skills, date and folder, the same in one folder on one day; then the prompt; a breakpoint after each. A new session in the same folder reads all but the prompt; in another folder it reads the tools and the instructions.", b)

# 9. A prompt becomes tokens, and each layer gives every token a query, a key and a value
b = ''
TOK = ["The", "cat", "sat", "on", "the", "mat"]
CX, CW, CG = 420, 140, 16
b += box(30, 44, 330, 84, "“The cat sat on the mat”", "your prompt", sw=3)
b += arrow("M360 86H408", "k", w=3)
b += step(CX, 34, ["1. The prompt is split into tokens"], "start")
for i, w_ in enumerate(TOK):
    x = CX + i * (CW + CG)
    b += f'<rect x="{x}" y="52" width="{CW}" height="68" rx="12" fill="#fff" stroke="{INK}" stroke-width="3"/>' + t(x + CW / 2, 95, w_, 26, INK, 700, "middle", True)
PY = 180
b += panel(30, PY, 1340, 470, "A stack of layers", "one after another")
b += step(60, PY + 96, ["2. Each token carries", "a hidden state down", "the layers"], "start")
LEG = [("h", "hidden state", INK, "#ffffff", INK), ("q", "query", ACC, "#ffffff", ACC), ("k", "key", "#ffffff", INK, ACC), ("v", "value", "#d5ecee", INK, ACC)]
for j, (s_, name, fill, tc, st) in enumerate(LEG):
    y = PY + 182 + j * 46
    b += f'<rect x="60" y="{y}" width="38" height="36" rx="8" fill="{fill}" stroke="{st}" stroke-width="3"/>' + t(79, y + 25, s_, 19, tc, 700, "middle", True)
    b += t(112, y + 26, name, 21, INK, 700, "start")
b += step(60, PY + 400, ["3. Each layer makes", "q, k and v from it.", "They stay there."], "start")
ROWS = [(PY + 90, "layer 1"), (PY + 200, "layer 2"), (PY + 370, "last layer")]
for r, (y, name) in enumerate(ROWS):
    b += t(CX - 16, y + 40, name, 20, GREY, 700, "end")
    for i in range(len(TOK)):
        x = CX + i * (CW + CG)
        hx = x + 16
        b += f'<rect x="{x}" y="{y}" width="32" height="62" rx="8" fill="{INK}"/>' + t(hx, y + 38, "h", 19, "#ffffff", 700, "middle", True)
        b += f'<path d="M{x + 32} {y + 31}H{x + 44}" stroke="{ACC}" stroke-width="3"/>'
        for j, (s_, _, fill, tc, st) in enumerate(LEG[1:]):
            cx = x + 44 + j * 33
            b += f'<rect x="{cx}" y="{y + 8}" width="29" height="46" rx="7" fill="{fill}" stroke="{st}" stroke-width="2.5"/>' + t(cx + 14.5, y + 37, s_, 18, tc, 700, "middle", True)
        if r == 0:
            b += arrow(f"M{hx} 122V{y - 10}", "k", w=3)
        elif r == 1:
            b += arrow(f"M{hx} {ROWS[0][0] + 64}V{y - 10}", "k", w=3)
        else:
            b += t(hx, ROWS[1][0] + 108, "⋮", 30, INK, 700)
            b += arrow(f"M{hx} {y - 44}V{y - 10}", "k", w=3)
write("prompt-caching-tokens-layers", 1400, 680, "A prompt becomes tokens, each token carries a hidden state down the layers, and every layer makes a query, a key and a value from it",
      "The prompt The cat sat on the mat is split into six tokens: The, cat, sat, on, the, mat. Each token carries a "
      "hidden state, one list of numbers, down through a stack of layers. In each layer, a query, a key and a value are "
      "made from the token's hidden state. They stay in that layer. Only the hidden state goes on to the next layer, "
      "down to the last one.", b)

# 10. The same request from two sessions through OpenCode Go: each session reads only what it wrote
b = ''
b += box(40, 110, 300, 120, "Session A", "the request, sent twice")
b += box(40, 400, 300, 120, "Session B", "the same request, twice")
b += box(500, 240, 330, 150, "OpenCode Go", "routes by x-opencode-session", stroke=ACC)
b += arrow("M340 170H420Q440 170 440 190V280Q440 300 460 300H490", "k", w=4)
b += arrow("M340 460H420Q440 460 440 440V350Q440 330 460 330H490", "k", w=4)
b += panel(960, 60, 400, 230, "Where A's requests go", "")
b += row(988, 128, 344, "first", "read 0 of 6,410", "done")
b += row(988, 190, 344, "again", "read 6,400", "pending")
b += panel(960, 350, 400, 230, "Where B's requests go", "")
b += row(988, 418, 344, "first", "read 0 of 6,410", "done")
b += row(988, 480, 344, "again", "read 6,400", "pending")
b += arrow("M830 290H880Q900 290 900 270V195Q900 175 920 175H950", "c", w=4)
b += arrow("M830 340H880Q900 340 900 360V445Q900 465 920 465H950", "c", w=4)
b += step(40, 80, ["1. A sends a request no one has sent before"], "start")
b += step(960, 32, ["2. Nothing to read, then all of it"], "start")
b += step(40, 560, ["3. B sends the same bytes"], "start")
b += step(960, 612, ["4. B reads nothing A wrote"], "start")
write("prompt-caching-opencode-go-sessions", 1400, 640, "The same request from two sessions through OpenCode Go",
      "Session A sends a new request twice through OpenCode Go, which routes by the x-opencode-session header. The first "
      "time it reads 0 of 6,410 tokens from the cache, the second time 6,400. Session B then sends the same request twice "
      "with a different session header. It reads 0 the first time and 6,400 the second: it reads nothing session A wrote.", b)

# 11. The same token at the end of two prompts: the same going into layer 1, different from layer 2 on
b = ''
DARK = "#4a4945"
ROWY = [150, 350, 550]
b += step(300, 44, ["The same token, “it”, at the end of two prompts"], "start")
for p, (px, title, col_, first, rest) in enumerate([
        (300, "The cat sat on the mat because it", ACC, "cat", "the cat sentence"),
        (850, "The bug was in the parser so it", DARK, "bug", "the bug sentence")]):
    b += f'<rect x="{px}" y="70" width="530" height="620" rx="20" fill="{BEIGE}"/>'
    b += t(px + 24, 114, title, 23, INK, 700, "start", True)
    hs = [("it", "#ffffff", INK, INK), (f"it + {first}", "#ffffff", col_, col_), (f"it + {first} + …", "#ffffff", col_, col_)]
    cap = ["the same in both", "different", "very different"]
    for r, y in enumerate(ROWY):
        title_, fill, stroke, tcol = hs[r]
        b += box(px + 20, y, 290, 76, title_, "hidden state", stroke=stroke, fill=fill, tcol=tcol, sw=3 if r == 0 else 4)
        b += arrow(f"M{px + 314} {y + 38}H{px + 344}", "g", w=3)
        for j, name in enumerate(("k", "v")):
            cx = px + 354 + j * 70
            if r == 0:
                b += f'<rect x="{cx}" y="{y + 7}" width="62" height="62" rx="10" fill="#fff" stroke="{INK}" stroke-width="3"/>' + t(cx + 31, y + 46, name, 22, INK, 700, "middle", True)
            else:
                b += f'<rect x="{cx}" y="{y + 7}" width="62" height="62" rx="10" fill="{col_}"/>' + t(cx + 31, y + 46, name, 22, "#ffffff", 700, "middle", True)
        b += t(px + 420, y + 100, cap[r], 18, GREY if r == 0 else col_, 400 if r == 0 else 700)
    mid = px + 165
    b += arrow(f"M{mid} {ROWY[0] + 84}V{ROWY[1] - 10}", "g", w=4)
    b += t(mid + 22, ROWY[0] + 128, "“it” looks back and adds", 19, INK, 400, "start")
    b += t(mid + 22, ROWY[0] + 154, f"what it took: mostly “{first}”", 19, INK, 700, "start")
    b += arrow(f"M{mid} {ROWY[1] + 84}V{ROWY[2] - 10}", "g", dash=True, w=4)
    b += t(mid + 22, ROWY[1] + 128, "each layer adds", 19, INK, 400, "start")
    b += t(mid + 22, ROWY[1] + 154, f"more of {rest}", 19, INK, 700, "start")
b += step(40, ROWY[0] + 32, ["1. Into layer 1:", "only the token"], "start")
b += step(40, ROWY[0] + 126, ["2. Attention", "in layer 1"], "start")
b += step(40, ROWY[1] + 32, ["3. Into layer 2"], "start")
b += step(40, ROWY[1] + 126, ["4. Attention in", "the layers between"], "start")
b += step(40, ROWY[2] + 32, ["5. Into the", "last layer"], "start")
write("prompt-caching-same-word", 1400, 710, "Why the same token gets a different key and value in another prompt",
      "The token it ends two prompts: The cat sat on the mat because it, and The bug was in the parser so it. Going into "
      "layer 1, the hidden state of it is only the token, and its key and value are the same in both prompts. In layer 1, "
      "it looks back and adds what it took: mostly cat in the first prompt, mostly bug in the second. So going into layer "
      "2 the hidden state is different, and so are the key and value made from it. Each later layer adds more of its own "
      "sentence, and by the last layer the two are very different.", b)
