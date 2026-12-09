from fastapi import FastAPI 

app=FastAPI()
campaign1 = {"id":1,"title": "Clean Water Project", "goal": 50000, "raised": 60000}
campaign2= {"id":2,"title": "library","goal":100000,"raised":12500}
campaigns=[campaign1,campaign2, {"id":3,"title": "hospital-fund", "goal": 200000, "raised": 23000}]
@app.get("/")
def read_root():
    return {"message": "Hello, crowdfunding!"}
    
@app.get("/health")    
def status():    
    return {"status": "ok"}

@app.get("/campaigns")
def list_campaigns():
    return campaigns