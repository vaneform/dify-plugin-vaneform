from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.utils import VaneformAPIError, validate_api_key


class VaneformProvider(ToolProvider):
    """Credential validator for the Vaneform Dify tool plugin."""

    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("vaneform_api_key") or "").strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("Vaneform API key is required.")
        try:
            validate_api_key(api_key)
        except VaneformAPIError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from exc
