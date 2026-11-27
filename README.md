
# AI Hospital Flow Agent

## Project Description
AI Hospital Flow Agent is a simulated clinic assistant
that helps a clinic manager manage patient flow.

The agent analyzes the clinic state, estimates doctor
workloads, checks patient eligibility, and recommends
patient reassignment.

A patient is reassigned only after explicit human approval.

## Project Scope
- Simulated clinic with three doctors.
- Patient transfers between doctors of the same specialty.
- Simulated patient notifications.
- Synthetic data only.
- No real medical data or real patient notifications.

## Tools
1. get_clinic_state
2. estimate_load
3. check_eligibility
4. reassign_patient
5. notify_patient

## Repository Structure

- src/tools.py: Tool implementations.
- src/state.py: Conversation state management.
- src/agent.py: Agent execution flow.
- tests/test_tools.py: Tool tests.
- tests/test_state.py: State isolation tests.
- requirements.txt: Project dependencies.
- pytest.ini: Pytest configuration.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

Run all tests with:

```bash
pytest
```

## Run the Agent

The project is currently under development.
A complete Google Colab notebook will be added.

## Data and Privacy

The project uses synthetic patient IDs and simulated
clinic data only. No real patient information is stored.
