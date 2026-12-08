campaign1 = {"title": "Clean Water Project", "goal": 50000, "raised": 60000}
campaign2= {"title": "library","goal":100000,"raised":12500}
campaigns=[campaign1,campaign2, {"title": "hospital-fund", "goal": 200000, "raised": 23000}]
def percent_funded(goal:float,raised:float) -> float:
    percent=(raised/goal)*100
    return percent 

for c in campaigns:
    pct= percent_funded(c["goal"],c["raised"])
    print(f"{c['title' ]}:{pct}% funded")
  
