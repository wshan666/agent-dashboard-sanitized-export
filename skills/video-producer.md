# Video Producer

Use this guide when creating short promo or demo videos from local HTML scenes plus narration.

## Requirements

- Node.js with Puppeteer for rendering frames
- FFmpeg for encoding MP4
- Python 3 with `edge-tts` available if narration is needed

Prefer tools from `PATH`. If your machine needs custom binaries, set environment variables or adjust local scripts instead of hard-coding machine-specific paths into the repo.

## Repository layout

```text
marketing/
  narration/      # UTF-8 narration text files
  assets/         # HTML animation scenes
  output/         # generated MP4 files (ignored)
```

## Typical flow

### 1. Prepare narration

Create a UTF-8 text file under `marketing/narration/`.

### 2. Render frames

```bash
node scripts/render-frames.js marketing/assets/<scene>.html <frames-dir> <duration-seconds>
```

### 3. Generate narration audio

```bash
python scripts/gen-narration.py marketing/narration/video_01.txt .tmp/narration.mp3
```

### 4. Encode final video

```bash
ffmpeg -y -framerate 2 -i <frames-dir>/frame_%04d.png -i .tmp/narration.mp3 \
  -c:v libx264 -preset fast -crf 23 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -shortest output.mp4
```

### One-command helper

```bash
bash scripts/make-video.sh <html-file> <output.mp4> <duration-sec> [narration-file.txt]
```

## Output policy

- generated videos belong in `marketing/output/`
- generated media should stay untracked in git
- keep source HTML and narration files, not rendered artifacts
