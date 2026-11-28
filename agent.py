from src.tools import TemporaryToolError
from src.tools import (
    get_clinic_state,
    estimate_load,
    check_eligibility,
    reassign_patient,
    notify_patient
)

from src.state import StateManager


class HospitalFlowAgent:

    def __init__(self):
        self.state_manager = StateManager()
        self.traces = []
    def call_with_retry(self, tool_function, *args):
        max_retries = 1

        for attempt in range(max_retries + 1):
            try:
                result = tool_function(*args)
                return result

            except TemporaryToolError as error:
                self.traces.append({
                    "step": tool_function.__name__,
                    "attempt": attempt + 1,
                    "error": str(error)
                })

                if attempt == max_retries:
                    return {
                        "status": "error",
                        "error_type": "temporary",
                        "message": str(error)
                    }

    def run(self, conversation_id, patient_id, visit_type,
            target_doctor_id, human_approval=False):

        state = self.state_manager.get_state(conversation_id)

        self.traces = []

        # Step 1: Read clinic state
        clinic = get_clinic_state("CLINIC_1", "10:00")
        self.traces.append({
            "step": "get_clinic_state",
            "result": clinic
        })

        if clinic["status"] != "success":
            return clinic

        state.clinic_snapshot = clinic

        # Step 2: Estimate doctor loads
        loads = []

        for doctor in clinic["doctors"]:
            result = estimate_load(
                doctor["doctor_id"],
                doctor["waiting_patients"],
                doctor["average_treatment_minutes"]
            )

            loads.append(result)

        self.traces.append({
            "step": "estimate_load",
            "result": loads
        })

        # Step 3: Check patient eligibility
        eligibility = check_eligibility(
            patient_id,
            target_doctor_id,
            visit_type
        )

        self.traces.append({
            "step": "check_eligibility",
            "result": eligibility
        })

        if eligibility["status"] != "success":
            return eligibility

        if not eligibility["eligible"]:
            return {
                "status": "rejected",
                "reason": eligibility["reason"]
            }

        # Step 4: Prepare recommendation
        state.decision = {
            "patient_id": patient_id,
            "target_doctor_id": target_doctor_id,
            "recommendation": "Transfer patient after manager approval"
        }

        if not human_approval:
            return {
                "status": "waiting_for_approval",
                "decision": state.decision,
                "doctor_loads": loads
            }

        # Step 5: Execute approved transfer
        state.human_approval = True

        transfer = reassign_patient(
            patient_id,
            target_doctor_id,
            human_approval
        )

        self.traces.append({
            "step": "reassign_patient",
            "result": transfer
        })

        if transfer["status"] != "success":
            return transfer

        # Step 6: Notify patient
        notification = notify_patient(
            patient_id,
            "Your appointment doctor has been changed."
        )

        self.traces.append({
            "step": "notify_patient",
            "result": notification
        })

        state.execution_result = {
            "transfer": transfer,
            "notification": notification
        }

        return state.execution_result
