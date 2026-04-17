from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10,
                            description="Unique station identifier")
    name: str = Field(..., min_length=1, max_length=50,
                      description="Name of the space station")
    crew_size: int = Field(..., ge=1, le=20,
                           description="Number of crew members onboard")
    power_level: float = Field(..., ge=0.0, le=100.0,
                               description="Current power level percentage")
    oxygen_level: float = Field(..., ge=0.0, le=100.0,
                                description="Current oxygen level percentage")
    last_maintenance: datetime = Field(...,
                                       description="date and time")
    is_operational: bool = Field(True,
                                 description="if the station is operational")
    notes: Optional[str] = Field(None, max_length=200,
                                 description="Additional notes about "
                                 "the station")


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)

    # Valid
    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2024-01-01T10:00:00",
    )

    print("Valid station created:")
    print("ID:", station.station_id)
    print("Name:", station.name)
    print("Crew:", station.crew_size, "people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational:
        print("Status: Operational")
    else:
        print("Status: Not Operational")

    print("\n" + "=" * 40)
    # Invalid
    try:
        SpaceStation(
            station_id="BAD",
            name="Broken Station",
            crew_size=50,  # invalid
            power_level=100.0,
            oxygen_level=50.0,
            last_maintenance="2024-01-01T10:00:00",
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
