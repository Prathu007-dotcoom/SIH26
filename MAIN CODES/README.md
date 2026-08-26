# MALE UAV Digital Twin

## Overview
A Streamlit-based MALE UAV Digital Twin for secure telemetry processing, AI-assisted anomaly detection, engineering fault detection, flight-health scoring, and flight history storage.

## Main Features
- Excel/CSV telemetry upload
- Fernet-based telemetry encryption and decryption
- SQLite database for telemetry metadata and flight results
- Isolation Forest anomaly detection
- Engineering safety checks for RPM, CHT, and oil pressure
- Severity-weighted flight health score
- Post-flight analysis and explanations
- Flight History dashboard
- Duplicate-result prevention for repeated analysis of the same telemetry file

## Project Structure
```text
MAIN CODES/
├── Backend/
├── Converter/
├── Database/
├── Frontend/
├── create_database.py
├── uav_engine_ai.pkl
├── secure_telemetry.enc
└── uav_secret.key
```

## Run the Application
From the `MAIN CODES` folder:

```powershell
python -m streamlit run Frontend/app.py
```

## Database
The project uses SQLite. The database file is:

```text
Database/uav_database.db
```

Main tables:
- `telemetry_files` — stores encrypted-file metadata
- `flight_results` — stores completed flight-analysis results

## Important Security Note
`uav_secret.key` is the encryption key. Keep it private and do not upload it to GitHub or public repositories.

## AI Anomaly Detection
The project uses Isolation Forest to identify telemetry patterns that differ from the learned baseline. An AI anomaly means the pattern is statistically unusual; it is not automatically a physical aircraft fault.

Engineering thresholds are used separately to identify actual RPM, CHT, and oil-pressure violations.

## Final Demo Flow
1. Upload Excel/CSV telemetry.
2. Encrypt the telemetry payload.
3. Open the Live Telemetry & AI Monitor.
4. Upload the `.enc` file and start the stream.
5. Review AI anomalies and engineering warnings/critical events.
6. Review the final health score.
7. Open Flight History to inspect the stored result.
