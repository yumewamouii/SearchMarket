from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from searchmarket.api.dependencies import get_user_service
from searchmarket.domain.dto.review_dto import IssueUserIdRequest, IssueUserIdResponse
from searchmarket.services.user_service import UserIdService

router = APIRouter(prefix="/api/v1/users", tags=["user-service"])


@router.post("/issue-id", response_model=IssueUserIdResponse)
def issue_user_id(
    payload: IssueUserIdRequest,
    service: UserIdService = Depends(get_user_service),
) -> IssueUserIdResponse:
    client_id = service.issue_new_id(payload.client_label)
    return IssueUserIdResponse(client_id=client_id)


@router.post("/register", response_model=IssueUserIdResponse)
def register_existing(
    payload: IssueUserIdResponse,
    service: UserIdService = Depends(get_user_service),
) -> IssueUserIdResponse:
    try:
        service.register_existing("external-client", payload.client_id)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    return payload
