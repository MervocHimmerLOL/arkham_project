from pydantic import BaseModel, Field


class Detective(BaseModel):
    name: str
    clue_count: int
    location_id: int
