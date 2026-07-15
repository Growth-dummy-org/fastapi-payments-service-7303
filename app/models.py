from pydantic import BaseModel


class Payments(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
