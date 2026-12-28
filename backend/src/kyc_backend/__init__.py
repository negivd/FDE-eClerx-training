"""KYC backend package."""

__version__ = "0.1.0"


def main() -> None:
    """Run the development server (entry point: `uv run kyc-backend`)."""
    import uvicorn

    from kyc_backend.config import get_settings

    settings = get_settings()
    uvicorn.run(
        "kyc_backend.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
