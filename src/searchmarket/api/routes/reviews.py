from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from searchmarket.api.dependencies import get_aggregator
from searchmarket.domain.dto.review_dto import AggregateRequestDTO, AggregateResponseDTO, ReviewDTO
from searchmarket.domain.entities.models import Review, ServiceId
from searchmarket.services.review_aggregator import ReviewAggregatorService

router = APIRouter(prefix="/api/v1/reviews", tags=["reviews"])


def _to_review_dto(review: Review) -> ReviewDTO:
    return ReviewDTO(
        id=review.idx.value,
        service_id=review.service_id.value,
        source_id=review.source_id.value,
        title=review.title,
        body=review.body,
        rating=review.rating,
        written_at=review.written_at,
        service_slug=review.extra.service_slug if review.extra else "",
        source_slug=review.extra.source_slug if review.extra else "",
    )


@router.post("/aggregate", response_model=AggregateResponseDTO)
def aggregate_reviews(
    payload: AggregateRequestDTO,
    aggregator: ReviewAggregatorService = Depends(get_aggregator),
) -> AggregateResponseDTO:
    try:
        service_id = ServiceId(value=payload.service_id)
    except Exception as exc:  # pragma: no cover - defensive branch
        raise HTTPException(status_code=400, detail="Invalid service id") from exc
    try:
        reviews = aggregator.aggregate(service_id=service_id, limit=payload.limit)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return AggregateResponseDTO(reviews=[_to_review_dto(review) for review in reviews])
