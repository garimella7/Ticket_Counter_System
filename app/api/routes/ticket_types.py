from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services.ticket_type_service import TicketTypeService

from app.database.session import get_db
from app.schemas.ticket_type import (
    TicketTypeCreate,
    TicketTypeResponse,
    TicketTypeUpdate
)

router = APIRouter(
    prefix="/ticket-types",
    tags=["Ticket Types"]
)


@router.post("/", response_model=TicketTypeResponse)
def create_ticket_type(
    ticket: TicketTypeCreate,
    db: Session = Depends(get_db)
):
    service = TicketTypeService(db)

    try:
        return service.create_ticket_type(ticket)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/", response_model=list[TicketTypeResponse])
def get_all_ticket_types(
    db: Session = Depends(get_db)
):
    service = TicketTypeService(db)
    return service.get_all_ticket_types()

@router.get("/{ticket_id}", response_model=TicketTypeResponse)
def get_ticket_type_by_id(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    service = TicketTypeService(db)

    try:
        return service.get_ticket_type_by_id(ticket_id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
@router.put("/{ticket_id}", response_model=TicketTypeResponse)
def update_ticket_type(
    ticket_id: int,
    ticket: TicketTypeUpdate,
    db: Session = Depends(get_db)
):
    service = TicketTypeService(db)

    try:
        return service.update_ticket_type(
            ticket_id,
            ticket
        )

    except ValueError as e:
        if str(e) == "Ticket Type not found.":
            raise HTTPException(
                status_code=404,
                detail=str(e)
            )

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    

@router.delete("/{ticket_id}", response_model=TicketTypeResponse)
def deactivate_ticket_type(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    service = TicketTypeService(db)

    try:
        return service.deactivate_ticket_type(ticket_id)

    except ValueError as e:

        if str(e) == "Ticket Type not found.":
            raise HTTPException(
                status_code=404,
                detail=str(e)
            )

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )