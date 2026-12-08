from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def accueil():
    return {"message": "Bonjour !"}

@app.get("/health")
def health():
    return {"status": "ok"}
