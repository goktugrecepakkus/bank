# Rykard Banking System — Application

This directory contains the banking API, customer and administrator interfaces, infrastructure and supporting documentation.

The central idea is to represent a transfer as two corresponding ledger entries rather than simply changing account balances. Both entries should be recorded within the same database transaction so that a failed operation can be rolled back.

## Architecture

```mermaid
flowchart TD
    A[Customer / Admin web interface] --> B[FastAPI REST API]
    B --> C[Authentication and account services]
    B --> D[Transfer and ledger services]
    C --> E[SQLAlchemy]
    D --> E
    E --> F[(PostgreSQL)]
```

The backend uses JWT-based authentication, SQLAlchemy models and a relational database. The frontend is built with HTML, JavaScript and Tailwind CSS.

## Local development

Docker and Docker Compose are required. From the repository root:

```bash
cd modern-banking-system/infra
# Copy .env.example to .env and set the three required values first.
docker compose up -d --build
docker compose exec backend python seed.py
```

Use a random URL-safe PostgreSQL password, a random signing key of at least 32 characters, and a Fernet key. Generate keys locally, for example with `python -c "import secrets; print(secrets.token_urlsafe(48))"` and `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`. Do not commit the generated values. Existing deployments need their own rotated credentials and encrypted-data migration.

The seed script is intended for local development with synthetic data.

- API documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
- Web interface: `public/index.html` (check the frontend API configuration for your environment).

Use development-only credentials and configure your own secrets before exposing the application to a network.

## Directory structure

| Path | Purpose |
| --- | --- |
| `backend/` | API, database models, authentication and business logic |
| `public/` | Customer and administrator web pages |
| `infra/` | Docker Compose and database configuration |
| `docs/` | Architecture and security notes |
| `.github/` | Workflow configuration within this application directory |

## Testing and documentation

The repository includes test scripts for API behavior, registration and zero-balance scenarios. Additional backend tests cover selected payment and messaging components.

See [docs/](docs/) for supporting documentation. The tests and deployment should be verified in a clean environment before further development.

## Limitations

This is a banking simulation. Ledger consistency, authorization, concurrency handling and secret management require further review before the system could be considered suitable for real financial transactions.
