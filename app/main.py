from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import schemas, crud, models


app = FastAPI(
    title="Travel Planner API",
    version="1.0.0",
    description="API for managing travel projects and places using Art Institute of Chicago API"
)

# Створюємо таблиці при старті
Base.metadata.create_all(bind=engine)


# -----------------------------
# Projects
# -----------------------------
@app.get("/projects", response_model=list[schemas.ProjectInDB])
def list_projects(db: Session = Depends(get_db)):
    return crud.list_projects(db)


@app.post("/projects", response_model=schemas.ProjectInDB, status_code=status.HTTP_201_CREATED)
async def create_project(project_in: schemas.ProjectCreate, db: Session = Depends(get_db)):
    project = await crud.create_project(db, project_in)
    return project


@app.get("/projects/{project_id}", response_model=schemas.ProjectInDB)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@app.put("/projects/{project_id}", response_model=schemas.ProjectInDB)
def update_project(project_id: int, project_in: schemas.ProjectUpdate, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    updated = crud.update_project(db, project, project_in)
    return updated


@app.delete("/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    crud.delete_project(db, project)
    return


# -----------------------------
# Places
# -----------------------------
@app.get("/projects/{project_id}/places", response_model=list[schemas.PlaceInDB])
def list_places(project_id: int, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    return crud.list_places_for_project(db, project_id)


@app.post("/projects/{project_id}/places", response_model=schemas.PlaceInDB, status_code=status.HTTP_201_CREATED)
async def add_place(project_id: int, place_in: schemas.PlaceCreate, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    place = await crud.add_place_to_project(db, project, place_in.external_id)

    # Якщо передані notes — оновлюємо
    if place_in.notes:
        place.notes = place_in.notes
        db.commit()
        db.refresh(place)

    return place


@app.get("/projects/{project_id}/places/{place_id}", response_model=schemas.PlaceInDB)
def get_place(project_id: int, place_id: int, db: Session = Depends(get_db)):
    place = crud.get_place(db, project_id, place_id)
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")
    return place


@app.put("/projects/{project_id}/places/{place_id}", response_model=schemas.PlaceInDB)
def update_place(project_id: int, place_id: int, place_in: schemas.PlaceUpdate, db: Session = Depends(get_db)):
    place = crud.get_place(db, project_id, place_id)
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")

    updated = crud.update_place(db, place, place_in)

    # Перераховуємо статус проекту
    project = crud.get_project(db, project_id)
    crud.recompute_project_completed(db, project)

    return updated
