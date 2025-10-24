from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import date
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from database import SessionLocal, engine
from models import Base, Event, Participant

app = FastAPI(title="Campus Event Registration Platform with Authentication")

# ------------------------------
# CORS & FRONTEND SETUP
# ------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

@app.get("/")
def read_root():
    return FileResponse("frontend/index.html")


# ------------------------------
# DATABASE INITIALIZATION
# ------------------------------
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ------------------------------
# AUTH CONFIG
# ------------------------------
ADMIN_TOKEN = "secret123"

def verify_admin(token: str = Query(None, description="Masukkan token admin untuk akses penuh")):
    """Verifikasi token admin"""
    if token != ADMIN_TOKEN:
        raise HTTPException(status_code=401, detail="Token admin salah atau tidak diberikan")
    return True


# ------------------------------
# CRUD EVENT (ADMIN ONLY)
# ------------------------------
@app.post("/admin/events", tags=["Admin - Events"])
def admin_create_event(
    title: str,
    date: date,
    location: str,
    quota: int,
    db: Session = Depends(get_db),
    verified: bool = Depends(verify_admin)
):
    """Admin menambahkan event baru"""
    event = Event(title=title, date=date, location=location, quota=quota)
    db.add(event)
    db.commit()
    db.refresh(event)
    return {"message": "Event created successfully", "event": event}


@app.put("/admin/events/{event_id}", tags=["Admin - Events"])
def admin_update_event(
    event_id: int,
    title: str,
    location: str,
    db: Session = Depends(get_db),
    verified: bool = Depends(verify_admin)
):
    """Admin mengubah data event"""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    event.title = title
    event.location = location
    db.commit()
    return {"message": "Event updated successfully", "event": event}


@app.delete("/admin/events/{event_id}", tags=["Admin - Events"])
def admin_delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    verified: bool = Depends(verify_admin)
):
    """Admin menghapus event"""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    db.delete(event)
    db.commit()
    return {"message": "Event deleted successfully"}


# ------------------------------
# USER - VIEW & REGISTER
# ------------------------------
@app.get("/events", tags=["User - Events"])
def get_events(db: Session = Depends(get_db)):
    """User melihat daftar semua event"""
    return db.query(Event).all()


@app.post("/register", tags=["User - Register"])
def register_participant(name: str, email: str, event_id: int, db: Session = Depends(get_db)):
    """User mendaftar ke event"""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    count = db.query(Participant).filter(Participant.event_id == event_id).count()
    if count >= event.quota:
        raise HTTPException(status_code=400, detail="Event quota full")

    participant = Participant(name=name, email=email, event_id=event_id)
    db.add(participant)
    db.commit()
    db.refresh(participant)
    return {"message": "Registration successful", "participant": participant}


@app.get("/participants", tags=["Admin - Participants"])
def get_participants(db: Session = Depends(get_db), verified: bool = Depends(verify_admin)):
    """Admin melihat semua peserta"""
    return db.query(Participant).all()
