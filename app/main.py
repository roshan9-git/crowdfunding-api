from fastapi import FastAPI,HTTPException
from helpers import percent_funded
from pydantic import BaseModel, Field

app=FastAPI()
campaign1 = {"id":1,"title": "Clean Water Project", "goal": 50000, "raised": 60000}
campaign2= {"id":2,"title": "library","goal":100000,"raised":12500}
campaigns=[campaign1,campaign2, {"id":3,"title": "hospital-fund", "goal": 200000, "raised": 23000}]

class CampaignCreate(BaseModel):
    title: str = Field(min_length=3)
    goal:float= Field(gt=0)

@app.get("/")
def read_root():
    return {"message": "Hello, crowdfunding!"}
    
@app.get("/health")    
def status():    
    return {"status": "ok"}

@app.get("/campaigns")
def list_campaigns(min_goal: float=0):
    result=[]
    for c in campaigns:
        if c["goal"]>=min_goal:
            result.append(c)
    return result

@app.get("/campaigns/stats")
def campaign_stats():
    total_goal=0
    total_raised=0

    for c in campaigns:
        total_goal=total_goal + c["goal"]
        total_raised=total_raised+ c["raised"]

    try:
        funded_percent = percent_funded(total_goal, total_raised)
    except ValueError:
        funded_percent=0.0
    return {
        "count":len(campaigns),
        "total_goal":total_goal,
        "total_raised" : total_raised,
        "funded_percent": funded_percent,
    }

@app.get("/campaigns/{campaign_id}")
def get_campaign(campaign_id: int):
    for c in campaigns:
        if c["id"]==campaign_id:
            return c 
    raise HTTPException(status_code=404, detail="Campaign not found")

@app.post("/campaigns", status_code=201)
def create_campaign(data: CampaignCreate):
    highest=0
    for c in campaigns:
        if c['id']>highest:
            highest=c['id']

    new_id= highest+1
    new_campaign = {
        "id": new_id,
        "title": data.title,
        "goal": data.goal,
        "raised": 0,
    }
    campaigns.append(new_campaign)
    return new_campaign

@app.put("/campaigns/{campaign_id}")
def update_campaign(campaign_id: int ,data: CampaignCreate):
    for c in campaigns:
        if c["id"]==campaign_id:
            c["title"] = data.title 
            c["goal"] = data.goal
            return c
    raise HTTPException(status_code=404, detail="Campaign not found")

@app.delete("/campaigns/{campaign_id}", status_code=204)
def delete_campaign(campaign_id: int):
    for c in campaigns:
        if c["id"] == campaign_id:
            campaigns.remove(c)
            return
    raise HTTPException(status_code=404, detail="Campaign not found")



