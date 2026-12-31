# Roadmap — school IoT track

Collect the IoT course sheets and the school projects already done (this epic), then redo the school projects with own hardware. Drawn from `projects/ecole/cours/` and the registered repos; open items at the end.

## What exists today

| Piece | State | Knowledge |
|---|---|---|
| `iot_paul-louange` — personal MQTT lab | TP01–TP02 done: Mosquitto broker, Python emitter, TypeScript console display, browser dashboard | `projects/iot-paul-louange/README.md` |
| `IOT_Meteo` — weather-network hub | Done for the school week of 7–11 December 2026: Raspberry Pi hub (broker, SQLite, admin, dashboard), protocol v1.0 validated 2026-12-11 | `projects/ecole/2026-12-07_iot-reseau-meteo/README.md` |
| Course material | 11 TP sheets and the project brief | `projects/ecole/cours/` |

Repos: [Pauldatcom/iot_paul-louange](https://github.com/Pauldatcom/iot_paul-louange) and [2021413/IOT_Meteo](https://github.com/2021413/IOT_Meteo).

## Course progression

| Sheet | Content | Status |
|---|---|---|
| [TP01](cours/TP01.Iot_switch.md) — broker and two console apps | Mosquitto broker on the room network, console emitter and display | Done — `iot_paul-louange` |
| [TP02](cours/TP02.Iot_switch.md) — WebSocket and web page | MQTT over WebSocket, browser page updated live | Done — `iot_paul-louange` |
| [TP06](cours/TP06.Iot_wifi.md) — ESP32 on Wi-Fi | Connection, ping, NTP time, reconnection, secrets outside the code | Planned |
| [TP07](cours/TP07.Iot_Switch.md) — ESP32 joins the chain | PubSubClient, simulated measurements replacing the Python emitter, presence, interval order | Planned |
| [TP08](cours/TP08_swithc.md) — a LED | Wokwi schematic, resistor calculation, multimeter check, non-blocking blink | Planned |
| [TP09](cours/TP09.Iot_swithc.md) — a button | Debounce, short and long press state machine | Planned |
| [TP07bis](cours/TP07.bis.md) — LED driven by MQTT | Orders from a console and from web buttons, broker ACLs per card | Planned |
| [TP07ter](cours/TP07ter_aka_TP10.md) — button, web and shared state (aka TP10) | One LED state shared by the button and browser pages | Planned |
| [TP10](cours/TP10.simon_switch.md) — Simon | Four LEDs and four buttons memory game | Planned |
| [TP11](cours/TP11.Iot_switch.md) — sensor in Wokwi | DHT22 simulation ready to swap to the real DHT11, failed-read handling | Planned |
| [TP12](cours/TP12.Iot_switch.md) — the weather station | Real DHT11, TLS, pressure removed, web interface with history and settings | Planned |
| [Projet.IoTElec](cours/Projet.IoTElec.switch.md) — weather-network project | ESP32 station (captive config page, six threshold LEDs, button) and one Raspberry Pi hub per team | Hub done — `IOT_Meteo`; station side open |

## Direction

- Redo the school projects with own hardware: the Raspberry Pi 4 is kept as IoT workbench for practicing the school projects, with the ESP32 kit (ESP32-WROOM-32 DevKit, DHT11, BME280, prototyping kit) arriving around 2027-01-01 (`projects/homelab/context.md`); the other Pi stays on the services side.
- Next personal builds outside this IoT track: create the NAS, then create the cyber lab (homelab projects, tracked outside this roadmap).
- Extension exercises listed at the end of the sheets: TP12 (deep sleep between measurements, all-stations page with classroom average, dew point, humidity alert, remote update), TP10 (buzzer, accelerating sequence, best score, two-player mode). Candidates, not planned.
- Personal IoT projects after that: to be added here.

## Open items

- Which sheets to do next: TP06 is the first ESP32 sheet, but the folder has no TP03–TP05 sheets (presence and interval order, broker accounts and ACLs, measurement collector) nor a TP10bis console sheet, although later sheets rely on them. Do these sheets exist elsewhere?
- Duplicate TP10: two sheets share the number — `TP10.simon_switch.md` (Simon) and `TP07ter_aka_TP10.md` (button, web, shared state).
- Redo sequencing: Wokwi-only work (TP11, schematics) can start before the ESP32 kit arrives; TP06 needs a Wi-Fi network (room `WIFI_Events` or a phone hotspot).
- Station side of the weather-network project: the station firmware is unbuilt and only the hub repo is registered here. Build and register it when redoing the project on own hardware with the hub (protocol v1.0).
- Hub and protocol for the personal redo: `IOT_Meteo` is owned by the school account `2021413` and stays as reference. Classroom protocol v1.0 runs plain MQTT on 1883 while TP12 uses TLS on 8883 — the personal redo has to pick one.
- Personal IoT projects outside the course sheets: none specified yet; add them here after review.
