# MALE UAV Digital Twin

A secure UAV telemetry analysis and monitoring system that combines encrypted flight data, AI-assisted anomaly detection, engineering safety checks, flight-health scoring, and historical flight records in a single Streamlit application.

## Overview

```text
Excel / CSV Telemetry
        ↓
Fernet Encryption
        ↓
Encrypted .enc Payload
        ↓
Secure Decryption
        ↓
Telemetry Analysis
   ┌────┴───────────────┐
   ↓                    ↓
AI Anomaly Detection   Engineering Checks
   └────────┬───────────┘
            ↓
      Flight Health Score
            ↓
      SQLite Database
            ↓
       Flight History
```

## Features

- Excel / CSV telemetry upload
- Fernet-based encryption and decryption
- Secure encrypted telemetry payloads
- AI-assisted anomaly detection using Isolation Forest
- Engineering checks for RPM, Cylinder Head Temperature (CHT), and Oil Pressure
- Severity-based flight health scoring
- Post-flight analysis summary
- SQLite database for telemetry metadata and flight results
- Flight History dashboard
- Re-analysis without creating duplicate results for the same telemetry file
- Interactive live telemetry monitor with gauges and trend visualization

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Language | Python |
| Database | SQLite |
| ORM | SQLAlchemy |
| Encryption | Cryptography / Fernet |
| AI / ML | Scikit-learn / Isolation Forest |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |

## Project Structure

```text
MAIN CODES/
│
├── Backend/
│   ├── __init__.py
│   └── database_service.py
│
├── Converter/
│   └── encrypt_data.py
│
├── Database/
│   ├── __init__.py
│   ├── database.py
│   └── models.py
│
├── Frontend/
│   └── app.py
│
├── create_database.py
├── requirements.txt
├── README.md
└── uav_engine_ai.pkl
```

## Database Design

### `telemetry_files`

Stores metadata about uploaded and encrypted telemetry files, including the original filename, encrypted filename, file size, encryption method, status, and upload time.

### `flight_results`

Stores the latest completed analysis linked to a telemetry file, including total records, maximum RPM, maximum CHT, minimum/maximum oil pressure, anomaly count, health score, and analysis time.

Relationship:

```text
telemetry_files
      │
      │ telemetry_file_id
      ↓
flight_results
```

## AI Anomaly Detection

The application uses an Isolation Forest model to identify telemetry patterns that differ from its learned baseline.

An AI anomaly means:

> A statistically unusual telemetry pattern.

It does **not automatically mean a physical aircraft fault**.

For that reason, the application combines AI anomaly detection with engineering safety thresholds.

## Health Scoring

The flight-health score is severity-weighted.

It considers:

- AI anomaly rate
- Engineering warning events
- Engineering critical events

Critical engineering conditions have greater influence than statistical AI anomalies. The post-flight report also provides explanations for the resulting score.

## Running the Project

### 1. Install dependencies

From the project root:

```powershell
python -m pip install -r requirements.txt
```

### 2. Create the database

```powershell
python create_database.py
```

### 3. Start the application

```powershell
python -m streamlit run Frontend/app.py
```

## Typical Workflow

1. Upload an Excel or CSV telemetry file.
2. Generate or provide a Fernet key.
3. Encrypt the telemetry payload.
4. Open the Live Telemetry Monitor.
5. Upload the encrypted `.enc` file.
6. Start the telemetry stream.
7. Review AI anomaly alerts and engineering conditions.
8. Review the final health score and explanations.
9. Open Flight History to review stored results.

## Security

Do **not** commit sensitive or generated local files to a public repository.

Recommended ignored files include:

```text
*.key
*.enc
*.db
*.db-shm
*.db-wal
.env
__pycache__/
```

Keep encryption keys private and never publish real private flight data.

## Notes

- The project is designed as a local Streamlit application.
- SQLite is used for local persistence.
- The AI model provides anomaly-pattern detection and should not be treated as a certified aircraft diagnostic system.
- Engineering thresholds and health-scoring rules are application logic and should be validated before real-world operational use.

## Status

**Core application:** Working

**Database integration:** Working

**AI anomaly detection:** Working

**Flight analysis and health scoring:** Working

**Flight History:** Working
