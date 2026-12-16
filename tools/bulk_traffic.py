from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import VaneformAPIError, parse_domains, run_json_tool


class BulkTrafficTool(Tool):
    """Batch look up monthly website traffic estimates for up to 100 domains."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            domains = parse_domains(tool_parameters.get("domains"))
        except VaneformAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        idem = str(tool_parameters.get("idempotency_key") or "").strip() or None
        yield from run_json_tool(
            self,
            "POST",
            "/traffic/bulk",
            json_body={"domains": domains},
            idempotency_key=idem,
        )
