# ResaleDataAPI MCP Server & Python SDK

[![MCP](https://img.shields.io/badge/MCP-Streamable%20HTTP%20%26%20Stdio-0ea5e9)](https://mcp.resaledataapi.com/mcp/)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-3.1%20Docs-22c55e)](https://api.resaledataapi.com/docs)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Official **Model Context Protocol (MCP) Server** and Python client examples for **[ResaleDataAPI](https://resaledataapi.com)** — giving AI agents (Claude Desktop, Cursor, Windsurf, OpenAI Agents) and developers sub-second access to:

- **Secondary Ticket Market Data (Vivid Seats compatible):** Real-time event search, all-in ticket pricing analytics, section/row listings, and 3D seat map zone metadata.
- **Live Commerce & Collectible Market Intelligence (Whatnot compatible):** Active live shows, shop inventory, keyword product search, and seller shop catalogs.
- **Luxury Watch & Horology Market Data (Brand-Neutral):** 17 non-PII fields across 5 categories (`watch`, `strap`, `part`, `accessory`, `clock`), watch-only market percentiles (`min/p25/median/p75/max`), and historical reference snapshots.

> **No headless browser overhead.** Powered by edge-cached HTTP transport with 30–120s TTLs, structured JSON envelopes, and native MCP Streamable HTTP + Stdio support.

---

## Quick Start

### Option 1: Remote MCP Server (Zero Install)

Connect directly to the hosted Streamable HTTP endpoint from **Claude Desktop**, **Cursor**, or any MCP-compatible client:

- **Endpoint:** `https://mcp.resaledataapi.com/mcp/`
- **Header:** `X-API-Key: YOUR_RESALEDATA_API_KEY`

See [`examples/cursor_mcp.json`](examples/cursor_mcp.json) and [`examples/claude_desktop_config.json`](examples/claude_desktop_config.json).

### Option 2: Local Stdio MCP via `uvx` or `pip`

Run locally over `stdio` using either a direct **`RESALEDATA_API_KEY`** or a free **`RAPIDAPI_KEY`** from RapidAPI Sandbox:

```bash
uvx --from git+https://github.com/wb-data-api/resaledataapi-mcp.git resaledataapi-mcp
```

Or install with `pip`:

```bash
pip install git+https://github.com/wb-data-api/resaledataapi-mcp.git
```

#### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "resaledataapi": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/wb-data-api/resaledataapi-mcp.git",
        "resaledataapi-mcp"
      ],
      "env": {
        "RESALEDATA_API_KEY": "YOUR_RESALEDATA_API_KEY"
      }
    }
  }
}
```

> Using RapidAPI Free Sandbox? Replace `RESALEDATA_API_KEY` with `"RAPIDAPI_KEY": "YOUR_RAPIDAPI_KEY"`.

---

## Available MCP Tools (12 Stdio / 13 Remote Tools)

| Tool Name | Market | Description | Key Parameters |
| :--- | :--- | :--- | :--- |
| `vivid_search_events` | Ticketing | Search events by team, artist, venue, or keyword | `query` |
| `vivid_event_pricing` | Ticketing | Get min, median, listing count, and ticket count summary | `production_id` |
| `vivid_event_listings` | Ticketing | Fetch section, row, quantity, and all-in ticket prices | `production_id`, `limit` |
| `vivid_price_history` | Ticketing | Get historical price snapshots and trend summary (Pro/Ultra) | `production_id`, `days` |
| `whatnot_live_shows` | Live Commerce | List active live streams, optionally by category feed | `feed_id`, `limit` |
| `whatnot_show_inventory` | Live Commerce | Retrieve shop items and prices inside a live show | `show_id`, `limit` |
| `whatnot_search_products` | Live Commerce | Search public marketplace product listings by keyword | `query`, `limit` |
| `whatnot_seller_inventory` | Live Commerce | Get public seller profile, rating, and shop inventory | `username`, `query`, `limit` |
| `watches_search` | Horology | Search non-PII public watch & horology listings | `query`, `category`, `limit` |
| `watches_listing_detail` | Horology | Fetch normalized 17-field non-PII listing specs | `source_id`, `currency` |
| `watches_reference_market` | Horology | Compute watch-only price percentiles for a reference | `ref_number`, `currency` |
| `watches_reference_history` | Horology | Historical daily price snapshots for a reference (Pro/Scale) | `ref_number`, `days`, `currency` |

---

## Also Available On

- **Interactive API Docs (OpenAPI 3.1 / Scalar):** [api.resaledataapi.com/docs](https://api.resaledataapi.com/docs)
- **Live Data Demos (No Key Required):** [Ticket Demo](https://resaledataapi.com/vivid-seats-demo/) · [Live Commerce Demo](https://resaledataapi.com/whatnot-demo/) · [Watch Price Demo](https://resaledataapi.com/watch-price-demo/)
- **RapidAPI Free Sandbox:**
  - [Secondary Ticket Market Data & 3D Seat Map API](https://rapidapi.com/To%C3%A0nNguy%E1%BB%85n%C4%90%E1%BB%A9c/api/secondary-ticket-market-data-3d-seat-map-api)
  - [Live Commerce, Product & Seller Shop Intelligence API](https://rapidapi.com/To%C3%A0nNguy%E1%BB%85n%C4%90%E1%BB%A9c/api/live-commerce-product-seller-shop-intelligence-api)
- **Apify Store (Pay-Per-Event Actors):**
  - [Vivid Seats Fast API Scraper](https://apify.com/wbapidata/vivid-seats-fast-api-scraper) (`$0.60 / 1,000 items`)
  - [Whatnot Live Inventory Scraper](https://apify.com/wbapidata/whatnot-live-inventory-scraper) (`$0.45 / 1,000 items`)
- **AI Agent Discovery:** [`llms.txt`](https://resaledataapi.com/llms.txt) · [`llms-full.txt`](https://resaledataapi.com/llms-full.txt) · [`/.well-known/mcp.json`](https://resaledataapi.com/.well-known/mcp.json)

---

## Python REST Quickstart

See [`examples/python_sdk_quickstart.py`](examples/python_sdk_quickstart.py):

```python
import httpx

headers = {"X-API-Key": "YOUR_RESALEDATA_API_KEY"}
with httpx.Client(base_url="https://api.resaledataapi.com", headers=headers) as client:
    events = client.get("/v1/vivid-seats/events/search", params={"q": "Lakers"}).json()
    shows = client.get("/v1/whatnot/shows/live", params={"limit": 5}).json()
```

---

## Legal & Trademark Notice

ResaleDataAPI is an independent data infrastructure service and is not affiliated with, endorsed by, or sponsored by Vivid Seats or Whatnot. All product names and trademarks belong to their respective owners and are referenced solely to describe compatible public catalog data schemas.
