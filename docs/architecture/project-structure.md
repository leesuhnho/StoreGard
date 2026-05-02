# Project Structure Decision

## Decision

StoreGard uses a monorepo-style structure. Frontend and backend application code must be created under `apps/web` and `apps/api`.

## Standard Paths

| Path | Purpose |
| --- | --- |
| `apps/web` | Next.js frontend application |
| `apps/api` | FastAPI backend application, API routes, DB access, business logic, and worker integration |
| `packages` | Shared contracts, domain constants, generated types, and design system assets |
| `infra` | Docker, Docker Compose, CI/CD, deployment, servers, and monitoring |
| `scripts` | Local development, database, testing, deployment, and maintenance scripts |
| `docs` | Product, architecture, API, security, QA, and operations documentation |
| `data` | Sample files, fixtures, test data, and public data snapshots |
| `storage` | Local uploaded files, generated reports, temporary files, and cached public data |
| `tools` | Development helper tools such as code generation, data normalization, and migration helpers |

## Non-Standard Paths

Do not create root-level `frontend` or `backend` application folders for this project.

`docs/frontend` and `docs/backend` are documentation folders, not application source folders.

## Rationale

The reference project documents define `apps/web` as the frontend and `apps/api` as the backend. Keeping this convention avoids duplicate app roots and leaves room for shared packages, infrastructure configuration, sample data, and automation scripts to grow without crowding the root directory.
