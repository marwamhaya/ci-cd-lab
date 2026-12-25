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
