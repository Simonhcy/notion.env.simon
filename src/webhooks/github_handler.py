"""Handles incoming GitHub webhook events."""
import time

import requests

MAX_RETRIES = 5


def forward_event(event: dict, target_url: str) -> bool:
    """Forward a webhook event, retrying with exponential backoff on 5xx errors."""
    for attempt in range(MAX_RETRIES):
        response = requests.post(target_url, json=event, timeout=5)
        if response.status_code < 500:
            return response.status_code == 200
        time.sleep(2 ** attempt)
    return False
