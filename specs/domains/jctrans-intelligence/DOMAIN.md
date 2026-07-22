# Domain: JCtrans Intelligence

The single bounded domain of this service. Owns the intelligence pipeline that
turns JCtrans source evidence into qualified freight-forwarding leads for Oversea
Sales.

## Domain boundary

- **In-domain:** campaign-context projection, source evidence, agent discovery,
  agent/inquiry/freight/risk models, agent fit, outreach, engagement,
  qualification, qualified leads, sales handover, sales outcome projection.
- **Out-of-domain (contracts only):** campaigns, users/RBAC, scheduler, crawler
  runtime, browser sessions, embeddings/retrieval, Sales CRM/Booking. See
  `../../architecture/SERVICE_BOUNDARY.md`.

## Packages

14 business packages (each with an authoritative spec folder under `packages/`):
campaigncontext, sourceevidence, agent, agentdiscovery, inquiry, freight,
riskmember, agentfit, outreach, engagement, qualification, qualifiedlead,
saleshandover, salesoutcome. Plus 6 `platform/*`, 4 `source/*`, 6
`integrations/*` catalogued in `../../architecture/PACKAGE_CATALOG.md`.

## Authorities

- Operating model: `../../business/OPERATING_MODEL.md`
- Ubiquitous language: `../../business/UBIQUITOUS_LANGUAGE.md`
- Package catalog + rules: `../../architecture/PACKAGE_CATALOG.md`,
  `../../architecture/PACKAGE_RULES.md`
- Dependency map: `../../architecture/DEPENDENCY_MAP.md`
- Reuse audit: `../../reuse/thg-tool-extraction/SPEC.md`
- Decisions: `../../decisions/`

## Ubiquitous naming

`Agent` = a JCtrans freight-forwarding company. AI runtimes are
`AutomationAgent`/`LLMAgent`, never `Agent`. See UBIQUITOUS_LANGUAGE.
