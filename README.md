# CI/CD lab

This project contains an Express API, Jest tests and a small calculator exercise.

## Run locally

Use Node.js 22 and run:

```sh
npm ci
npm test
npm run test:coverage
node scripts/junit-report.js
npm start
```

The API serves `GET /` and `GET /health` on port 3000 by default.
Coverage is written to `coverage/` and Jest results to `reports/results.json`.
The report conversion also writes `reports/junit.xml`.

## Continuous integration

The GitHub Actions workflow runs on pushes to main and on pull requests.
The build job installs dependencies and checks the app syntax. The test job
then runs Jest with coverage and uploads the generated reports.

## Container

Build and run with Docker Compose:

```sh
docker compose up --build
```

Visit http://localhost:3000 or http://localhost:3000/health.
Stop the container with `docker compose down`.
The Dockerfile installs production dependencies in a separate build stage.

## Local Kubernetes

The manifests use the locally built image. With a Minikube profile named
`ci-cd-lab` running, load the image and apply the manifests.

```sh
docker compose build
minikube -p ci-cd-lab image load ci-cd-lab-web:latest
kubectl --context ci-cd-lab apply -f k8s/namespace.yaml
kubectl --context ci-cd-lab apply -f k8s/deployment.yaml -f k8s/service.yaml
kubectl --context ci-cd-lab -n ci-cd-lab rollout status deployment/ci-cd-lab
kubectl --context ci-cd-lab -n ci-cd-lab port-forward service/ci-cd-lab 8080:80
```

Visit http://localhost:8080/health while port forwarding is active.
Remove the lab namespace with `kubectl --context ci-cd-lab delete namespace ci-cd-lab`.

## Verification

The Docker image built successfully. Compose returned `OK` from
`/health` and the expected JSON from `/`. The temporary Compose container
and network were then removed.

In the local `ci-cd-lab` Minikube profile, the deployment reached two
available replicas. A request through the Kubernetes Service returned `OK`.
Scaling down and back up and a rolling restart completed successfully.
The profile remains available for further local exercises.

These examples use the existing Node.js application. The separate
`spring-labs/` directory contains the Spring Boot container and
microservices exercises, including Compose and Kubernetes manifests.
See its README for commands and verification results.

The ConfigMap exercise is in `labs-18/` and the local persistent-volume
exercise is in `labs-19/`. The CI workflow also builds the application
image after tests pass. It does not publish images to a registry.

Database persistence, registry publishing and security-focused exercises
remain incomplete.
