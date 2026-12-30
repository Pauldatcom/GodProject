# homelab — context

Settled decisions for epic #24 (personal home lab — storage, services, domotique and cyber lab). Do not re-open without a new reason.

## Decisions

| Subject | Decision | Rationale |
|---|---|---|
| Pi roles | Pi 5 = services hub (Docker services, carries the reading stack from epic #10); Pi 4 = IoT workbench (courses, MQTT, prototyping) | Services stay stable on the newest board; the workbench can be reflashed and reconfigured freely without touching services |
| Storage path | USB disks on the Pi 5 now (2× external 2.5" 2 TB USB 3.0 quoted by the vendor: one live disk, one local backup disk); dedicated mini-PC/NAS enclosure only later if a phase needs it | Smallest step that works; no RAID at the start — the local backup copy already covers the loss of one disk |
| Backup strategy | 3-2-1: live data + local backup copy (rsync or restic) + encrypted cloud offsite (restic or Borg) | Data stays mine and survives a house-level incident; the offsite subscription (~10 €/month budget, Hetzner Storage Box or Backblaze B2 candidates) is the accepted exception to the "no paid dependency" safeguard — provider and price fixed once the data volume is known |
| Remote access | Tailscale now (phone + Pi clients, zero open ports, free tier); WireGuard self-hosted as a later lab exercise (phase 5 cyber lab), with headscale as the self-hosted alternative; reverse proxy deferred until a public-sharing need exists | Works behind residential CGNAT without opening any port |
| Repo shape | One repo, `repos/perso/homelab` on GitHub | Compose files, runbooks (backup/restore, upgrades), service catalog — reviewed like any other project |
| Knowledge | `projects/homelab/` in this harness | Context, decisions, retex — never committed into the target repo |

## Architecture target

- Pi 5 = services hub: Docker services, starting with the reading stack from epic #10 (FreshRSS hub and newsletter-to-RSS), with the USB storage attached.
- Pi 4 = IoT workbench: course projects, MQTT broker, ESP32 prototyping; easily flashable or reconfigurable without touching the services hub.
- Storage: one 2.5" 2 TB USB 3.0 disk for live data, one for the local backup copy — no RAID at the start, NAS/mini-PC only if a later phase justifies it.
- Backups: 3-2-1 — live data, local copy, encrypted offsite copy.
- Remote access: Tailscale mesh between the Pis and the phone; self-hosted WireGuard (or headscale) as a phase 5 exercise.

## Hardware inventory

| Item | Detail | Status |
|---|---|---|
| Pi 5 kit (services hub) | Pi 5 2 GB + official 27 W PSU + case with fan + 64 GB microSD + micro-HDMI adapter | Ordered, arriving ~2027-01-01 |
| Pi 4 (IoT workbench) | New, arriving ~2027-01-01 | Ordered |
| ESP32 kit | ESP32-WROOM-32 DevKit, 30-pin format (matches the Wokwi course reference); a second ESP32-WROOM board is acceptable | Ordered |
| BME280 sensor | I2C, replaces the DHT11-only setup for the MQTT project | Ordered |
| DHT11 sensor | From the ESP32 kit | Ordered |
| Prototyping kit | Breadboards, resistors, multimeter, tools | Ordered |
| 4 disks + €10 external enclosure | Type, capacity, age and health unknown (SSD or HDD, USB 2/3, powered or not) | Pending vendor answer — potential backup-disk reuse if healthy |
| 2× external 2.5" 2 TB USB 3.0 | One live-data disk, one local-backup disk | Being quoted by the vendor |

The ~280 € order (Pi 5 kit, ESP32 kit, sensors, prototyping kit) was placed with a tech vendor.

## Vigilance points

- SMART health check required on every disk before first use — mandatory for the 4 reused disks (type, capacity, age and health unknown) and good practice for the new ones before their first service.
- Tailscale account protected with 2FA — it is the single door into the lab.
- Secrets and keys never committed: `.env` stays out of git, restic/Borg repository passwords live in a password manager, not in the repo.
- USB power limits on the Pi 5: bus-powered 2.5" disks can exceed what the USB ports deliver even with the 27 W PSU — prefer a powered hub or self-powered enclosures.
- Residential line caveats: CGNAT (no inbound ports) and port 25 often blocked — this shapes remote access (Tailscale first) and anything needing inbound mail; recorded here so later stories do not rediscover it.

## Next story — storage + backups

Scope proposed from the decisions above:

- Mount the two 2 TB USB disks on the Pi 5 (SMART check first), one for live data, one for the local backup copy.
- Set up the local copy (rsync or restic) and the encrypted offsite copy (restic or Borg) on the chosen provider; fix the provider and price from the actual data volume.
- Exercise backup and restore round-trips on both copies and document the runbook (backup/restore, upgrades) in the `homelab` repo.
