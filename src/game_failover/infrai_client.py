import os
import time
from typing import Any

import requests
from openai import OpenAI


BASE_URL = "https://api.infrai.cc/v1"


class InfraiError(RuntimeError):
    def __init__(self, code: str, detail: Any, status: int):
        super().__init__(f"Infrai request rejected: {code}")
        self.code = code
        self.detail = detail
        self.status = status


class InfraiAccount:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def set_chat_routing(self, exclude: list[str] | None = None) -> dict[str, Any]:
        payload: dict[str, Any] = {"capability": "chat.completions"}
        if exclude:
            payload["exclude"] = exclude
        return self._request("PUT", "/v1/account/routing/set", payload)

    def _request(self, method: str, path: str, body: dict[str, Any]) -> dict[str, Any]:
        headers = {"Authorization": f"Bearer {self.api_key}"}
        for attempt in range(4):
            response = requests.request(method, f"https://api.infrai.cc{path}", json=body, headers=headers, timeout=20)
            envelope = response.json()
            if response.status_code == 429:
                delay = float(response.headers.get("Retry-After", 2**attempt))
                time.sleep(delay)
                continue
            if not envelope.get("ok"):
                error = envelope.get("error", {})
                raise InfraiError(error.get("code", "rejected"), error, response.status_code)
            return envelope["data"]
        raise RuntimeError("request retry budget exhausted")


def chat_client() -> OpenAI:
    return OpenAI(base_url="https://api.infrai.cc/v1", api_key=os.environ["INFRAI_API_KEY"])
