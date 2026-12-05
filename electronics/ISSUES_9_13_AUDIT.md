# Electronics and firmware audit — issues #9–#13

Date: 2026-12-05 UTC  
Branch: `audit/electronics-firmware-9-13` (non-production)  
Scope: documentation reconciliation and host-verifiable checks only.

## Active configuration

Use `electronics/HARDWARE_AS_BOUGHT.md` and `notes/LED_Wiring_Start_Here.md` as the current sources:

- Adafruit Mini Sparkle Motion 6160; USB-C power; no external 74AHCT125/perfboard plan.
- One complete BTF 5 mm, 160-pixel strip per arm.
- LED data GPIO 32; Button A GPIO 14; Button B GPIO 27; buttons return to GND.
- WLED length 160; exact hidden-gap segments are documented in the LED wiring note and `electronics/wled/presets_wled16_whole_strip.json`.
- The 83-pixel, 91-pixel, 93-pixel, 39-pixel, GPIO 16/25/26, and ESP32-WROOM + external-shifter material is historical and labelled as such in the touched docs.

## Host checks

`g++` is available. `pio`/PlatformIO and Git LFS are unavailable in this host, so no target build, ESP32 flash, or LFS verification is claimed.

Command pattern:

```text
cd electronics/firmware/test
for active, -DLEGACY_91, -DLAYOUT_60, -DRING_ONLY:
  g++ -std=gnu++11 -Wall -Wextra <defines> -Istub host_check.cpp -o /tmp/host_check
  /tmp/host_check
```

Results: **PASS** for all four host variants. Active output reported `COUNT=160`, legacy cut-strip `COUNT=91`, historical fallback `COUNT=35`; estimated peaks stayed below the configured `LIMIT_MA=1000`. These are software-estimate checks, not measured current or thermal results.

## Issue handoff

| Issue | Host-verifiable result | Owner hardware blocker |
|---|---|---|
| #9 mounts | Docs identify the purchased board and button dimensions; no physical mount test performed here | Fit sled/cover and button pods against the actual printed parts and hardware |
| #10 pin map | Active wiring, WLED README, PlatformIO flags and standalone defaults agree on 32/14/27 | Owner must verify soldering/pad labels and final board wiring |
| #11 WLED | Active 160-pixel preset/readme path is documented; no device interaction performed here | Flash/configure each board, load presets, verify effects/macros on-device |
| #12 firmware | Host harness passes active and historical variants; PlatformIO unavailable | Run the `sparkle160` target with PlatformIO, then flash and test 3–5 pixels first |
| #13 current/temperature | No current, thermal, enclosure, or power-bank result claimed | Measure current and closed-cover temperature, check auto-off and connector heating |

## Explicit non-results

This audit did not flash an ESP32, run PlatformIO, slice in Bambu Studio, measure current, measure temperature, or physically validate LED strip/cover/mount fit. Those remain owner/hardware gates.
