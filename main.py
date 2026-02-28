from fastapi import FastAPI, HTTPException
import subprocess

# Initialize the FastAPI app
app = FastAPI()

def run_osascript(script: str) -> str:
    """
    Helper function to run AppleScript commands.
    AppleScript is the language macOS uses to control system settings.
    """
    try:
        # subprocess.check_output runs a terminal command and returns the result
        # decode("utf-8") converts computer bytes into a human-readable string
        result = subprocess.check_output(["osascript", "-e", script])
        return result.decode("utf-8").strip()
    except Exception as e:
        # If the command fails, we raise an error
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/volume")
async def get_volume():
    """
    Route to get the current system volume (0-100).
    """
    # This AppleScript asks the system for the current output volume
    volume = run_osascript("output volume of (get volume settings)")
    return {"volume": int(volume)}

@app.post("/volume/{level}")
async def set_volume(level: int):
    """
    Route to set the system volume.
    Args:
        level: An integer between 0 and 100
    """
    if not (0 <= level <= 100):
        raise HTTPException(status_code=400, detail="Volume must be between 0 and 100")

    # 1. Set the volume
    run_osascript(f"set volume output volume {level}")

    # 2. Make the Mac speak the change out loud
    # The 'say' command is built into macOS
    subprocess.run(["say", f"Volume set to {level} percent"])

    return {"message": f"Volume set to {level}"}

if __name__ == "__main__":
    import uvicorn
    # Start the server on port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
