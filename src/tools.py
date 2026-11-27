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
