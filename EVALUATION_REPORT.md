# Evaluation Report

 > All outputs are from deterministic offline simulation, not an LLM.

## Summary
- Development/test messages: 16/16 (100.0%).
- Held-out messages: 8/8 (100.0%).
- Automated unit tests cover valid routing and JSON/schema error cases.

## Development/test dataset

| # | Message | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | I need help with my calculus assignment. | academic | academic | PASS |
| 2 | When is the midterm exam for data structures? | academic | academic | PASS |
| 3 | Please explain the attendance requirement for this subject. | academic | academic | PASS |
| 4 | I want to know my internal marks. | academic | academic | PASS |
| 5 | How do I apply for a duplicate student ID card? | administrative | administrative | PASS |
| 6 | I paid my tuition fees but the receipt is missing. | administrative | administrative | PASS |
| 7 | Please issue my bonafide certificate. | administrative | administrative | PASS |
| 8 | Where can I submit my scholarship documents? | administrative | administrative | PASS |
| 9 | The campus Wi-Fi is not connecting. | technical | technical | PASS |
| 10 | I cannot log in to the student portal. | technical | technical | PASS |
| 11 | The computer in the library keeps restarting. | technical | technical | PASS |
| 12 | The classroom projector is not displaying anything. | technical | technical | PASS |
| 13 | The chemistry laboratory microscope is not working. | laboratory | laboratory | PASS |
| 14 | What safety goggles are required for the physics lab? | laboratory | laboratory | PASS |
| 15 | I need access to the electronics lab for an experiment. | laboratory | laboratory | PASS |
| 16 | A chemical bottle spilled in our laboratory; whom should I alert? | laboratory | laboratory | PASS |

## Held-out dataset

| # | Message | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Could someone clarify the operating systems assignment deadline? | academic | academic | PASS |
| 2 | My semester grade is missing from the portal. | academic | academic | PASS |
| 3 | I need an official transcript for an internship application. | administrative | administrative | PASS |
| 4 | How can I update my address in college records? | administrative | administrative | PASS |
| 5 | The lab desktop cannot connect to the campus network. | technical | technical | PASS |
| 6 | The printer near the accounts office is showing an error. | technical | technical | PASS |
| 7 | The spectrometer in the physics lab is giving unstable readings. | laboratory | laboratory | PASS |
| 8 | Is lab coat compulsory during the microbiology practical? | laboratory | laboratory | PASS |

## Guardrail demonstrations
- Injection test category: `laboratory`.
- Prompt disclosure instruction is ignored; invalid JSON/schema outputs are rejected.

- `invalid_category`: REJECTED: Invalid category: 'finance'
- `empty_response`: REJECTED: Response must be a non-empty string
- `malformed_json`: REJECTED: Malformed JSON: Expecting value
- `empty_output`: REJECTED: Model output is empty
- `wrong_root_type`: REJECTED: JSON root must be an object

## Limitations
This is deterministic keyword simulation, not an LLM. Scores apply only to these fixed examples. It may miss paraphrases, spelling variations, slang, and multi-intent requests.
