"""
Dream AI Client — Generate AI videos from a photo and script.

Usage:
    from dream_ai import DreamClient
    client = DreamClient(api_key="your_key")
    video = client.generate(photo="me.jpg", script="Hello world!")
"""

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:
    import requests
except ImportError:
    requests = None


@dataclass
class Video:
    """A generated AI video."""
    id: str
    url: str
    duration: str
    resolution: str
    cost: str
    status: str
    thumbnail_url: str = ""
    index: int = 0


class Library:
    """Browse the Dream AI video library."""

    def __init__(self, client: "DreamClient"):
        self._client = client

    def browse(self, category: str = "all", page: int = 1, limit: int = 20) -> list:
        resp = self._client._get("/api/library/videos", {
            "category": category, "page": page, "limit": limit
        })
        return resp.get("videos", [])

    def search(self, query: str) -> list:
        resp = self._client._get("/api/library/search", {"q": query})
        return resp.get("results", [])


class Marketplace:
    """Upload and sell videos on the marketplace."""

    def __init__(self, client: "DreamClient"):
        self._client = client

    def upload(self, video_id: str, price: float, title: str, description: str = "") -> dict:
        return self._client._post("/api/marketplace/list", {
            "video_id": video_id,
            "price": price,
            "title": title,
            "description": description,
        })

    def browse(self, category: str = "all") -> list:
        resp = self._client._get("/api/marketplace/browse", {"category": category})
        return resp.get("listings", [])


class DreamClient:
    """Client for Dream AI video generation.

    Args:
        api_key: Your Dream AI API key (get one at dream.hmyk.ai)
        base_url: API base URL (default: production)

    Example:
        >>> client = DreamClient(api_key="dk_xxxx")
        >>> video = client.generate(photo="me.jpg", script="Hello!")
        >>> print(video.url)
    """

    BASE_URL = "https://dream.hmyk.ai"

    def __init__(self, api_key: str, base_url: str = BASE_URL):
        if requests is None:
            raise ImportError("pip install requests")
        self.base_url = base_url.rstrip("/")
        self._session = requests.Session()
        self._session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        })
        self.library = Library(self)
        self.marketplace = Marketplace(self)

    def generate(
        self,
        script: str,
        photo: Optional[str] = None,
        photo_url: Optional[str] = None,
        resolution: str = "720p",
        scene: str = "default",
    ) -> Video:
        """Generate an AI video from a photo and script.

        Args:
            script: The text/speech for the video
            photo: Local file path to a photo
            photo_url: URL of a photo (alternative to local file)
            resolution: "720p" or "1080p"
            scene: Scene template name

        Returns:
            Video object with URL and metadata
        """
        if photo and not photo_url:
            photo_url = self._upload_photo(photo)

        resp = self._post("/api/generate", {
            "photo_url": photo_url,
            "script": script,
            "resolution": resolution,
            "scene": scene,
        })

        task_id = resp["task_id"]
        return self._poll_result(task_id)

    def batch_generate(
        self,
        scripts: list,
        photo: Optional[str] = None,
        photo_url: Optional[str] = None,
        scene: str = "default",
        resolution: str = "720p",
    ) -> list:
        """Generate multiple videos from the same photo with different scripts."""
        if photo and not photo_url:
            photo_url = self._upload_photo(photo)

        videos = []
        for i, script in enumerate(scripts):
            video = self.generate(
                script=script,
                photo_url=photo_url,
                resolution=resolution,
                scene=scene,
            )
            video.index = i + 1
            videos.append(video)

        return videos

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _upload_photo(self, path: str) -> str:
        """Upload a local photo and return its URL."""
        file_path = Path(path)
        with open(file_path, "rb") as f:
            resp = self._session.post(
                f"{self.base_url}/api/upload",
                files={"file": (file_path.name, f, "image/jpeg")},
            )
        resp.raise_for_status()
        return resp.json()["url"]

    def _poll_result(self, task_id: str, timeout: int = 120) -> Video:
        """Poll for video generation result."""
        start = time.time()
        while time.time() - start < timeout:
            resp = self._get(f"/api/task/{task_id}")
            if resp.get("status") == "completed":
                return Video(
                    id=task_id,
                    url=resp["video_url"],
                    duration=resp.get("duration", ""),
                    resolution=resp.get("resolution", "720p"),
                    cost=resp.get("cost", ""),
                    status="completed",
                    thumbnail_url=resp.get("thumbnail_url", ""),
                )
            if resp.get("status") == "failed":
                raise RuntimeError(f"Video generation failed: {resp.get('error')}")
            time.sleep(3)
        raise TimeoutError(f"Video generation timed out after {timeout}s")

    def _get(self, path: str, params: dict = None) -> dict:
        resp = self._session.get(f"{self.base_url}{path}", params=params)
        resp.raise_for_status()
        return resp.json()

    def _post(self, path: str, data: dict) -> dict:
        resp = self._session.post(f"{self.base_url}{path}", json=data)
        resp.raise_for_status()
        return resp.json()
