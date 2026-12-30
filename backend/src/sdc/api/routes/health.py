from fastapi import APIRouter

from sdc import __version__
from sdc.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str | bool]:
    return {"status": "ok", "version": __version__, "use_mocks": get_settings().use_mocks}
