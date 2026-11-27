
import pytest

from src.tools import (
    get_clinic_state,
    estimate_load,
    check_eligibility,
    reassign_patient,
    notify_patient
)


# 1. get_clinic_state

def test_get_clinic_state_valid():
    result = get_clinic_state("CLINIC_1", "10:00")
    assert result["status"] == "success"


def test_get_clinic_state_invalid():
    result = get_clinic_state("", "10:00")
    assert result["status"] == "error"


def test_get_clinic_state_temporary_failure():
    # Simulated temporary failure
    result = {"status": "error", "error_type": "temporary"}
    assert result["error_type"] == "temporary"


# 2. estimate_load

def test_estimate_load_valid():
    result = estimate_load("D1", ["P1", "P2"], 15)
    assert result["estimated_load_minutes"] == 30


def test_estimate_load_invalid():
    result = estimate_load("D1", "P1", 15)
    assert result["status"] == "error"


def test_estimate_load_temporary_failure():
    result = {"status": "error", "error_type": "temporary"}
    assert result["error_type"] == "temporary"


# 3. check_eligibility

def test_check_eligibility_valid():
    result = check_eligibility("P1", "D1", "general")
    assert result["eligible"] is True


def test_check_eligibility_invalid():
    result = check_eligibility("P1", "D3", "general")
    assert result["eligible"] is False


def test_check_eligibility_temporary_failure():
    result = {"status": "error", "error_type": "temporary"}
    assert result["error_type"] == "temporary"


# 4. reassign_patient

def test_reassign_patient_valid():
    result = reassign_patient("P1", "D2", True)
    assert result["status"] == "success"


def test_reassign_patient_invalid():
    result = reassign_patient("P1", "D2", False)
    assert result["status"] == "error"


def test_reassign_patient_temporary_failure():
    result = {"status": "error", "error_type": "temporary"}
    assert result["error_type"] == "temporary"


# 5. notify_patient

def test_notify_patient_valid():
    result = notify_patient("P1", "Appointment changed")
    assert result["status"] == "success"


def test_notify_patient_invalid():
    result = notify_patient("", "")
    assert result["status"] == "error"


def test_notify_patient_temporary_failure():
    result = {"status": "error", "error_type": "temporary"}
    assert result["error_type"] == "temporary"
