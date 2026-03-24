<p align="center">
  <img src="assets/dream-ai-banner.png" width="100%">
</p>

<h1 align="center">🎬 Dream AI SDK — AI Video Generation</h1>

<p align="center">
  <b>One Photo + One Script = Professional AI Video in Minutes</b>
</p>

<p align="center">
  <a href="https://dream.hmyk.ai"><img src="https://img.shields.io/badge/🎬_DEMO-Try_Now-purple?style=for-the-badge" /></a>
  <a href="#"><img src="https://img.shields.io/badge/license-Apache_2.0-blue?style=for-the-badge" /></a>
  <a href="#"><img src="https://img.shields.io/badge/python-3.10+-green?style=for-the-badge&logo=python" /></a>
</p>

---

## What is Dream AI?

**Dream AI** turns a single photo into a professional AI-generated video. Upload a selfie, type your script, and get a studio-quality video in minutes — no camera, no actors, no editing.

```
1 Photo + 1 Script → AI Video (720p/1080p) → Share or Sell on Marketplace
```

### Use Cases

| Scenario | Example |
|----------|---------|
| 🎤 Keynote Speech | Turn your headshot into a TED-style talk |
| 💼 Sales Pitch | Create personalized video proposals |
| 📚 Online Course | Generate lecture videos at scale |
| 🛍️ Product Demo | Showcase products with AI presenters |
| 🎭 Short Drama | Create AI-powered short films |

---

## Quick Start

### Install

```bash
pip install dream-ai-sdk
```

### Generate a Video — 5 Lines

```python
from dream_ai import DreamClient

client = DreamClient(api_key="your_api_key")

video = client.generate(
    photo="headshot.jpg",
    script="Hello! I'm excited to show you how AI is changing video creation.",
    resolution="720p",
)

print(video.url)       # https://dream.hmyk.ai/v/abc123
print(video.duration)  # "12s"
print(video.cost)      # "$2.40"
```

### Generate from URL

```python
video = client.generate(
    photo_url="https://example.com/my-photo.jpg",
    script="Welcome to our product launch...",
    scene="conference_stage",    # Built-in scene templates
    resolution="1080p",
)
```

### Batch Generation

```python
scripts = [
    "Welcome to module 1...",
    "In this lesson we'll cover...",
    "Let's summarize what we learned...",
]

videos = client.batch_generate(
    photo="teacher.jpg",
    scripts=scripts,
    scene="classroom",
)

for v in videos:
    print(f"Episode {v.index}: {v.url}")
```

---

## Video Library & Marketplace 🛒

Dream AI includes a **Video Library** with 1000+ ready-made AI videos, and a **Marketplace** where creators can sell their videos.

```python
# Browse the video library
library = client.library.browse(category="business")
for video in library:
    print(f"{video.title} — {video.views} views")

# Upload your video to the marketplace
listing = client.marketplace.upload(
    video_id="my_video_123",
    price=50.00,
    title="Professional AI Sales Pitch",
)
print(f"Listed at: {listing.url}")
```

### Earn Passive Income 💰

Upload quality videos → Get selected for the library → Earn revenue share every time a member watches.

---

## Pricing

| Plan | Price | Videos | Words |
|------|-------|--------|-------|
| Pay-as-you-go | $10 min | 1 | ~125 words |
| Monthly | $29/mo | 5 | 750 words |
| Annual | $249/yr | 60 | 9,000 words |

---

## Full Platform

This SDK connects to the Dream AI platform. For the full experience:

<p align="center">
  <a href="https://dream.hmyk.ai">
    <img src="assets/platform-screenshot.png" width="80%">
  </a>
  <br>
  <b>👆 dream.hmyk.ai — Full platform with Video Library, Marketplace & Studio</b>
</p>

---

## License

Apache License 2.0 — See [LICENSE](LICENSE) for details.

Built with ❤️ by [DEMAND AI](https://dream.hmyk.ai)
