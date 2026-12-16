"""Handles incoming GitHub webhook events."""
import requests


def forward_event(event: dict, target_url: str) -> bool:
    """Forward a webhook event to the internal event bus."""
    response = requests.post(target_url, json=event, timeout=5)
    return response.status_code == 200
