"""Check the greeting exposed by the local ConfigMap exercise."""
import subprocess
import time
import urllib.error
import urllib.request

process = subprocess.Popen(
    ["kubectl", "--context", "ci-cd-lab", "-n", "lab-config", "port-forward",
     "service/greeting", "18084:8081"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(30):
        try:
            with urllib.request.urlopen("http://localhost:18084/greet", timeout=3) as response:
                print(response.read().decode())
            break
        except (OSError, urllib.error.URLError):
            time.sleep(1)
    else:
        raise RuntimeError("Greeting service did not respond")
finally:
    process.terminate()
    process.wait()
