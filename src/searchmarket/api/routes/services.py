from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from searchmarket.api.dependencies import get_service_factory, get_service_repo
from searchmarket.domain.dto.review_dto import ServiceCreateDTO, ServiceDTO
from searchmarket.domain.factories.review_factory import ServiceFactory
from searchmarket.domain.entities.models import ServiceId
from searchmarket.domain.repositories.base import ServiceRepository

router = APIRouter(prefix="/api/v1/services", tags=["services"])


def _to_dto(service) -> ServiceDTO:
    return ServiceDTO(
        id=service.idx.value,
        name=service.name,
        description=service.description,
        category=service.category,
        sources=list(service.source_slugs),
        tags=list(service.tags),
    )


@router.post("", response_model=ServiceDTO)
def create_service(
    payload: ServiceCreateDTO,
    factory: ServiceFactory = Depends(get_service_factory),
    repo: ServiceRepository = Depends(get_service_repo),
) -> ServiceDTO:
    service = factory.build(
        name=payload.name,
        description=payload.description,
        category=payload.category,
        sources=payload.sources,
        tags=payload.tags,
    )
    repo.add(service)
    return _to_dto(service)


@router.get("", response_model=list[ServiceDTO])
def list_services(repo: ServiceRepository = Depends(get_service_repo)) -> list[ServiceDTO]:
    return [_to_dto(service) for service in repo.list_all()]


@router.get("/{service_id}", response_model=ServiceDTO)
def get_service(service_id: str, repo: ServiceRepository = Depends(get_service_repo)) -> ServiceDTO:
    from uuid import UUID

    try:
        uuid_value = UUID(service_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Invalid service id") from exc
    service = repo.get(ServiceId(value=uuid_value))
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    return _to_dto(service)
