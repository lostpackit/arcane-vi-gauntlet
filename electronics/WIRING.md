# 5 V wiring — active Sparkle Motion Mini reference (not electrical sign-off)

Two independent copies: one for left, one for right. The current controller is the **Adafruit Mini Sparkle Motion 6160**; the current LED strip is the complete **BTF 5 mm / 160-pixel, 5 V strip per arm**. This note records the intended topology, not a completed electrical safety test.

```mermaid
flowchart TD
  USB["USB-C power bank / cable"] --> BOARD["Sparkle Motion Mini 6160"]
  BOARD -->|"5V / GPIO32 / G"| STRIP["160-pixel strip: DIN at input end"]
  BOARD -->|"GPIO14 + internal pull-up"| A["Button A -> GND"]
  BOARD -->|"GPIO27 + internal pull-up"| B["Button B -> GND"]
  BOARD --> G["Common GND"]
```

## Active pin and wiring table

| Sparkle Motion Mini pad | Connects to | Notes |
|---|---|---|
| `5V` | strip red `+5V` | Board is USB-C powered; keep polarity verified before power |
| `32` | strip green `DIN` | Board provides the level-shifted LED output |
| `G` | strip white `GND`, and both button grounds | Common ground |
| `14` | Button A switch leg to GND | Internal pull-up; use diagonally opposite switch legs |
| `27` | Button B switch leg to GND | Internal pull-up; use diagonally opposite switch legs |
| USB-C | 5 V power source | USB-C only; no USB-A adapter assumption |

The onboard JST-SH sockets are not the LED connection: leave the STEMMA QT and GPIO13 input sockets empty unless a separate approved design says otherwise. Keep the removed far-end strip connector and all bare cut pads insulated and away from metal. The current WLED setup is length 160 with segments used to disable lead-in/hidden pixels; the physical strip remains one continuous strip per arm.

## Active layout reference

Use `notes/LED_Wiring_Start_Here.md` as the source for the owner's counted indices: lead-in `0–10`, ring `11–122`, hand/channel `125–148`, crystal `149–159`, with hidden gaps. Do not substitute the historical 83- or 91-pixel diagrams.

## Safety and owner hardware checks still required

- Inspect every solder joint for bridges, loose strands and exposed conductors before power.
- Confirm strip `+5V/DIN/GND` labels and data direction at the actual input end.
- Start with a short, accessible test; then verify the complete strip at the documented WLED limiter.
- Check USB-C source behaviour, connector/pigtail temperature, strip temperature, enclosure/cover clearance and button ergonomics. These are owner hardware tests, not host-verifiable results.
- Keep a reachable disconnect; do not charge while worn; protect wires from moving fingers and sharp shell edges.

## Historical wiring — superseded, retained for traceability

The former ESP32-WROOM-32 DevKit + external 74AHCT125 plan used GPIO16 for LED data and GPIO25/26 for buttons, with a separate level shifter, inline resistor, breadboard/perfboard and 91/83-pixel layouts. It is not the purchased Sparkle Motion Mini configuration and must not be used for current assembly. Historical references remain in `electronics/ORDER_LIST.md`, `electronics/BOM.md`, and archived session notes.
