from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def accueil():
    return {"message": "Version 2 : déployée automatiquement !"}

@app.get("/health")
def health():
    return {"status": "ok"}
