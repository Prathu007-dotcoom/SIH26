from Database.database import SessionLocal
from Database.models import TelemetryFile, FlightResult


def save_telemetry_file(
    original_filename,
    encrypted_filename,
    file_size,
    encryption_method="Fernet",
    status="Encrypted"
):
    """
    Save information about an encrypted telemetry file
    into the database.
    """

    db = SessionLocal()

    try:
        telemetry_file = TelemetryFile(
            original_filename=original_filename,
            encrypted_filename=encrypted_filename,
            file_size=file_size,
            encryption_method=encryption_method,
            status=status
        )

        db.add(telemetry_file)
        db.commit()
        db.refresh(telemetry_file)

        return telemetry_file.id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def save_flight_result(
    telemetry_file_id,
    total_records,
    max_rpm,
    max_cht,
    min_oil,
    max_oil,
    anomaly_count,
    health_score
):
    """
    Save the latest completed flight analysis for a telemetry file.

    If a result already exists for the telemetry file, update that row
    instead of creating another duplicate result.
    """

    db = SessionLocal()

    try:
        flight_result = (
            db.query(FlightResult)
            .filter(FlightResult.telemetry_file_id == telemetry_file_id)
            .order_by(FlightResult.id.desc())
            .first()
        )

        if flight_result is None:
            flight_result = FlightResult(
                telemetry_file_id=telemetry_file_id
            )
            db.add(flight_result)

        flight_result.total_records = total_records
        flight_result.max_rpm = max_rpm
        flight_result.max_cht = max_cht
        flight_result.min_oil = min_oil
        flight_result.max_oil = max_oil
        flight_result.anomaly_count = anomaly_count
        flight_result.health_score = health_score

        db.commit()
        db.refresh(flight_result)

        return flight_result.id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

def get_telemetry_file_id(encrypted_filename):
    """
    Find the telemetry_files database ID for an existing encrypted file.
    """

    db = SessionLocal()

    try:
        telemetry_file = (
            db.query(TelemetryFile)
            .filter(TelemetryFile.encrypted_filename == encrypted_filename)
            .order_by(TelemetryFile.id.desc())
            .first()
        )

        return telemetry_file.id if telemetry_file else None

    finally:
        db.close()
