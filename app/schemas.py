from datetime import date
from typing import Optional, List
from pydantic import BaseModel


# -------------------------
# Place Schemas
# -------------------------

class PlaceBase(BaseModel):
    external_id: int
    notes: Optional[str] = None
    visited: bool = False


class PlaceCreate(PlaceBase):
    pass


class PlaceUpdate(BaseModel):
    notes: Optional[str] = None
    visited: Optional[bool] = None


class PlaceInDB(PlaceBase):
    id: int

    class Config:
        orm_mode = True


# -------------------------
# Project Schemas
# -------------------------

class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    start_date: Optional[date] = None


class ProjectCreate(ProjectBase):
    places: Optional[List[int]] = None  # external IDs


class ProjectUpdate(ProjectBase):
    pass


class ProjectInDB(ProjectBase):
    id: int
    completed: bool
    places: List[PlaceInDB] = []

    class Config:
        orm_mode = True
