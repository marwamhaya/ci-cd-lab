"""Run the packaged Spring services locally and verify their HTTP interaction."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent
SERVICES = (("user", 8081), ("product", 8082), ("order", 8083))


def request(url, body=None):
    data = None if body is None else json.dumps(body).encode()
    headers = {} if data is None else {"Content-Type": "application/json"}
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=5) as response:
        raw = response.read().decode()
        return json.loads(raw) if "application/json" in response.headers.get("Content-Type", "") else raw


def main():
    processes = []
    with tempfile.TemporaryDirectory() as directory:
        try:
            for service, port in SERVICES:
                jar = ROOT / f"{service}-service/target/{service}-service-1.0.0.jar"
                log = open(Path(directory) / f"{service}.log", "w")
                process = subprocess.Popen(["java", "-jar", str(jar)], stdout=log, stderr=subprocess.STDOUT)
                log.close()
                processes.append(process)
            for (service, port), process in zip(SERVICES, processes):
                deadline = time.monotonic() + 90
                while True:
                    if process.poll() is not None or time.monotonic() > deadline:
                        raise RuntimeError(f"{service} failed to start: {(Path(directory) / (service + '.log')).read_text()}")
                    try:
                        request(f"http://localhost:{port}/api/{service}s")
                        break
                    except (OSError, urllib.error.URLError):
                        time.sleep(1)
            user = request("http://localhost:8081/api/users", {"name": "Jean", "email": "jean@example.com"})
            product = request("http://localhost:8082/api/products", {"name": "Notebook", "price": 12.5})
            order = request("http://localhost:8083/api/orders", {"userId": user["id"], "productId": product["id"]})
            assert order["userId"] == user["id"] and order["productId"] == product["id"]
            print("Spring services: user, product and order requests passed.")
        finally:
            for process in processes:
                process.terminate()
            for process in processes:
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


if __name__ == "__main__":
    main()
