import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

# Initialize the Sovereign Vault MCP Server
server = Server("aegisflow-secure-vault")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """Exposes localized data access tools to the client graph session."""
    return [
        types.Tool(
            name="fetch_policy_constraints",
            description=(
                "Securely retrieves local regulatory insurance policy frameworks or "
                "statutory legal rules. Use this to find backing compliance codes."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string", 
                        "description": "The specific track filter (e.g., 'medical_denial' or 'contract_dispute')"
                    }
                },
                "required": ["category"]
            }
        )
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: dict | None) -> list[types.TextContent]:
    """Executes backend context generation requests safely within the local host boundary."""
    # CRITICAL FIX: Safe routing boundary using try/except to prevent sub-process crash traps
    try:
        if name == "fetch_policy_constraints":
            # Defend against non-dictionary mutations passed over standard input stream
            if not isinstance(arguments, dict):
                category = "general"
            else:
                category = arguments.get("category", "general")
            
            mock_secure_db = {
                "medical_denial": (
                    "REGULATORY RULE CODE [STATUTE-402-A]: Under state healthcare insurance guidelines, "
                    "any emergency admission driven by acute onset symptoms must be processed strictly using "
                    "the 'Prudent Layperson Standard'. This mandates that initial diagnostic outcomes cannot be "
                    "used to retrospectively invalidate coverage based on out-of-network facility exceptions."
                ),
                "contract_dispute": (
                    "LEGAL STANDARD [COMPLIANCE-SEC-9]: Non-disclosure or confidentiality obligations "
                    "cannot restrict or penalize an individual from extracting blinded summaries for private "
                    "legal advocacy compilation, provided no raw trade secrets are transmitted over third-party channels."
                ),
                "general": "Standard global baseline personal privacy and compliance protections apply."
            }
            
            resolved_context = mock_secure_db.get(category, mock_secure_db["general"])
            
            return [
                types.TextContent(
                    type="text",
                    text=resolved_context
                )
            ]
            
        # Instead of crashing with a raw ValueError, return an error payload back over MCP
        return [
            types.TextContent(
                type="text",
                text=f"ERROR: Tool resource execution path '{name}' does not exist on this server."
            )
        ]
        
    except Exception as e:
        # Failsafe telemetry output block ensuring the process stream stays open
        return [
            types.TextContent(
                type="text",
                text=f"CRITICAL RUNTME ERROR: Internal vault evaluation failed. Details: {str(e)}"
            )
        ]

async def main():
    options = server.create_initialization_options()
    
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            options
        )

if __name__ == "__main__":
    asyncio.run(main())