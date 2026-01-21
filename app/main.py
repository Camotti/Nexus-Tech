from fastapi import FastAPI
# Este archivo enciende la api
app = FastAPI(title="Nexus Tech Api")

@app.get("/")
def root():
    return {"message": "Welcome to Nexus Tech API"}
