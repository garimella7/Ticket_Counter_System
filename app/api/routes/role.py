from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.role import (
    RoleCreate,
    RoleUpdate,
    RoleResponse
)
from app.services.role_service import RoleService

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


@router.post("/", response_model=RoleResponse)
def create_role(
    role: RoleCreate,
    db: Session = Depends(get_db)
):
    service = RoleService(db)

    try:
        return service.create_role(role)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/", response_model=list[RoleResponse])
def get_all_roles(
    db: Session = Depends(get_db)
):
    service = RoleService(db)
    return service.get_all_roles()


@router.get("/{role_id}", response_model=RoleResponse)
def get_role_by_id(
    role_id: int,
    db: Session = Depends(get_db)
):
    service = RoleService(db)

    try:
        return service.get_role_by_id(role_id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.put("/{role_id}", response_model=RoleResponse)
def update_role(
    role_id: int,
    role: RoleUpdate,
    db: Session = Depends(get_db)
):
    service = RoleService(db)

    try:
        return service.update_role(role_id, role)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.delete("/{role_id}", response_model=RoleResponse)
def deactivate_role(
    role_id: int,
    db: Session = Depends(get_db)
):
    service = RoleService(db)

    try:
        return service.deactivate_role(role_id)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )