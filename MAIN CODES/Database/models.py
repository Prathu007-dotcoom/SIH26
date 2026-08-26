from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func

from .database import Base


class TelemetryFile(Base):

    __tablename__ = "telemetry_files"

    id = Column(Integer, primary_key=True, index=True)

    original_filename = Column(
        String,
        nullable=False
    )

    encrypted_filename = Column(
        String,
        nullable=False
    )

    file_size = Column(Integer)

    encryption_method = Column(
        String,
        default="Fernet"
    )

    status = Column(
        String,
        default="Encrypted"
    )

    uploaded_at = Column(
        DateTime,
        server_default=func.now()
    )


class FlightResult(Base):

    __tablename__ = "flight_results"

    id = Column(Integer, primary_key=True, index=True)

    telemetry_file_id = Column(
        Integer,
        ForeignKey("telemetry_files.id"),
        nullable=False
    )

    total_records = Column(Integer)

    max_rpm = Column(Float)

    max_cht = Column(Float)

    min_oil = Column(Float)

    max_oil = Column(Float)

    anomaly_count = Column(Integer)

    health_score = Column(Float)

    analyzed_at = Column(
        DateTime,
        server_default=func.now()
    )