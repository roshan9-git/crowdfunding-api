# crowdfunding-api
"i am working on a semester project ,for that i need to learn fastapi as a backend . so learning by building a project would be geneficial in my opinion so i am learining it through AI."
i have learnt about routes, function, import tools . get,post apis. from get API we can read the data already been made but in post we can actuall create our.

# in language of AI
# crowdfunding-api

A backend API for a crowdfunding app, built with Python and FastAPI.
Users can view campaigns and create new ones. Data is stored in memory for now,
and PostgreSQL comes later.

## Routes

- `GET /` - welcome message
- `GET /health` - is the server alive
- `GET /campaigns` - list all campaigns (optional filter: `?min_goal=60000`)
- `GET /campaigns/stats` - totals: count, total goal, total raised, percent funded
- `GET /campaigns/{campaign_id}` - show one campaign, or 404 if it doesn't exist
- `POST /campaigns` - create a campaign (title at least 3 characters, goal above 0)

## Run it

```bash
uv sync
uv run fastapi dev app/main.py
```

Then open http://127.0.0.1:8000/docs