from Database.database import engine, Base
from Database.models import TelemetryFile, FlightResult

print("Creating UAV database...")

Base.metadata.create_all(bind=engine)

print("UAV database created successfully!")