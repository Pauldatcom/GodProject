# iot_paul-louange — MQTT lab (TP01–TP02)

Personal IoT lab: hands-on MQTT practice with a local Mosquitto broker — Python emitter, TypeScript console display, browser dashboard over MQTT WebSocket (details in Layout).

- Repo: [Pauldatcom/iot_paul-louange](https://github.com/Pauldatcom/iot_paul-louange)
- Clone: `repos/perso/iot_paul-louange` (`bin/repos clone iot_paul-louange`)
- Knowledge: this folder — `session.md` (dated retex)

## Layout

| Path | Role |
|---|---|
| `emetteur/` | Python emitter (`paho-mqtt` 2.2.0): publishes simulated temperature, humidity and pressure as JSON every 3 s, QoS 0, retained |
| `afficheur/` | TypeScript console display (MQTT.js, run with `tsx`): subscribes to the topic and prints each measurement |
| `web/` | Vite + TypeScript dashboard (MQTT.js): the browser connects to `ws://<broker>:9001`; broker, port and topic are editable in the page and kept in `localStorage` |
| `mosquitto-local.conf` | Broker config: port 1883 (MQTT) and 9001 (WebSocket), anonymous access, persistence off |

## Topic and payload

- Topic: `salle/binome-paul/climat/mesures`.
- Payload JSON: `temperature_c`, `humidity_pct`, `pressure_hpa`, `measured_at` (ISO local time).
- Retained: a display or browser subscribing later immediately receives the last measurement.
- Client ids: emitter `emitter-python-paul`, console display `display-typescript-windows`, web tab `interface-web-<UUID>` (one per tab, so several tabs can stay connected).

## Run

Broker, from the repo root:

```bash
mosquitto -c mosquitto-local.conf -v
```

Python emitter:

```bash
cd emetteur
source .venv/bin/activate
pip install -r requirements.txt
python emetteur.py
```

TypeScript console display:

```bash
cd afficheur
npm install
npm start
```

Web dashboard:

```bash
cd web
npm install
npm run dev -- --host 0.0.0.0
```

`MQTT_BROKER`, `MQTT_PORT` and `MQTT_TOPIC` override the defaults of the emitter and the console display.

## Gotchas

- The Mac's broker IP is DHCP: the hardcoded default `10.10.221.178` in the console display and the web dashboard goes stale when the IP moves. Check it with `ipconfig getifaddr en0`, then pass `MQTT_BROKER` (emitter, display) or edit the Broker field in the web page — no code change.
- Ports 1883 and 9001 are anonymous: meant for the room's local network only, never exposed to the Internet.
- Vite only serves the static page (default `http://localhost:5173`); it is neither a broker nor a relay — the browser connects WebSocket straight to Mosquitto on port 9001 (no Node backend).

## Conventions

- The repo carries no `AGENTS.md`/`CLAUDE.md`; its `README.md` is the reference. Harness notes stay in English.
- Harness artifacts (notes, skills, retex) are never committed to the target repo; its `.gitignore` excludes `.venv/`, `node_modules/`, `dist/`, `__pycache__/`, `*.pyc`, `.DS_Store`.
