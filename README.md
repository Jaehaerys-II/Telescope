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

The site and API are public and have no authentication. Do not use this deployment for sensitive financial data. Render's free services may sleep when idle.

## Local development

Use Python 3.10 or newer and Node.js 22.12 or newer. Install Python dependencies with `pip install -r requirements.txt`, then run `python main.py`. In `my-app`, run `npm ci` followed by `npm run dev`. By default the frontend uses `http://localhost:5001` and the API allows `http://localhost:5173`. If Vite uses a different port, set `CORS_ORIGINS` to its exact origin before starting Flask. Set `VITE_API_URL` before starting Vite to use a different API.

## Fictional demo and storage

Run `flask --app Controller.Main_AI:app seed-demo` to create the fictional demo user and records. Run it before starting the API, or while it is running; rerunning it leaves the existing demo user and records untouched. Open **user profile** and enable **Demo data** to show the sample charts on Dashboard, Income, and Expenses. The setting starts off on each page load. `/api/demo` returns the records as JSON; without seeding, the endpoint returns 404. The dataset is entirely invented, including a flat 15% tax rate; it is not tax advice.

SQLite stores data by default in `instance/finance.sqlite3`. Set `FINANCE_DATABASE_PATH` to choose another file; use the same path for the seed command and server. Database files are ignored by Git, but keep them private and back them up separately. SQLite on Render's ephemeral filesystem will not survive redeployments or restarts; use persistent storage or seed again after deployment. The API has no authentication and the demo endpoint is public, so never put personal data in the demo account.

Application access goes through the `FinanceRepository` contract in `Model/repository.py`; a replacement backend can implement that contract and be supplied through the Flask `FINANCE_REPOSITORY_FACTORY` configuration. The demo seeder only creates a new demo account and does not provide editing or migration of existing accounts.
