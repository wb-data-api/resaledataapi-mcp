"""Stdio MCP server wrapping ResaleDataAPI REST endpoints for Vivid Seats, Whatnot & Luxury Watches."""

from __future__ import annotations

import os
from typing import Any, Dict, Optional

import httpx
from mcp.server.fastmcp import FastMCP

DEFAULT_BASE_URL = "https://api.resaledataapi.com"
RAPIDAPI_HOSTS = {
    "vivid": "secondary-ticket-market-data-3d-seat-map-api.p.rapidapi.com",
    "whatnot": "live-commerce-product-seller-shop-intelligence-api.p.rapidapi.com",
    "watches": "luxury-watch-market-price-reference-index-api.p.rapidapi.com",
}

mcp = FastMCP("ResaleDataAPI")


def _build_request_config(service: str) -> tuple[str, Dict[str, str]]:
    """Resolve base URL and auth headers from environment variables."""
    direct_key = os.getenv("RESALEDATA_API_KEY") or os.getenv("RESALEDATAAPI_KEY")
    if direct_key:
        base_url = os.getenv("RESALEDATA_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
        return base_url, {"X-API-Key": direct_key.strip()}

    rapidapi_key = os.getenv("RAPIDAPI_KEY")
    if rapidapi_key:
        host = RAPIDAPI_HOSTS[service]
        return f"https://{host}", {
            "X-RapidAPI-Key": rapidapi_key.strip(),
            "X-RapidAPI-Host": host,
        }

    raise ValueError(
        "Missing API credentials. Set RESALEDATA_API_KEY (direct key) or RAPIDAPI_KEY in environment."
    )


async def _api_get(
    service: str,
    path: str,
    params: Optional[Dict[str, Any]] = None,
) -> Any:
    """Execute a GET request against ResaleDataAPI and return parsed data."""
    base_url, headers = _build_request_config(service)
    clean_params = {k: v for k, v in (params or {}).items() if v is not None and v != ""}
    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.get(f"{base_url}{path}", headers=headers, params=clean_params)
        if resp.status_code >= 400:
            raise ValueError(f"API error HTTP {resp.status_code}: {resp.text[:300]}")
        payload = resp.json()
    return payload.get("data", payload) if isinstance(payload, dict) else payload


@mcp.tool()
async def vivid_search_events(query: str) -> Any:
    """Search Vivid Seats events by keyword (team, artist, venue, or event name)."""
    return await _api_get("vivid", "/v1/vivid-seats/events/search", {"q": query})


@mcp.tool()
async def vivid_event_pricing(production_id: int) -> Any:
    """Get Vivid Seats event pricing summary (min, median, listing & ticket counts)."""
    return await _api_get("vivid", f"/v1/vivid-seats/events/{production_id}/pricing")


@mcp.tool()
async def vivid_event_listings(production_id: int, limit: int = 25) -> Any:
    """Get Vivid Seats ticket listings (section, row, quantity, all-in price) for an event."""
    capped = max(1, min(limit, 100))
    return await _api_get(
        "vivid",
        f"/v1/vivid-seats/events/{production_id}/listings",
        {"limit": capped},
    )


@mcp.tool()
async def vivid_price_history(production_id: int, days: int = 30) -> Any:
    """Get historical Vivid Seats ticket price snapshots and trend summary (Pro/Ultra)."""
    capped_days = max(1, min(days, 365))
    return await _api_get(
        "vivid",
        f"/v1/vivid-seats/events/{production_id}/price-history",
        {"days": capped_days},
    )


@mcp.tool()
async def whatnot_live_shows(feed_id: Optional[str] = None, limit: int = 10) -> Any:
    """List active Whatnot live shows, optionally filtered by category feed_id."""
    capped = max(1, min(limit, 50))
    return await _api_get(
        "whatnot",
        "/v1/whatnot/shows/live",
        {"feed_id": feed_id, "limit": capped},
    )


@mcp.tool()
async def whatnot_show_inventory(show_id: str, limit: int = 20) -> Any:
    """Get shop inventory items and prices for a Whatnot live show."""
    capped = max(1, min(limit, 100))
    return await _api_get(
        "whatnot",
        f"/v1/whatnot/shows/{show_id}/inventory",
        {"limit": capped},
    )


@mcp.tool()
async def whatnot_search_products(query: str, limit: int = 20) -> Any:
    """Search public Whatnot marketplace product listings by keyword."""
    capped = max(1, min(limit, 50))
    return await _api_get(
        "whatnot",
        "/v1/whatnot/search/products",
        {"q": query, "limit": capped},
    )


@mcp.tool()
async def whatnot_seller_inventory(
    username: str,
    query: str = "",
    limit: int = 20,
) -> Any:
    """Get public seller profile, rating, and shop inventory for any Whatnot username."""
    capped = max(1, min(limit, 50))
    return await _api_get(
        "whatnot",
        f"/v1/whatnot/sellers/{username}/inventory",
        {"q": query, "limit": capped},
    )


@mcp.tool()
async def watches_search(
    query: str,
    category: str = "watch",
    currency: str = "USD",
    min_price: float | None = None,
    max_price: float | None = None,
    year_min: int | None = None,
    year_max: int | None = None,
    country_code: str = "",
    seller_type: str = "",
    condition: str = "",
    sort: str = "relevance",
    limit: int = 10,
) -> Any:
    """Search non-PII public luxury watch & horology listings with deep price, year, country, seller, condition & sort filters."""
    capped = max(1, min(limit, 50))
    params: dict[str, Any] = {
        "q": query,
        "category": category,
        "currency": currency.strip().upper() or "USD",
        "sort": sort,
        "limit": capped,
    }
    if min_price is not None:
        params["min_price"] = min_price
    if max_price is not None:
        params["max_price"] = max_price
    if year_min is not None:
        params["year_min"] = year_min
    if year_max is not None:
        params["year_max"] = year_max
    if country_code.strip():
        params["country_code"] = country_code.strip().upper()
    if seller_type.strip():
        params["seller_type"] = seller_type.strip().lower()
    if condition.strip():
        params["condition"] = condition.strip()
    return await _api_get("watches", "/v1/watches/search", params)


@mcp.tool()
async def watches_listing_detail(source_id: str, currency: str = "USD") -> Any:
    """Fetch normalized 17-field non-PII specifications for a single public watch listing."""
    return await _api_get(
        "watches",
        f"/v1/watches/listings/{source_id.strip()}",
        {"currency": currency.strip().upper() or "USD"},
    )


@mcp.tool()
async def watches_reference_market(ref_number: str, currency: str = "USD") -> Any:
    """Compute watch-only market price percentiles (min/p25/median/p75/max/mean) for a reference."""
    return await _api_get(
        "watches",
        f"/v1/watches/references/{ref_number.strip()}/market",
        {"currency": currency.strip().upper() or "USD"},
    )


@mcp.tool()
async def watches_reference_history(ref_number: str, days: int = 90, currency: str = "USD") -> Any:
    """Get historical watch price snapshots (daily min/p25/median/p75/max) for a reference (Pro/Scale)."""
    capped_days = max(1, min(days, 365))
    return await _api_get(
        "watches",
        f"/v1/watches/references/{ref_number.strip()}/history",
        {"days": capped_days, "currency": currency.strip().upper() or "USD"},
    )


def main() -> None:
    """Run the ResaleDataAPI MCP server over stdio."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
