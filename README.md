# Finance App

## Deploy on Render

The React dashboard and Flask API are separate services. Push this project to a GitHub repository, excluding secrets and local environments. Do not commit real financial data.

1. In Render, create a **Web Service** connected to the repository. Leave the root directory at the repository root, select Python, and use:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn Controller.Main_AI:app`
   - Environment variable: `PYTHON_VERSION=3.12.0`
2. Create a **Static Site** connected to the same repository:
   - Root directory: `my-app`
   - Build command: `npm ci && npm run build`
   - Publish directory: `dist`
   - Environment variable: `NODE_VERSION=22.12.0`
   - Environment variable: `VITE_API_URL=https://YOUR-API.onrender.com` (use the web service URL, without a path)
3. Set `CORS_ORIGINS=https://YOUR-SITE.onrender.com` on the web service, using the static site's exact HTTPS origin without a trailing slash. Save and redeploy the web service. For multiple frontend origins, separate them with commas.
4. Open the static site's URL and verify that the dashboard loads. Share that URL. Push updates to the connected GitHub branch to trigger new deployments; frontend environment variables are embedded at build time and require a frontend rebuild when changed.

The site and API are public and have no authentication. The dashboard is currently the only available screen; do not use this deployment for sensitive financial data. Render's free services may sleep when idle.

## Local development

Use Python 3.10 or newer and Node.js 22.12 or newer. Install Python dependencies with `pip install -r requirements.txt`, then run `python main.py`. In `my-app`, run `npm ci` followed by `npm run dev`. By default the frontend uses `http://localhost:5001` and the API allows `http://localhost:5173`. If Vite uses a different port, set `CORS_ORIGINS` to its exact origin before starting Flask. Set `VITE_API_URL` before starting Vite to use a different API.# Telescope
# Telescope
# Telescope
