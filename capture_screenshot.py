import subprocess
import time
import os
import signal

dist_dir = r"c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\frontend\dist"
backend_dir = r"c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin\backend"
out_img = r"c:\Users\velku\OneDrive\Desktop\Caps\extracted_images\web_screenshot_main.png"
edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# Start backend
backend_proc = subprocess.Popen(
    ["python", "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"],
    cwd=backend_dir
)

# Start frontend static server
frontend_proc = subprocess.Popen(
    ["python", "-m", "http.server", "3000", "-d", dist_dir]
)

print("Started servers. Waiting 3 seconds...")
time.sleep(3)

# Run Edge headless screenshot
cmd = [
    edge_exe,
    "--headless",
    "--disable-gpu",
    "--hide-scrollbars",
    "--window-size=1680,1050",
    f"--screenshot={out_img}",
    "http://127.0.0.1:3000"
]
print("Running Edge screenshot...")
res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
print("Edge return code:", res.returncode)

time.sleep(1)

# Clean up
frontend_proc.terminate()
backend_proc.terminate()

if os.path.exists(out_img):
    print(f"Screenshot successfully captured: {out_img}, size: {os.path.getsize(out_img)} bytes")
else:
    print("Screenshot failed to capture.")
