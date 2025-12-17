from __future__ import annotations

from fastapi import APIRouter, Depends

from searchmarket.api.dependencies import get_container
from searchmarket.domain.dto.review_dto import ReviewSourceDTO
from searchmarket.domain.repositories.base import ReviewSourceRepository

router = APIRouter(prefix="/api/v1/sources", tags=["sources"])


@router.get("", response_model=list[ReviewSourceDTO])
def list_sources(repo: ReviewSourceRepository = Depends(lambda: get_container().source_repo)) -> list[ReviewSourceDTO]:
    sources = []
    for slug, source in repo.list_all().items():
        sources.append(
            ReviewSourceDTO(
                id=source.idx.value,
                name=source.name,
                base_url=source.base_url,
                location=source.location,
                provider=source.provider.name,
            )
        )
    return sources
