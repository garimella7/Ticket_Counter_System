from sqlalchemy.orm import Session

from app.repositories.ticket_type_repository import TicketTypeRepository
from app.schemas.ticket_type import TicketTypeCreate, TicketTypeUpdate


class TicketTypeService:

    def __init__(self, db: Session):
        self.repository = TicketTypeRepository(db)

    def create_ticket_type(self, ticket: TicketTypeCreate):

        existing = self.repository.get_by_name(ticket.name)

        if existing:
            raise ValueError("Ticket Type already exists.")

        return self.repository.create(ticket)

    def get_all_ticket_types(self):
        return self.repository.get_all()

    def get_ticket_type_by_id(self, ticket_id: int):

        ticket = self.repository.get_by_id(ticket_id)

        if not ticket:
            raise ValueError("Ticket Type not found.")

        return ticket

    def update_ticket_type(self, ticket_id: int, ticket_data: TicketTypeUpdate):

        ticket = self.repository.get_by_id(ticket_id)

        if not ticket:
            raise ValueError("Ticket Type not found.")

        existing = self.repository.get_by_name(ticket_data.name)

        if existing and existing.id != ticket_id:
            raise ValueError("Ticket Type already exists.")

        ticket.name = ticket_data.name
        ticket.description = ticket_data.description
        ticket.price = ticket_data.price

        self.repository.update()

        return ticket

    def deactivate_ticket_type(self, ticket_id: int):

        ticket = self.repository.get_by_id(ticket_id)

        if not ticket:
            raise ValueError("Ticket Type not found.")

        if not ticket.is_active:
            raise ValueError("Ticket Type is already inactive.")

        return self.repository.deactivate(ticket)