from fastapi import FastAPI
from database import engine, Base, SessionLocal
from models import Donnee

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Backend IoT fonctionne correctement"}

@app.post("/ajouter/{temp}")
def ajouter_donnee(temp: float):
    db = SessionLocal()
    nouvelle = Donnee(temperature=temp)
    db.add(nouvelle)
    db.commit()
    db.close()
    return {"message": "Donnée ajoutée", "temperature": temp}
@app.get("/donnees")
def lire_donnees():
    db = SessionLocal()
    donnees = db.query(Donnee).all()
    db.close()
    return donnees