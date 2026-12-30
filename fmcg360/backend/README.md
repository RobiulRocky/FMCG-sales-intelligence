# FMCG360 API foundation

Python 3.11+ required.

1. Create and activate a virtual environment.
2. Install: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and set database/JWKS/issuer values.
4. Apply `../database/001_initial_schema.sql` with a trusted migration connection.
5. Run from this directory: `uvicorn app.main:app --reload`.

Protected endpoints require `Authorization: Bearer <Supabase access token>`. JWT signature, issuer, audience and expiry are checked against the configured JWKS. User identity is derived from the verified token and applied as transaction-local database context.

Endpoints: `GET /health`, `GET /api/v1/workspaces`, `POST /api/v1/workspaces`, and `GET /api/v1/dashboard/summary?company_id=...`.

This is a foundation scaffold, not production-ready deployment. Configure a dedicated backend DB role, TLS, secret management, rate limits, audit logging, migration permissions, and cross-tenant integration tests before real customer data. Secure CSV import is not implemented yet.
