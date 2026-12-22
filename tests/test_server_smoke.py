"""Smoke tests for resaledataapi_mcp server configuration and tool registration."""

from resaledataapi_mcp.server import _build_request_config, mcp


def test_tools_registered() -> None:
    names = set(mcp._tool_manager._tools.keys())
    expected = {
        "vivid_search_events",
        "vivid_event_pricing",
        "vivid_event_listings",
        "vivid_price_history",
        "whatnot_live_shows",
        "whatnot_show_inventory",
        "whatnot_search_products",
        "whatnot_seller_inventory",
    }
    assert expected.issubset(names)


def test_direct_and_rapidapi_config(monkeypatch) -> None:
    monkeypatch.setenv("RESALEDATA_API_KEY", "rda_test_123")
    monkeypatch.delenv("RAPIDAPI_KEY", raising=False)
    url, headers = _build_request_config("vivid")
    assert url == "https://api.resaledataapi.com"
    assert headers["X-API-Key"] == "rda_test_123"

    monkeypatch.delenv("RESALEDATA_API_KEY", raising=False)
    monkeypatch.setenv("RAPIDAPI_KEY", "rapid_test_456")
    url2, headers2 = _build_request_config("whatnot")
    assert "rapidapi.com" in url2
    assert headers2["X-RapidAPI-Key"] == "rapid_test_456"
