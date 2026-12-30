"""Settlement Desk Copilot (SDC) package."""

__version__ = "0.1.0"


def main() -> None:
    """Run the development API server (entry point: `uv run sdc-api`)."""
    import uvicorn

    from sdc.config import get_settings

    settings = get_settings()
    uvicorn.run(
        "sdc.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
