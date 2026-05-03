# Jenkins Pipeline for CineVerse

This project now includes a root `Jenkinsfile` that builds and runs the Docker Compose stack for:

- `backend` on port `5000`
- `frontend` on port `5173`
- `admin` on port `5174`

## What the pipeline does

1. Checks out the repository.
2. Verifies `docker` and `docker compose` are available on the Jenkins agent.
3. Prepares `backend/.env`.
4. Builds all Docker images from `docker-compose.yml`.
5. Brings the stack up with `docker compose up -d`.
6. Verifies the three exposed HTTP endpoints respond.
7. Prints Compose status on every run and logs on failure.

## Jenkins Agent Requirements

Use a Jenkins agent that has:

- Docker Desktop or Docker Engine installed
- Docker Compose v2 available as `docker compose`
- Access to ports `5000`, `5173`, and `5174`
- Permission to run Docker commands

This `Jenkinsfile` uses `powershell` steps, so it is best suited to a Windows Jenkins agent.

## Recommended Jenkins Job Setup

Create a Pipeline job and point it at this repository. Jenkins will automatically load the root `Jenkinsfile`.

### Parameters

- `DEPLOY_CONTAINERS`: builds and starts the stack when `true`
- `FORCE_RECREATE`: forces container recreation during deployment
- `COMPOSE_PROJECT_NAME`: Compose project name, default `cineverse`
- `BACKEND_ENV_CREDENTIALS_ID`: optional Jenkins Secret File credential id for `backend/.env`

## Backend Environment File

The Compose stack expects `backend/.env` at runtime.

You have two ways to provide it:

1. Recommended: create a Jenkins `Secret file` credential that contains the backend `.env` file and set its id in `BACKEND_ENV_CREDENTIALS_ID`.
2. Fallback: keep `backend/.env` available in the checked-out workspace.

Example backend env keys:

```env
MONGODB_URL=your_mongodb_connection_string
JWT_SECRET=your_jwt_secret
CLIENT_URL=http://localhost:5173
STRIPE_SECRET_KEY=your_stripe_secret
```

You can use the ready-made template at `backend/.env.jenkins.example` as the file you upload to Jenkins after replacing the placeholder values.

## How to run

Trigger the Jenkins job. A successful run should leave these containers available on the Jenkins host:

- `http://localhost:5000/`
- `http://localhost:5173/`
- `http://localhost:5174/`

## Notes

- The pipeline runs `docker compose down --remove-orphans` before deployment to avoid stale containers.
- If you want image publishing to Docker Hub or another registry next, that can be added as a separate stage.
