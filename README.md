# Volume Manager MCP Server (Python)

A tool that allows Claude to control your Mac's system volume using FastAPI and the Python MCP SDK.

## Setup
1. Ensure the virtual environment is active:
   ```bash
   source venv/bin/activate
   ```
2. Start the FastAPI worker:
   ```bash
   python main.py
   ```

## Claude Desktop Configuration
Add this to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "volume-manager": {
      "command": "/path/to/your/venv/bin/python3",
      "args": ["/path/to/your/project/mcp_connector.py"]
    }
  }
}
```
