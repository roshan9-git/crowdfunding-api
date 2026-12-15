from fastapi import FastAPI
from app.routers import campaigns

app=FastAPI()
app.include_router(campaigns.router)

@app.get("/")
def read_root():
    return {"message": "Hello, crowdfunding!"}
    
@app.get("/health")    
def status():    
    return {"status": "ok"}

