from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import VaneformAPIError, normalize_domain, run_json_tool


class LookupTrafficTool(Tool):
    """Look up live monthly website traffic estimates for a single domain."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            domain = normalize_domain(tool_parameters.get("domain"))
        except VaneformAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        yield from run_json_tool(self, "GET", "/traffic/lookup", params={"domain": domain})
