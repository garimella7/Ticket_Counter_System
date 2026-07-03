from sqlalchemy.orm import Session

from app.models.ticket_type import TicketType
from app.schemas.ticket_type import TicketTypeCreate


class TicketTypeRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, ticket: TicketTypeCreate) -> TicketType:

        db_ticket = TicketType(
            name=ticket.name,
            description=ticket.description,
            price=ticket.price
        )

        self.db.add(db_ticket)
        self.db.commit()
        self.db.refresh(db_ticket)

        return db_ticket

    def get_by_name(self, name: str):

        return (
            self.db.query(TicketType)
            .filter(TicketType.name == name)
            .first()
        )

    def get_all(self):

        return (
            self.db.query(TicketType)
            .filter(TicketType.is_active == True)
            .order_by(TicketType.name)
            .all()
        )

    def get_by_id(self, ticket_id: int):

        return (
            self.db.query(TicketType)
            .filter(TicketType.id == ticket_id)
            .first()
        )

    def update(self):

        self.db.commit()

    def deactivate(self, ticket: TicketType):

        ticket.is_active = False

        self.db.commit()
        self.db.refresh(ticket)

        return ticket