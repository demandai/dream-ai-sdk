"""Generate your first AI video in 5 lines."""

from dream_ai import DreamClient

client = DreamClient(api_key="your_api_key_here")

video = client.generate(
    photo="headshot.jpg",
    script="Hello! Welcome to the future of video creation. "
           "With Dream AI, anyone can create professional videos "
           "from just a single photo. No camera needed.",
    resolution="720p",
)

print(f"Video ready: {video.url}")
print(f"Duration:    {video.duration}")
print(f"Cost:        {video.cost}")
