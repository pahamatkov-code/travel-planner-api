from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app import models, schemas
import httpx


MAX_PLACES_PER_PROJECT = 10


# -----------------------------
# External API validation
# -----------------------------
async def validate_place_exists(external_id: int) -> bool:
    url = f"https://api.artic.edu/api/v1/artworks/{external_id}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
    return resp.status_code == 200


# -----------------------------
# Project CRUD
# -----------------------------
def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()


def list_projects(db: Session):
    return db.query(models.Project).all()


async def create_project(db: Session, project_in: schemas.ProjectCreate):
    # Validate places count
    if project_in.places and len(project_in.places) > MAX_PLACES_PER_PROJECT:
        raise HTTPException(status_code=400, detail="Maximum 10 places per project")

    # Create project
    project = models.Project(
        name=project_in.name,
        description=project_in.description,
        start_date=project_in.start_date,
    )
    db.add(project)
    db.flush()  # get project.id

    # Add places if provided
    if project_in.places:
        for external_id in project_in.places:
            if not await validate_place_exists(external_id):
                raise HTTPException(
                    status_code=400,
                    detail=f"Place with external_id={external_id} does not exist in Art Institute API",
                )

            place = models.Place(
                external_id=external_id,
                project_id=project.id,
            )
            db.add(place)

    db.commit()
    db.refresh(project)
    return project


def update_project(db: Session, project: models.Project, project_in: schemas.ProjectUpdate):
    project.name = project_in.name
    project.description = project_in.description
    project.start_date = project_in.start_date

    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project: models.Project):
    # Cannot delete if any place is visited
    if any(p.visited for p in project.places):
        raise HTTPException(
            status_code=400,
            detail="Cannot delete project with visited places",
        )

    db.delete(project)
    db.commit()


# -----------------------------
# Places CRUD
# -----------------------------
def list_places_for_project(db: Session, project_id: int):
    return db.query(models.Place).filter(models.Place.project_id == project_id).all()


def get_place(db: Session, project_id: int, place_id: int):
    return db.query(models.Place).filter(
        models.Place.project_id == project_id,
        models.Place.id == place_id,
    ).first()


async def add_place_to_project(db: Session, project: models.Project, external_id: int):
    # Max 10 places
    if len(project.places) >= MAX_PLACES_PER_PROJECT:
        raise HTTPException(status_code=400, detail="Maximum 10 places per project")

    # Prevent duplicates
    for p in project.places:
        if p.external_id == external_id:
            raise HTTPException(status_code=400, detail="Place already exists in this project")

    # Validate via external API
    if not await validate_place_exists(external_id):
        raise HTTPException(
            status_code=400,
            detail=f"Place with external_id={external_id} does not exist in Art Institute API",
        )

    place = models.Place(
        external_id=external_id,
        project_id=project.id,
    )
    db.add(place)
    db.commit()
    db.refresh(place)
    return place


def update_place(db: Session, place: models.Place, place_in: schemas.PlaceUpdate):
    if place_in.notes is not None:
        place.notes = place_in.notes
    if place_in.visited is not None:
        place.visited = place_in.visited

    db.commit()
    db.refresh(place)
    return place


def recompute_project_completed(db: Session, project: models.Project):
    if project.places and all(p.visited for p in project.places):
        project.completed = True
    else:
        project.completed = False

    db.commit()
    db.refresh(project)
    return project
