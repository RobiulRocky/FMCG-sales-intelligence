# Vantora — MVP Preview

Vantora is a planned multi-tenant B2B SaaS product for FMCG brands, distributors and sales/marketing teams. This folder contains the browser-only preview for Vantora's FMCG Business Intelligence & Growth Platform.

## Preview
Open index.html in a modern browser. No build step or external dependency is required.

## Included
- Commercial overview: revenue, units sold, gross profit and gross margin.
- Region, category and quarter filters.
- Monthly revenue trend and category contribution.
- Product performance table.
- CSV import validation and CSV export.
- Synthetic sample data for demonstration.

## CSV format
Required headers: date,region,category,product,units,revenue,gross_profit.
Dates should use ISO format (YYYY-MM-DD). Numeric fields should contain plain numbers without currency symbols or thousands separators.

## Important limitations
This is a browser-only prototype, not the production SaaS frontend. Imported data stays in the current browser session and is not sent to a server. The demo workspace is not real authentication. There is no database, tenant isolation, user management, subscription billing, or production security yet. Do not upload confidential business data.

## Planned production architecture
- Frontend: Next.js, TypeScript, Tailwind CSS.
- API: FastAPI.
- Database: PostgreSQL with company-scoped records and row-level security.
- Authentication: managed identity provider with server-side membership checks.
- Storage: private object storage for import files.
- Billing: verified payment reconciliation and subscription entitlements.

## Next milestones
1. Authentication and company workspace creation.
2. PostgreSQL schema and tenant isolation tests.
3. Secure CSV import pipeline, mapping, validation and duplicate detection.
4. Persistent dashboard and reporting APIs.
5. Team roles, subscription plans and billing.
6. Audit logs, backups, monitoring and production deployment.

Never trust a company identifier supplied by the browser. Resolve the tenant from the authenticated user's verified membership on the server for every tenant-owned operation.
