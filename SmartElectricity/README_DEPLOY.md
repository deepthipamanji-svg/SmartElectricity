# Render deployment notes

This project is configured for local SQLite development and Render PostgreSQL deployment.

## GitHub
Create a new empty GitHub repository named `SmartElectricity` (do not add README/license/gitignore because these files already exist). From the project root:

```powershell
git init
git add .
git commit -m "Initial VoltWatch project"
git branch -M main
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/SmartElectricity.git
git push -u origin main
```

Replace YOUR-GITHUB-USERNAME with your GitHub username.

## Render
You can use the included `render.yaml` with Render Blueprint, or create a PostgreSQL database and Web Service manually. Blueprint provisions a free PostgreSQL database and web service where free plans are available.

For manual setup:
- Build Command: `bash build.sh`
- Start Command: `gunicorn config.wsgi:application`
- Environment variables:
  - `DATABASE_URL`: Internal Database URL from the Render PostgreSQL instance
  - `DJANGO_SECRET_KEY`: Generate a strong secret value
  - `DJANGO_DEBUG`: `0`

Do not commit database URLs or secret keys to GitHub.

## Important
Free Render PostgreSQL databases have time limits and free web services can sleep while idle. Check current plan limits before relying on this for long-term data storage. This is a student/demo app; review security, privacy, backups, and anomaly detection accuracy before real-world use.
