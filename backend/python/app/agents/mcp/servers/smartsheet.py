"""Smartsheet's regional MCP servers (Streamable HTTP), OAuth or API token.

Each region's /.well-known/oauth-authorization-server advertises its own
authorize and token endpoints and no registration endpoint. For OAuth, create
an app in Smartsheet Developer Tools with the redirect URI PipesHub shows.
Smartsheet's manual MCP setup documents Authorization: Bearer for API tokens.
"""

from app.agents.mcp.mcp_server_decorator import mcp_server
from app.agents.mcp.models import (
    AuthHint,
    MCPAuthMode,
    MCPCategory,
    MCPServerTemplate,
    MCPTransport,
)


@mcp_server(
    MCPServerTemplate(
        type_id="smartsheet",
        display_name="Smartsheet",
        description="Search sheets and workspaces and manage project rows in Smartsheet.",
        icon="/icons/connectors/smartsheet.svg",
        transport=MCPTransport.STREAMABLE_HTTP,
        default_auth_mode=MCPAuthMode.OAUTH,
        supported_auth_modes=[MCPAuthMode.OAUTH, MCPAuthMode.API_TOKEN],
        url_editable=True,
        supports_dcr=False,
        require_oauth_client=True,
        default_scopes=[],
        documentation_url="https://developers.smartsheet.com/ai-mcp/smartsheet/install-the-smartsheet-mcp-server",
        auth_hint=AuthHint(
            label="Smartsheet API access token",
            placeholder="https://mcp.smartsheet.com",
            help_text=(
                "Enter your region's URL: https://mcp.smartsheet.com (US), "
                "https://mcp.smartsheet.eu (EU), or https://mcp.smartsheet.au (AU). "
                "For OAuth, create an app in Smartsheet Developer Tools with the redirect URI "
                "shown here and enter its client ID and secret. Or use a personal API access token."
            ),
        ),
        tags=["sheets", "spreadsheets", "project-management"],
        category=MCPCategory.PROJECTS,
        capabilities=[
            "Search sheets and workspaces",
            "Read sheet summaries",
            "Add and update rows",
        ],
    )
)
class SmartsheetMCPServer:
    """Marker class — see `mcp_template` for the registered catalog entry."""
