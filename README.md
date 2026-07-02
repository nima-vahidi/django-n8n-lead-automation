# Decoupled Event-Driven Lead Automation Engine

A fully containerized, asynchronous backend pipeline that ingests inbound web leads via a REST API, writes transactions securely to PostgreSQL, and uses Django database lifecycle signals to instantly fire event-driven webhooks to an isolated n8n automation cluster.

## Architecture & System Design
- **API Engine:** Django REST Framework (DRF) running headless.
- **Relational Storage:** PostgreSQL 15 (isolated microservice container).
- **Automation Layer:** n8n Workflow Engine running via Node.js backend internals.
- **Infrastructure:** Docker Compose multi-service virtual networking.

## Core Architectural Features
- **Zero-Polling Lifecycles:** Uses Django `post_save` model signals to broadcast webhook payloads to n8n instantly upon data creation.
- **Token-Authenticated Middleware:** Hardened DRF endpoints using custom HTTP header token tokens.
- **Asynchronous Conditional Flows:** Workflow evaluates data via deep node JSON paths, delays execution, fetches status validation queries dynamically from the backend API, and issues `PATCH` state alterations automatically.

## How to Deploy Locally

1. Clone this repository to your local system.
2. Build and run the entire multi-service application context with a single command:
   ```bash
   docker-compose up --build