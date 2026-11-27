from typing import Any


def get_clinic_state(clinic_id: str, current_time: str) -> dict:
    """Return the current simulated clinic state."""

    if not clinic_id or not isinstance(clinic_id, str):
        return {"status": "error", "error_type": "permanent", "message": "Invalid clinic ID"}

    if not current_time or not isinstance(current_time, str):
        return {"status": "error", "error_type": "permanent", "message": "Invalid current time"}

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "current_time": current_time,
        "doctors": [
            {
                "doctor_id": "D1",
                "specialty": "Family Medicine",
                "waiting_patients": ["P1", "P2", "P3"],
                "average_treatment_minutes": 15
            },
            {
                "doctor_id": "D2",
                "specialty": "Family Medicine",
                "waiting_patients": ["P4"],
                "average_treatment_minutes": 15
            },
            {
                "doctor_id": "D3",
                "specialty": "Pediatrics",
                "waiting_patients": ["P5", "P6"],
                "average_treatment_minutes": 20
            }
        ]
    }


def estimate_load(doctor_id: str, waiting_patients: list, average_treatment_minutes: int) -> dict:
    """Estimate the waiting load for a doctor in minutes."""

    if not doctor_id or not isinstance(doctor_id, str):
        return {"status": "error", "error_type": "permanent", "message": "Invalid doctor ID"}

    if not isinstance(waiting_patients, list):
        return {"status": "error", "error_type": "permanent", "message": "Waiting patients must be a list"}

    if not isinstance(average_treatment_minutes, int) or average_treatment_minutes <= 0:
        return {"status": "error", "error_type": "permanent", "message": "Invalid treatment duration"}

    load = len(waiting_patients) * average_treatment_minutes

    return {
        "status": "success",
        "doctor_id": doctor_id,
        "estimated_load_minutes": load
    }
def check_eligibility(patient_id: str, target_doctor_id: str, visit_type: str) -> dict:
    """Check whether a patient can be transferred to a doctor."""

    if not patient_id or not target_doctor_id or not visit_type:
        return {
            "status": "error",
            "error_type": "permanent",
            "message": "Missing required information"
        }

    # Synthetic eligibility rules
    visit_specialties = {
        "general": "Family Medicine",
        "children": "Pediatrics"
    }

    required_specialty = visit_specialties.get(visit_type)

    if required_specialty is None:
        return {
            "status": "error",
            "error_type": "permanent",
            "message": "Unknown visit type"
        }

    doctors = {
        "D1": "Family Medicine",
        "D2": "Family Medicine",
        "D3": "Pediatrics"
    }

    if target_doctor_id not in doctors:
        return {
            "status": "error",
            "error_type": "permanent",
            "message": "Unknown doctor"
        }

    eligible = doctors[target_doctor_id] == required_specialty

    return {
        "status": "success",
        "patient_id": patient_id,
        "target_doctor_id": target_doctor_id,
        "eligible": eligible,
        "reason": "Specialty matches" if eligible else "Specialty does not match"
    }


def reassign_patient(patient_id: str, target_doctor_id: str, human_approval: bool) -> dict:
    """Reassign a patient only after human approval."""

    if not patient_id or not target_doctor_id:
        return {
            "status": "error",
            "error_type": "permanent",
            "message": "Missing patient or doctor ID"
        }

    if human_approval is not True:
        return {
            "status": "error",
            "error_type": "permanent",
            "message": "Human approval is required"
        }

    return {
        "status": "success",
        "patient_id": patient_id,
        "new_doctor_id": target_doctor_id,
        "message": "Patient reassigned successfully"
    }


def notify_patient(patient_id: str, message: str) -> dict:
    """Simulate sending a notification to a patient."""

    if not patient_id or not message:
        return {
            "status": "error",
            "error_type": "permanent",
            "message": "Patient ID and message are required"
        }

    # Mock notification: no real message is sent
    return {
        "status": "success",
        "patient_id": patient_id,
        "notification_status": "sent",
        "message": "Simulated notification sent"
    }

class TemporaryToolError(Exception):
    """Represents a temporary tool failure."""


def simulate_temporary_failure(should_fail=True):
    """
    Simulate a temporary failure for testing.
    This does not call any external service.
    """
    if should_fail:
        raise TemporaryToolError("Temporary service unavailable")
