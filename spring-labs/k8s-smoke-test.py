"""Verify the Spring services in the local ci-cd-lab Minikube context."""
import json
import subprocess
import time
import urllib.error
import urllib.request


def request(port, path, data=None):
    body = None if data is None else json.dumps(data).encode()
    headers = {} if body is None else {"Content-Type": "application/json"}
    req = urllib.request.Request(f"http://localhost:{port}/api/{path}", data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=5) as response:
        return json.load(response)


def main():
    forwards = []
    try:
        for service, local, remote in [("user", 18081, 8081), ("product", 18082, 8082), ("order", 18083, 8083)]:
            forwards.append(subprocess.Popen(
                ["kubectl", "--context", "ci-cd-lab", "-n", "spring-labs", "port-forward",
                 f"service/{service}-service", f"{local}:{remote}"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
        for port, path in [(18081, "users"), (18082, "products"), (18083, "orders")]:
            for _ in range(30):
                try:
                    request(port, path)
                    break
                except (OSError, urllib.error.URLError):
                    time.sleep(1)
            else:
                raise RuntimeError(f"Port forwarding failed for {path}")
        user = request(18081, "users", {"name": "Jean", "email": "jean@example.com"})
        product = request(18082, "products", {"name": "Notebook", "price": 12.5})
        order = request(18083, "orders", {"userId": user["id"], "productId": product["id"]})
        assert order["userId"] == user["id"] and order["productId"] == product["id"]
        print("Kubernetes Spring service integration passed.")
    finally:
        for process in forwards:
            process.terminate()
        for process in forwards:
            process.wait()


if __name__ == "__main__":
    main()
