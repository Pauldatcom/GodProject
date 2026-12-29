# IOT_Meteo — réseau météo hub

School IoT project, week of 7–11 December 2026: the team hub (Raspberry Pi) of a weather-station network. ESP32 stations talk MQTT to the hub, which stores measurements and serves a dashboard and an admin panel.

- Repo: [2021413/IOT_Meteo](https://github.com/2021413/IOT_Meteo) — public, owned by the school account `2021413`, not by Pauldatcom. Cloned over HTTPS.
- Clone: `repos/ecole/IOT_Meteo` (`bin/repos clone IOT_Meteo`)
- Knowledge: this folder — `session.md` (dated retex); course material in `projects/ecole/cours/`; roadmap in `projects/ecole/roadmap.md`.

## Layout

npm workspaces monorepo (TypeScript, Node 22+):

| Path | Role |
|---|---|
| `api/` | Hub server: Express HTTP + MQTT client, strict TypeScript, SQLite store |
| `web/` | React dashboard and admin panel: TanStack Router and Query, Tailwind |
| `shared/` | Protocol Zod schemas (topics, messages, bounds) and the API/web contract |
| `broker/` | Mosquitto configuration and ACL |
| `pi/` | Raspberry Pi installer, systemd service and chrony config |
| `docs/protocol.md` | Protocol spec v1.0 (validated 2026-12-11) |
| `deploy.sh` | Cross-compiles, copies to the Pi and installs Mosquitto, chrony, Node and the service |

## Conventions

- The target repo's own `README.md` and `docs/protocol.md` are the reference; it carries no `AGENTS.md`/`CLAUDE.md`. Its prose is in French — harness notes stay in English.
- Everything on the wire is English: topics, field names, values. All topics live under `weather/stations/<station_id>/`.
- Station `station_id` is the Wi-Fi STA MAC, 12 lowercase hex chars; stations are anonymous on the broker (no secrets in firmware), the hub connects as `hub-a` or `hub-b`.
- Commands: `npm install`, `npm run dev:api`, `npm run dev:web`, `npm run typecheck`, `npm test`, `npm run simulate -- <mqtt-url> <station_id> <name> <location>`.
- Rework deployed to the Pi is done by re-running `./deploy.sh user@pi-address`; it also resynchronises the Pi clock after a power cut.

## Course material

- `projects/ecole/cours/` — the 11 TP sheets (`TP01`, `TP02`, `TP06`, `TP07`, `TP07.bis`, `TP07ter_aka_TP10`, `TP08`–`TP12`) and the project brief (`Projet.IoTElec`), French school source copied verbatim; the Wi-Fi password in `TP06.Iot_wifi.md` is redacted.
- `projects/ecole/roadmap.md` — roadmap of the school project (later story).
