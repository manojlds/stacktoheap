"""Diagrams for src/content/blog/prompt-caching-part-4.mdx. Run: python3 scripts/diagrams/prompt-caching-part-4.py"""
from lib import *

# The setup: script -> LiteLLM -> recording proxy -> OpenAI / Anthropic
b = ''
b += box(20, 140, 200, 130, "Script", "plays the app")
b += box(370, 140, 220, 130, "LiteLLM", "the AI gateway", stroke=ACC)
b += box(740, 140, 220, 130, "Recorder", "saves each request", stroke=GREY, dash=True)
b += box(1090, 60, 296, 120, "OpenAI", "Chat or Responses API")
b += box(1090, 230, 296, 120, "Anthropic", "Messages API")
# requests, left to right
b += arrow("M220 190H362")
b += t(295, 146, "Chat", 17, ACC, 700) + t(295, 166, "Completions", 17, ACC, 700)
b += arrow("M590 190H732")
b += t(665, 146, "provider's", 17, ACC, 700) + t(665, 166, "own format", 17, ACC, 700)
b += arrow("M960 190H1025V120H1082")
b += arrow("M960 220H1025V290H1082")
# replies come back translated
b += arrow("M370 235H228", "g", dash=True, w=4)
b += t(295, 262, "replies,", 17, GREY) + t(295, 282, "translated back", 17, GREY)
write("prompt-caching-gateway-setup", 1400, 400, "The setup",
      "A script plays the app and sends Chat Completions requests to LiteLLM, the AI gateway. LiteLLM translates each "
      "request into the provider's own format and sends it on through a recording proxy, which saves every request, to "
      "OpenAI (Chat Completions or Responses API) or Anthropic (Messages API). Replies come back to the script translated "
      "back into Chat Completions format.", b)
