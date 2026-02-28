from mcp.server.fastmcp import FastMCP
import requests

# 1. Initialize the MCP Server
# FastMCP is the high-level "Brain" of our bridge.
mcp = FastMCP("VolumeManager")

# The URL of our FastAPI worker
BASE_URL = "http://localhost:8000"

# 2. Define the "Get Volume" Tool
@mcp.tool()
def get_current_volume() -> str:
    """
    Retrieves the current system volume level (0-100) from the Mac.
    """
    # [DECODE]: requests.get() is like Axios.get().
    # It sends a message to our main.py worker.
    response = requests.get(f"{BASE_URL}/volume")

    if response.status_code == 200:
        # .json() translates the response body into a Python dictionary
        data = response.json()
        return f"The current volume is {data['volume']}%"
    return "Error: Could not retrieve volume."

# 3. Define the "Set Volume" Tool
@mcp.tool()
def set_system_volume(level: int) -> str:
    """
    Sets the Mac system volume to a specific level.
    Args:
        level: An integer between 0 and 100.
    """
    # [DECODE]: f"{...}" is a 'Formatted String'.
    # It injects the 'level' variable directly into the URL.
    url = f"{BASE_URL}/volume/{level}"

    # We send a POST request to trigger the 'set' action in main.py
    response = requests.post(url)

    if response.status_code == 200:
        return f"✅ Success: Volume has been set to {level}%"
    else:
        # response.text contains the error message from FastAPI
        return f"❌ Failed: {response.text}"

if __name__ == "__main__":
    # 4. Start the connection
    # .run() plugs the server into Claude's communication pipe (stdio)
    mcp.run()
