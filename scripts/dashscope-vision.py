#!/usr/bin/env python3
"""DashScope Qwen-VL vision chat - supports [IMG_DATA] blocks, image URLs, and local paths."""

import base64
import io
import json
import os
import re
import sys
import urllib.request

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

API_KEY = os.environ.get("DASHSCOPE_API_KEY", "")
API_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
MODEL = "qwen-vl-max"

if not API_KEY:
    raise SystemExit("Missing DASHSCOPE_API_KEY environment variable.")

prompt = sys.stdin.read()
content = []

img_data_re = re.compile(r"\[IMG_DATA\](.*?)\[/IMG_DATA\]", re.DOTALL)
img_blocks = img_data_re.findall(prompt)
clean_prompt = img_data_re.sub("", prompt).strip()

embedded_images = []
for block in img_blocks:
    for match in re.finditer(r"IMAGE_\d+:\s*(data:\w+/[\w.+-]+;base64,[A-Za-z0-9+/=]+)", block):
        embedded_images.append(match.group(1))

image_urls = list(set(re.findall(
    r"https?://[\d.]+:?\d*/uploads/[\w.-]+\.(?:jpe?g|png|gif|webp|bmp)",
    prompt,
    re.IGNORECASE,
)))

local_paths = list(set(re.findall(
    r"(?:[A-Z]:[/\\]|[/\\])[\w./\\-]+\.(?:jpe?g|png|gif|webp|bmp)",
    prompt,
    re.IGNORECASE,
)))

text = clean_prompt if embedded_images else prompt
content.append({"type": "text", "text": text})

for img_url in embedded_images:
    content.append({
        "type": "image_url",
        "image_url": {"url": img_url},
    })

seen = set()
for url in image_urls:
    if url in seen:
        continue
    seen.add(url)
    try:
        req = urllib.request.Request(url)
        img_data = urllib.request.urlopen(req, timeout=10).read()
        if len(img_data) < 64:
            continue
        b64 = base64.b64encode(img_data).decode("ascii")
        ext = url.rsplit(".", 1)[-1].lower().split("?")[0]
        mime = f"image/{ext}" if ext in ("png", "gif", "webp", "bmp") else "image/jpeg"
        content.append({
            "type": "image_url",
            "image_url": {"url": f"data:{mime};base64,{b64}"},
        })
    except Exception as exc:
        content.append({
            "type": "text",
            "text": f"\n[Failed to download image {url}: {exc}]",
        })

for local_path in local_paths:
    normalized = os.path.normpath(local_path)
    if normalized in seen or not os.path.isfile(normalized):
        continue
    seen.add(normalized)
    try:
        with open(normalized, "rb") as file_obj:
            img_data = file_obj.read()
        if len(img_data) < 64:
            continue
        b64 = base64.b64encode(img_data).decode("ascii")
        ext = normalized.rsplit(".", 1)[-1].lower().split("?")[0]
        mime = f"image/{ext}" if ext in ("png", "gif", "webp", "bmp") else "image/jpeg"
        content.append({
            "type": "image_url",
            "image_url": {"url": f"data:{mime};base64,{b64}"},
        })
    except Exception as exc:
        content.append({
            "type": "text",
            "text": f"\n[Failed to read image {normalized}: {exc}]",
        })

if len(content) == 1 and content[0]["type"] == "text":
    content = prompt

data = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": content}]}).encode()
req = urllib.request.Request(
    API_URL,
    data=data,
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    },
)
resp = urllib.request.urlopen(req)
body = json.loads(resp.read())
if "choices" in body:
    print(body["choices"][0]["message"]["content"])
else:
    print(f"API Error: {json.dumps(body, ensure_ascii=False)}")
