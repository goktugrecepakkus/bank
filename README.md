# Rykard Banking System

Rykard is a core banking simulation built to explore how financial transactions, account balances and audit records can be managed in a database-backed application.

The project combines basic banking and accounting principles with a Python API and a web interface. It is a learning project, not a system intended to handle real funds.

## Features

- Customer registration, authentication and account management
- Transfers based on double-entry accounting
- Transaction rollback and balance calculation from ledger entries
- Customer and administrator interfaces
- Audit records and API documentation

## Technology

Python, FastAPI, SQLAlchemy, PostgreSQL, HTML, JavaScript, Tailwind CSS and Docker.

## Repository layout

The main application is in [modern-banking-system/](modern-banking-system/). It contains the API, frontend, infrastructure, documentation and test scripts.

See the [application README](modern-banking-system/README.md) for architecture and local setup instructions.

## Demo

[Hosted frontend](https://bank-one-dusky.vercel.app)

The hosted frontend may require a running backend. Deployment availability is not guaranteed.

## Status

This is an experimental banking system. Its authentication, accounting logic and audit features have not been independently audited for production use. Use only synthetic data and local development credentials.
