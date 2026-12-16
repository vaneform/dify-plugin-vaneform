from collections.abc import Generator
import re
from typing import Any
from urllib.parse import quote

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

API_BASE_URL = "https://vaneform.com/api/v1"
REQUEST_TIMEOUT = 30
DOMAIN_SPLIT_RE = re.compile(r"[\s,]+")


class VaneformAPIError(Exception):
    """Raised when the Vaneform API returns an error or cannot be reached."""


def _headers(api_key: str, idempotency_key: str | None = None) -> dict[str, str]:
    headers = {
        "Authorization": f"Bearer {api_key.strip()}",
        "Accept": "application/json",
        "User-Agent": "dify-plugin-vaneform/0.1.0",
    }
    if idempotency_key and idempotency_key.strip():
        headers["Idempotency-Key"] = idempotency_key.strip()
    return headers


def _request_json(
    method: str,
    api_key: str,
    path: str,
    *,
    params: dict[str, str] | None = None,
    json_body: dict[str, Any] | None = None,
    idempotency_key: str | None = None,
    timeout: int = REQUEST_TIMEOUT,
) -> dict[str, Any]:
    if not api_key or not api_key.strip():
        raise VaneformAPIError("Vaneform API key is missing.")
    url = f"{API_BASE_URL}{path}"
    try:
        response = requests.request(
            method,
            url,
            params=params,
            json=json_body,
            headers=_headers(api_key, idempotency_key=idempotency_key),
            timeout=timeout,
        )
    except requests.RequestException as exc:
        raise VaneformAPIError(f"Request to Vaneform failed: {exc}") from exc

    try:
        payload: Any = response.json()
    except ValueError:
        payload = {"message": response.text[:300]}

    if not isinstance(payload, dict):
        payload = {"data": payload}

    if response.status_code >= 400:
        err = payload.get("error") if isinstance(payload.get("error"), dict) else {}
        msg = err.get("message") or payload.get("message") or f"HTTP {response.status_code}"
        code = err.get("code")
        prefix = f"{code}: " if isinstance(code, str) and code else ""
        raise VaneformAPIError(f"Vaneform API error ({response.status_code}): {prefix}{msg}")

    return payload


def validate_api_key(api_key: str) -> dict[str, Any]:
    """Validate an API key against GET /api/v1/account (0 credits spent)."""
    return _request_json("GET", api_key, "/account", timeout=15)


def normalize_domain(raw: Any) -> str:
    """Extract a clean hostname from a bare domain or URL."""
    cleaned = str(raw or "").strip()
    cleaned = re.sub(r"^https?://", "", cleaned, flags=re.IGNORECASE)
    cleaned = cleaned.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]
    cleaned = cleaned.split(":", 1)[0].strip().lower()
    if cleaned.startswith("www.") and len(cleaned) > 4:
        cleaned = cleaned[4:]
    if not cleaned:
        raise VaneformAPIError("Domain must not be empty.")
    return cleaned


def parse_domains(raw: Any) -> list[str]:
    """Split comma- or whitespace-separated domain input into 1-100 normalized domains."""
    parts = [token for token in DOMAIN_SPLIT_RE.split(str(raw or "").strip()) if token]
    domains = [normalize_domain(token) for token in parts]
    if not domains:
        raise VaneformAPIError("Provide at least one domain.")
    if len(domains) > 100:
        raise VaneformAPIError("At most 100 domains are allowed per bulk_traffic call.")
    return domains


def run_json_tool(
    tool: Tool,
    method: str,
    path: str,
    *,
    params: dict[str, str] | None = None,
    json_body: dict[str, Any] | None = None,
    idempotency_key: str | None = None,
) -> Generator[ToolInvokeMessage, None, None]:
    api_key = str(tool.runtime.credentials.get("vaneform_api_key") or "")
    try:
        data = _request_json(
            method,
            api_key,
            path,
            params=params,
            json_body=json_body,
            idempotency_key=idempotency_key,
        )
        yield tool.create_json_message(data)
    except VaneformAPIError as exc:
        yield tool.create_text_message(str(exc))


def domain_path(domain: str) -> str:
    return f"/domains/{quote(normalize_domain(domain), safe='')}"
