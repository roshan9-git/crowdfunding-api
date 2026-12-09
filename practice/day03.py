from helpers import percent_funded
campaign1 = {"title": "Clean Water Project", "goal": 50000, "raised": 60000}
campaign2= {"title": "library","goal":0,"raised":12500}
campaigns=[campaign1,campaign2, {"title": "hospital-fund", "goal": 200000, "raised": 23000}]

for c in campaigns:
    try :
        pct=percent_funded(c["goal"],c["raised"])
        print(f"{c['title']}: {pct}% funded")
    except ValueError:
        print(f"{c['title']}:cannot calculate funding.(Goal must be greater than zero)")
    
        