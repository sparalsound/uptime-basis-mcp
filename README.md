# Uptime Basis Reliability, On-Call & Opsgenie 2027 Migration FinOps MCP Server

Zero-key, stateless Streamable-HTTP **Model Context Protocol (MCP)** server and OpenAPI 3.1 endpoint normalizing incompatible billing units across **10 uptime monitoring, Playwright synthetic testing, on-call responder paging, and public status page platforms**.

Interactive browser workbenches and zero-upload local configuration parsers (`0` bytes uploaded to server):
- **[10-Platform Uptime, Synthetic, On-Call & Status Page TCO Workbench](https://uptimebasis.com/)**
- **[2027 Atlassian Opsgenie Shutdown Migration Cost Calculator](https://uptimebasis.com/calculators/opsgenie-sunset-migration-cost/)**
- **[Status Page Subscriber-Cliff Break-Even Calculator (250 to 25,000 Subscribers)](https://uptimebasis.com/calculators/statuspage-subscriber-cliff-calculator/)**
- **[Playwright Browser & Multi-Region API Synthetic Execution Cost Calculator](https://uptimebasis.com/calculators/playwright-synthetic-monitoring-cost/)**
- **[Zero-Upload Local `sitemap.xml`, Prometheus `targets.yml` & OpenAPI Endpoint Sizer](https://uptimebasis.com/tools/sitemap-prometheus-endpoint-counter/)**
- **[All 24 Contract Migration Audits](https://uptimebasis.com/migrations/)** &middot; **[All 45 Pairwise Vendor Cost Schedules](https://uptimebasis.com/compare/)** &middot; **[31 Workload & Composite Stack Blueprints](https://uptimebasis.com/workloads/)**

---

## 1. Zero-Key Quick Connect (Claude Desktop, Cursor, Windsurf, MCP Clients)

No API key, OAuth flow, or local npm/Docker runtime is required. Add the remote Streamable-HTTP endpoint directly to `.cursor/mcp.json` or `claude_desktop_config.json` (see [`templates/cursor-claude-mcp.json`](./templates/cursor-claude-mcp.json)):

```json
{
  "mcpServers": {
    "uptime-basis-finops": {
      "type": "http",
      "url": "https://uptimebasis.com/mcp"
    }
  }
}
```

---

## 2. Exposed FinOps & SRE Tools

### `calculate_reliability_tco`
Deterministically normalizes monthly, 12-month, and 36-month total cost of ownership across **Hyperping**, **Better Stack**, **Instatus**, **Checkly**, **UptimeRobot**, **Oh Dear**, **PagerDuty**, **Jira Service Management (Post-Opsgenie)**, **Atlassian Statuspage**, and **Datadog Synthetics**.

- Accounts for active wake-up responder seats versus `$0` read-only observer seats.
- Converts check intervals (`15s` / `30s` / `60s` / `180s`) and regional fan-out into monthly execution counts.
- Evaluates single-vendor consolidation against modular 2-tool and 3-tool best-of-breed stacks.

### `audit_opsgenie_or_vendor_migration`
Models contract replacement savings ahead of the **2027 Atlassian Opsgenie shutdown** (new standalone sales ended June 2025) as well as migrations off **PagerDuty**, **Atlassian Statuspage** (`$99` -> `$399` -> `$1,499/mo` subscriber cliffs), and **Datadog Synthetics**.

- Direct browser schedules:
  - [Opsgenie to Hyperping All-in-One Migration Audit](https://uptimebasis.com/migrations/opsgenie-to-hyperping/)
  - [Opsgenie to Better Stack vs JSM Premium Audit](https://uptimebasis.com/migrations/opsgenie-to-better-stack/)
  - [Atlassian Statuspage ($399 Cliff) to Instatus ($15 Flat) Audit](https://uptimebasis.com/migrations/statuspage-to-instatus/)
  - [Datadog Synthetics to Checkly Playwright Audit](https://uptimebasis.com/migrations/datadog-synthetics-to-checkly/)

### `size_endpoints_from_config_snippet`
Parses raw `sitemap.xml`, Prometheus Blackbox `targets.yml`, OpenAPI `paths` JSON, or newline URL inventories to separate critical transactional APIs (`/api/`, `/auth`, `/checkout`, `/graphql`, `/health`) from static pages before sizing annual monitor brackets. For full confidential files, use the zero-upload browser RAM parser at [`https://uptimebasis.com/tools/sitemap-prometheus-endpoint-counter/`](https://uptimebasis.com/tools/sitemap-prometheus-endpoint-counter/).

---

## 3. Why Static One-Line Pricing Quotes Mislead Engineering Buyers

| Billing Cliff | Threshold | Cost Inversion Behavior |
| :--- | :--- | :--- |
| **Public Status Subscriber Cliff** | `1,001` & `5,001` subscribers | Standalone Atlassian Statuspage jumps from `$99/mo` (`1,000` cap) to `$399/mo` (`+$3,600/yr`) on subscriber `1,001`. Decoupling incident notices onto **Instatus Pro** holds status billing flat at `$15/mo` (annual) up to `5,000` subscribers with `$0` per-seat fees, while **Hyperping** bundles unlimited subscribers. |
| **Voice On-Call vs Slack Webhook** | Phone/SMS rotations vs channel alerts | With wake-up voice/SMS escalations and Chromium flows enabled (`8` active responders, `14` free observers, `80` monitors), **Hyperping Pro 100** evaluates to `$74/mo` vs `$310/mo` on per-seat stacks. Routing alerts to a shared Slack webhook without browser scripts drops **UptimeRobot** to `$29/mo` and **Oh Dear** (unlimited team logins + broken-link crawling) to `$49/mo`. |
| **Multi-Region Execution Fan-Out** | `30s` x `3+` probe regions | A single endpoint checked every `30s` across `3` regions executes `259,200` probes/month. Execution-metered platforms (**Datadog Synthetics** at `$5.00/10k` API runs) scale linearly with region count, whereas monitor-pack vendors price by active URL count. |

---

## 4. Direct REST & OpenAPI 3.1 Usage (Custom GPT Actions, CI Scripts, Python)

Query `https://uptimebasis.com/api/v1/calculate` directly via `GET` or `POST` without authentication, or import [`openapi.json`](./openapi.json) (`https://uptimebasis.com/openapi.json`) into ChatGPT Custom GPT Actions, LangChain, CrewAI, or n8n:

```bash
curl "https://uptimebasis.com/api/v1/calculate?responders=10&monitors=85&subscribers=2000&voice_paging=true&current_vendor=opsgenie"
```

Or run the zero-dependency Python CLI audit template in [`templates/opsgenie_tco_audit_cli.py`](./templates/opsgenie_tco_audit_cli.py):

```bash
python templates/opsgenie_tco_audit_cli.py --responders 12 --monitors 90 --subscribers 2500
```

---

## 5. Machine-Readable Discovery Manifests

- **Interactive TCO Workbench**: [`https://uptimebasis.com/`](https://uptimebasis.com/)
- **Methodology & Normalization Equations**: [`https://uptimebasis.com/methodology/`](https://uptimebasis.com/methodology/)
- **LLM Routing & Cliff Summary (`llms.txt`)**: [`https://uptimebasis.com/llms.txt`](https://uptimebasis.com/llms.txt)
- **MCP Discovery Manifest**: [`https://uptimebasis.com/.well-known/mcp.json`](https://uptimebasis.com/.well-known/mcp.json)
- **OpenAPI 3.1 Schema**: [`https://uptimebasis.com/openapi.json`](https://uptimebasis.com/openapi.json)
- **A2A Agent Card**: [`https://uptimebasis.com/.well-known/agent-card.json`](https://uptimebasis.com/.well-known/agent-card.json)
- **Unit Benchmark Constants JSON**: [`https://uptimebasis.com/api/v1/reliability-unit-benchmarks.json`](https://uptimebasis.com/api/v1/reliability-unit-benchmarks.json)
