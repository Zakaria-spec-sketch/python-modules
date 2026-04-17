from datetime import datetime
from enum import Enum
from typing import List
from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10,
                           description="Unique crew member ID")
    name: str = Field(..., min_length=2, max_length=50,
                      description="Full name of the crew member")
    rank: Rank = Field(..., description="Crew rank")
    age: int = Field(..., ge=18, le=80,
                     description="Age of the crew member")
    specialization: str = Field(..., min_length=3, max_length=30,
                                description="Area of expertise")
    years_experience: int = Field(..., ge=0, le=50,
                                  description="Years of experience")
    is_active: bool = Field(True,
                            description="Indicates if the crew member"
                            " is currently active")


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15,
                            description="Unique mission identifier")
    mission_name: str = Field(..., min_length=3, max_length=100,
                              description="Name of the mission")
    destination: str = Field(..., min_length=3, max_length=50,
                             description="Mission destination")
    launch_date: datetime = Field(...,
                                  description="Launch date and time")
    duration_days: int = Field(..., ge=1, le=3650,
                               description="Mission duration in days")
    crew: List[CrewMember] = Field(..., min_length=1, max_length=12,
                                   description="List of crew members")
    mission_status: str = Field("planned",
                                description="Current mission status")
    budget_millions: float = Field(..., ge=1.0, le=10000.0,
                                   description="Mission budget in "
                                   "millions USD")

    @model_validator(mode="after")
    def validate_mission(self) -> 'SpaceMission':
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        if not any(m.rank in (Rank.captain, Rank.commander
                              ) for m in self.crew):
            raise ValueError("Mission must have at least one "
                             "Commander or Captain ")

        if self.duration_days > 365:
            experienced = sum(m.years_experience >= 5 for m in self.crew)
            if experienced < len(self.crew) / 2:
                raise ValueError("Long missions need 50% experienced crew")

        if not all(m.is_active for m in self.crew):
            raise ValueError("All crew members must be active")

        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 40)

    # Valid
    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date="2025-01-01T00:00:00",
        duration_days=900,
        budget_millions=2500.0,
        crew=[
            {
                "member_id": "C01",
                "name": "Sarah Connor",
                "rank": "commander",
                "age": 40,
                "specialization": "Mission Command",
                "years_experience": 10,
            },
            {
                "member_id": "C02",
                "name": "John Smith",
                "rank": "lieutenant",
                "age": 35,
                "specialization": "Navigation",
                "years_experience": 6,
            },
            {
                "member_id": "C03",
                "name": "Alice Johnson",
                "rank": "officer",
                "age": 39,
                "specialization": "Engineering",
                "years_experience": 3,
            }
        ],
    )

    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) - "
              f"{member.specialization}")

    print("\n" + "=" * 40)

    # Invalid
    try:
        SpaceMission(
            mission_id="M002221",
            mission_name="Bad Mission",
            destination="Moon",
            launch_date="2025-01-01T00:00:00",
            duration_days=100,
            budget_millions=100.0,
            crew=[
                {
                    "member_id": "C11",
                    "name": "John",
                    "rank": "officer",
                    "age": 30,
                    "specialization": "Tech",
                    "years_experience": 2,
                }
            ],
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
