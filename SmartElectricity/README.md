# VoltWatch — Smart Electricity Usage & Anomaly Monitoring

A Django college-project starter with consumer accounts, meter management, kWh readings, estimated bills, and explainable anomaly alerts.

## Features
- Consumer registration and login
- Admin/officer roles through Django admin and Profile
- Meter and consumer management
- Manual electricity readings (kWh)
- Rule-based unusual-pattern screening
- Alert review workflow
- Indicative bill calculation
- SQLite database for easy local setup

## Run on Windows (PowerShell)
1. Extract the ZIP and open the `SmartElectricity` folder in VS Code.
2. Create and activate a virtual environment:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install packages:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Create database tables:
   ```powershell
   python manage.py migrate
   ```
5. Create admin account:
   ```powershell
   python manage.py createsuperuser
   ```
6. Start server:
   ```powershell
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/

## First-time setup
- Register a normal account at `/register/`.
- Log into `/admin/` with the superuser.
- In Profiles, change your intended department account role to `admin` or `officer`.
- Add meters in the app's Consumers page (admin/officer role) and assign them to registered users.
- Add readings from the dashboard.

## Important notes
- The current version accepts manual/demo readings. Real-time IoT requires compatible meters, a secure gateway/API and hardware integration.
- Detection is a simple explainable anomaly-screening baseline, not a validated theft classifier. An alert is not proof of theft; authorized staff must verify it.
- Billing is an estimate and does not reproduce an electricity distribution company's official tariff rules.
- For production: configure a strong secret key, `DEBUG=0`, HTTPS, secure database credentials, backups, access controls, audit logs, and a verified alert model before real deployment.
