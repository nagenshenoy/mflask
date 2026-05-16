# MF Analysis Dashboard (Flask)

Production-ready Flask wrapper around the MF analysis dashboard. The Flask
backend serves the dashboard UI and proxies the public `api.mfapi.in`
endpoints, removing the dependency on third-party CORS proxies.

## Endpoints

| Route | Purpose |
|-------|---------|
| `GET /` | Dashboard UI |
| `GET /healthz` | Health probe |
| `GET /api/mf/search?q=<query>` | Scheme search (proxied) |
| `GET /api/mf/<scheme_code>` | Full NAV history (proxied) |
| `GET /api/mf/<scheme_code>/latest` | Latest NAV (proxied) |

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py            # http://localhost:5000
# or
gunicorn app:app -b 0.0.0.0:5000
```

## Deploy to Vercel

```bash
npm i -g vercel
vercel        # preview
vercel --prod # production
```

`vercel.json` routes every request to the Flask app via `@vercel/python`.

## Project layout

```
.
├── app.py              # Flask app + mfapi.in proxy
├── templates/
│   └── index.html      # Dashboard UI (Chart.js, vanilla JS)
├── static/             # (reserved for future assets)
├── requirements.txt
├── vercel.json         # Vercel Python runtime config
├── Procfile            # Heroku/Render/Railway compatible
└── runtime.txt
```

The dashboard's `fetch()` is patched on load to rewrite any `api.mfapi.in`
or CORS-proxy URL to the local `/api/mf/...` routes, so all upstream calls
flow through the Flask backend.
