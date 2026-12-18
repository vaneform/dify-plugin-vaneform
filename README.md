# Vaneform Dify Plugin

Official Dify tool plugin for the **[Vaneform](https://vaneform.com)** Website Traffic & Domain Intelligence API.

Retrieve estimated monthly visits, global/category rankings, top countries, traffic channel mix, 100-domain batch traffic lookups, and WHOIS/RDAP domain snapshots inside your Dify Workflows, Chatflows, and Agents—with explicit observation dates (`as_of`) and confidence labels on every estimate.

## Included Tools

1. **Lookup Website Traffic (`lookup_traffic`)** — Live monthly visits, global/category rank, top countries, channel mix, and 3-month trend (`GET /api/v1/traffic/lookup`).
2. **Bulk Lookup Traffic (`bulk_traffic`)** — Batch lookup 1 to 100 domains in one call with optional idempotency key and automatic UTC same-month deduplication (`POST /api/v1/traffic/bulk`).
3. **Get Domain Snapshot (`get_domain`)** — Read `scale`, `registry` (WHOIS/RDAP), `profile`, and `popularity` signals (`GET /api/v1/domains/{domain}`). Free and Pro check cached data first. When requested, missing monthly visits and missing or expired registration records are checked independently.

## Setup & Authentication

1. Install **Vaneform** from Dify Marketplace.
2. Create a free account at https://vaneform.com and generate an API key (`vf_live_...`) at https://vaneform.com/account/api (includes **100 free monthly credits**, no credit card required).
3. Open **Authorize** on the Vaneform plugin in Dify and paste your `vf_live_...` API key. Dify validates credentials against `GET https://vaneform.com/api/v1/account` (`0` credits spent).

## Connection & Links

- **Source Repository:** https://github.com/vaneform/dify-plugin-vaneform
- **Vaneform Platform:** https://vaneform.com
- **API Reference:** https://vaneform.com/docs/api
- **Bulk Traffic API & Credit Packs:** https://vaneform.com/bulk-api
- **Support Contact:** support@vaneform.com

## License

[MIT](LICENSE)
