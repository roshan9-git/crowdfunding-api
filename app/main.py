from fastapi import FastAPI 

app=FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, crowdfunding!"}
    
@app.get("/health")    
def status():    
    return {"status": "ok"}

