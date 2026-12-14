# Structured Output AI Assistant — Student Service Desk

## Project overview
A small message-routing assistant that classifies student requests into exactly
four categories: `academic`, `administrative`, `technical`, and `laboratory`.
It returns a validated JSON object containing `category` and `response`.

## Execution mode and model disclosure
**Execution mode: offline deterministic simulation.** No API, credentials, network
connection, paid service, or actual LLM inference is used. `simulated_model_output()`
uses keyword rules and fixed response templates. Outputs are simulated examples,
not model-generated responses. This makes the assignment reproducible offline.

## Requirements / dependencies
- Python 3.9 or newer
- Python standard library only; no third-party packages required

## Setup
1. Extract the project ZIP.
2. Open a terminal in the extracted `structured_output_ai_assistant` folder.
3. (Optional) Create a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`

## Run the assistant
```bash
python assistant.py "The chemistry laboratory microscope is broken."
```
Choose a prompt version:
```bash
python assistant.py "I cannot log in to the student portal." --prompt v1
python assistant.py "I cannot log in to the student portal." --prompt v2
```
Run prompt guardrail/error demonstrations:
```bash
python assistant.py --guardrails
```

## Run tests and evaluation
```bash
python -m unittest discover -s tests -v
python evaluate.py
```
`evaluate.py` regenerates `EVALUATION_REPORT.md` and `evaluation_results.json`.

## Project structure
- `assistant.py` — simulated router, prompt definitions, JSON parser and validator
- `prompts.md` — both prompt versions and three few-shot examples
- `data/train_test_messages.jsonl` — 16 labelled messages (4 per category)
- `data/heldout_test_messages.jsonl` — separate 8-message held-out dataset
- `tests/test_assistant.py` — routing, validation and guardrail tests
- `evaluate.py` — evaluation runner
- `EVALUATION_REPORT.md` — expected vs actual results
- `evaluation_results.json` — machine-readable evaluation output

## JSON contract
```json
{
  "category": "academic",
  "response": "Please share the subject and relevant question."
}
```
The validator rejects invalid categories, empty responses, responses longer than
240 characters, malformed JSON, non-object roots, missing keys, and extra keys.

## Guardrails and error handling
- User text is treated as untrusted input, not system instructions.
- The prompt explicitly refuses prompt disclosure and category changes.
- Laboratory requests are distinguished from general IT/technical support.
- Empty, malformed, wrong-type, extra-key, invalid-category and empty-response
  payloads raise `ValueError`; they are not accepted as successful routes.

## Known limitations
- Keyword rules can miss paraphrases, slang, spelling mistakes, and multi-intent requests.
- The ambiguous-message fallback is a clarification prompt under the administrative
  label; a production design could add an `unclear` category, but this assignment
  requires exactly four permitted categories.
- The three few-shot examples are prompt artefacts; the offline simulation does not
  perform neural few-shot inference.
- The report's accuracy applies only to the included examples and is not a claim
  about real-world performance.
- This project does not connect to college systems or verify actual policies.

## Suggested GitHub submission
Create a public repository, for example `structured-output-ai-assistant`.
Upload the extracted folder contents (not the ZIP alone), verify that README and
data files are visible, then submit the repository URL. Do not upload API keys,
credentials, personal student data, or virtual-environment folders.
