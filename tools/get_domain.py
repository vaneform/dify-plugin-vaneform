from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import VaneformAPIError, domain_path, run_json_tool


class GetDomainTool(Tool):
    """Read a domain snapshot. Free and Pro check cached data first. When requested, missing monthly visits and missing or expired registration records are checked independently."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            path = domain_path(str(tool_parameters.get("domain") or ""))
        except VaneformAPIError as exc:
            yield self.create_text_message(str(exc))
            return
        include = str(tool_parameters.get("include") or "").strip()
        params = {"include": include} if include else None
        yield from run_json_tool(self, "GET", path, params=params)
