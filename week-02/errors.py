"""Provider error classification and recommended handling."""
def classify_provider_error(status_code: int) -> dict:
    if status_code == 401:
        return {"category": "authentication", "action": "Correct API key/configuration; do not retry automatically."}
    if status_code == 429:
        return {"category": "rate_limit", "action": "Wait, respect retry guidance, then retry with backoff."}
    if status_code == 503:
        return {"category": "temporary_unavailable", "action": "Show temporary failure; retry later with backoff."}
    return {"category": "unknown", "action": "Show a safe error message and inspect provider documentation."}
