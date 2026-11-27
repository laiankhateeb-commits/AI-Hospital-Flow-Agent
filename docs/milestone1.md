
# Milestone 1 – AI Hospital Flow Agent

## 1. Project Overview

The project implements an AI agent that helps a clinic
manager respond to changes in patient flow.

The agent reads clinic information, estimates doctor
workloads, checks patient eligibility, and prepares
reassignment recommendations.

## 2. Execution Decisions

The agent uses tools to collect and validate information.

- get_clinic_state retrieves the clinic snapshot.
- estimate_load calculates the estimated waiting load.
- check_eligibility checks specialty compatibility.
- reassign_patient executes an approved transfer.
- notify_patient simulates a notification.

The agent must never transfer a patient without human
approval or without passing the eligibility check.

## 3. State Management

Each conversation has a separate state containing:

- Clinic snapshot
- Alternatives
- Decision
- Human approval
- Execution result

The state is temporary and isolated between conversations.

## 4. Context and Memory

The project distinguishes between:

- Full conversation history: all messages exchanged.
- Compact context: only the information needed for the
  current decision.

A comparison between these approaches will be documented
after implementation and testing.

## 5. Error Handling

The system should distinguish between:

- Permanent errors: invalid input or ineligible transfer.
- Temporary errors: simulated temporary tool failures.

Temporary failures should be handled with limited retries.

## 6. Limitations

- The clinic is simulated.
- Only three doctors are included.
- Patient notifications are simulated.
- No real medical data is used.
- No real clinic system is connected.

## 7. Contributions

| Student | Contribution |
|---|---|
| Lian Khateeb | To be completed |
| Raounak Magamsa | To be completed |
