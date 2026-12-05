# Vi gauntlet animated lighting — active electronics package

**Active hardware is recorded in [HARDWARE_AS_BOUGHT](HARDWARE_AS_BOUGHT.md) and [LED_Wiring_Start_Here](../notes/LED_Wiring_Start_Here.md):** Adafruit Sparkle Motion Mini 6160, one complete 160-pixel BTF strip per arm, LED GPIO 32, buttons GPIO 14/27. Historical design-review material below remains for traceability and is not a purchase or release approval.

- **Two gauntlets, independent**: 1 ESP32-class controller, 2 momentary thumb-reachable buttons and 1 protected 5 V USB power bank **per gauntlet** (totals: 2 boards, 4 buttons, 2 banks).
- **Effects agreed**: idle breathing, charging, energy chase, power surge, flash/special attack, arcane sparks/overload; blue/cyan with violet/magenta accents. See [EFFECTS](EFFECTS.md).
- **Firmware**: WLED + presets/buttons is the **preferred path**. [wled/presets.json](wled/presets.json) is a proposed configuration; [firmware/src/main.cpp](firmware/src/main.cpp) is a **separate, alternative** ESP32 Arduino reference for exact one-shot flash, not a WLED extension. Neither is device-tested.
- **Parts**: [BOM](BOM.md); **wiring**: [WIRING](WIRING.md); **review tasks**: [REVIEW_CHECKLIST](REVIEW_CHECKLIST.md).

**Measured from original CAD by Claude, not physical**: ring trough 27.1 mm radial width × 13.3 mm depth, outer-wall circumference ~351 mm; back-of-hand strip window 13.3 mm wide × 1.56 mm thick × 238 mm long; crystal reference 37 × 10 × 65 mm. The ring wall *may* accommodate bare 8 or 10 mm RGB strip, but cover closure, wire exit and actual printed V5 fit remain untested. Earlier ~2.7 mm narrow accent strip idea is also unverified. **V5 hand/crystal lighting and mounts are not yet restored.** See [Claude audit](../audits/results/ELECTRONICS_FIT.md) and [V5 README](../releases/v5/Vi_Gauntlet_X1C_V5_Draft/README_V5_DRAFT.md).

**Historical provisional counts:** 39, 93, and 83-pixel layouts below are retained for traceability only. They are superseded by the active whole-strip 160-pixel configuration; do not use them for current wiring or firmware setup.

**Historical strip review (2026-11-14):** see [LED_STRIP_COMPARISON](LED_STRIP_COMPARISON.md). The 144 LEDs/m / 93-pixel recommendation is superseded by the purchased BTF 160 LEDs/m strip and the owner's active whole-strip 160-pixel decision.

**Code, WLED and wiring review (Claude, 2026-11-14, reading only):** [CODE_AND_WLED_REVIEW](CODE_AND_WLED_REVIEW.md).

**Historical order list:** [ORDER_LIST](ORDER_LIST.md). Its 83-pixel and old-controller sections are retained as history; current hardware and 160-pixel routing are defined by the two active sources linked above.
