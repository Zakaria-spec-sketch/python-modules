from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(..., min_length=5, max_length=15,
                            description="Unique contact identifier")
    timestamp: datetime = Field(...,
                                description="Date and time of the contact")
    location: str = Field(..., min_length=3, max_length=100,
                          description="Location where the contact occurred")
    contact_type: ContactType = Field(...,
                                      description="Type of alien contact")
    signal_strength: float = Field(..., ge=0.0, le=10.0,
                                   description="Signal strength on a scale "
                                   "from 0 to 10")
    duration_minutes: int = Field(..., ge=1, le=1440,
                                  description="Duration of contact in minutes")
    witness_count: int = Field(..., ge=1, le=100,
                               description="Number of witnesses present")
    message_received: Optional[str] = Field(None, max_length=500,
                                            description="Message received "
                                            "during contact (if any)")
    is_verified: bool = Field(False,
                              description="Indicates whether the contact has "
                              "been verified")

    @model_validator(mode="after")
    def check_rules(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")

        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact must be verified")

        if self.contact_type == ContactType.telepathic and (
         self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least 3 wi"
                             "tnesses")

        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals must include a message")

        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 40)

    # Valid
    contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp="2024-01-01T12:00:00",
        location="Area 51, Nevada",
        contact_type="radio",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
    )

    print("Valid contact:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: '{contact.message_received}'")
    print("\n" + "=" * 40)
    print("Expected validation error:")

    # Invalid
    try:
        AlienContact(
            contact_id="AC_002",
            timestamp="2024-01-01T12:00:00",
            location="Mars Base",
            contact_type="telepathic",
            signal_strength=5.0,
            duration_minutes=30,
            witness_count=1,
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
