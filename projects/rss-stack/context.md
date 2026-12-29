# rss-stack — context

Settled decisions for epic #10 (personal reading pipeline). Do not re-open without a new reason.

## Decisions

| Subject | Decision | Rationale |
|---|---|---|
| Primary reader | FreshRSS, self-hosted | API compatible with mobile apps (NetNewsWire, Reeder, FeedMe); native OPML export, data stays mine |
| Hosting | Raspberry Pi already owned, Docker deployment | Nearly everything needed is already there; no paid VPS |
| Repo shape | Code + infra repo `repos/perso/rss-stack` on GitHub (`git@github.com:Pauldatcom/rss-stack.git`) | Compose files, `.env.example` (secrets out of git), deploy README, backup/restore procedure, curated OPML list |
| Knowledge | `projects/rss-stack/` in this harness | Context, decisions, retex — never committed into the target repo |

Future migration to a NAS is expected later, as a separate future project. It is not the `iot_paul-louange` repo (old school project with a classmate). Keep the compose/volume layout NAS-migration-ready: named volumes, no host-specific absolute paths.

## Architecture target

- FreshRSS as the hub, fed by RSS/Atom feeds and email newsletters converted to RSS via kill-the-newsletter.
- Curated feeds: news.humancoders.com, evilmartians.com, pragmaticengineer.com, simonwillison.net — versioned as an OPML list in the `rss-stack` repo.

## Vigilance points

- Self-hosted kill-the-newsletter needs a domain with MX pointing to the Pi and inbound port 25, which residential ISPs often block. Fallback: public kill-the-newsletter.com instance or an IMAP-to-RSS converter. To settle in the newsletter story.
- Remote/mobile access outside home needs Tailscale/WireGuard or a reverse proxy. To include in the deploy story.

## Next story — deploy the hub on the Raspberry Pi

Scope proposed from the decisions above:

- Create the `rss-stack` repo layout: `docker-compose.yml` (FreshRSS, volumes ready for NAS migration), `.env.example`, deploy README.
- Deploy FreshRSS on the Pi, expose it on the local network, verify feed subscription and OPML export round-trip.
- Cover remote/mobile access (Tailscale/WireGuard or reverse proxy) and document the backup/restore procedure.
- Add the curated OPML list and verify the four feeds land in FreshRSS.
