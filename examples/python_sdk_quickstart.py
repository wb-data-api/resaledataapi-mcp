"""Minimal Python REST SDK example for ResaleDataAPI."""

import os
import httpx

API_KEY = os.environ.get("RESALEDATA_API_KEY", "YOUR_RESALEDATA_API_KEY")
BASE_URL = "https://api.resaledataapi.com"


def main() -> None:
    headers = {"X-API-Key": API_KEY}
    with httpx.Client(base_url=BASE_URL, headers=headers, timeout=20.0) as client:
        events = client.get("/v1/vivid-seats/events/search", params={"q": "Lakers"}).json()
        print("Vivid Seats events:", events.get("data", [])[:3])

        shows = client.get("/v1/whatnot/shows/live", params={"limit": 3}).json()
        print("Whatnot live shows:", shows.get("data", [])[:3])


if __name__ == "__main__":
    main()
