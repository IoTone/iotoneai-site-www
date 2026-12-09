---
author: IoTJ
title: "Diana for Cardputer ADV: Hardware Design"
date: 2026-12-09
description: IoTone Japan shows the hardware design of Diana for the M5Stack Cardputer ADV, with an external 2.8-inch touchscreen. Firmware 1.1 answers through TMach.
tags:
    - diana-ai
    - cardputer
    - hardware
    - esp32
    - tmach
    - voice-agents
---

IoTone Japan is showing the hardware design of **Diana for Cardputer ADV**, the pocket edition of [Diana AI](/en/news/diana_ai_platform_roadmap_dec2026/).

<div class="x-photos">
<figure><img src="/images/products/diana-cardputer/2026-11-21-a.jpg" alt="Diana on the Cardputer ADV with the external touchscreen showing Talk, Stop and Menu buttons" loading="lazy"><figcaption>2026-11-21 · First build: the external screen with Talk, Stop and Menu</figcaption></figure>
<figure><img src="/images/products/diana-cardputer/2026-11-21-b.jpg" alt="Side view: the touchscreen on a hinged mount behind the Cardputer ADV" loading="lazy"><figcaption>2026-11-21 · Side view: the hinged mount</figcaption></figure>
<figure><img src="/images/products/diana-cardputer/2026-12-06-a.jpg" alt="Diana speaking, her face shown on both screens" loading="lazy"><figcaption>2026-12-06 · Speaking, with her face on both screens</figcaption></figure>
<figure><img src="/images/products/diana-cardputer/2026-12-06-b.jpg" alt="Diana listening in Speak mode, the PTT, Speak and Menu buttons on the touchscreen" loading="lazy"><figcaption>2026-12-06 · Listening in Speak mode</figcaption></figure>
</div>

## The hardware

- **M5Stack Cardputer ADV**: an ESP32-S3 handheld with a 56-key keyboard, a 1.14-inch screen, microphone and speaker.
- **A second screen.** A 2.8-inch touchscreen (ILI9341 display, XPT2046 touch) connects to the Cardputer's expansion socket and stands behind it on a hinged mount. It shows Diana's face, the conversation, and large **Talk**, **Speak** and **Menu** buttons, with a touch keyboard and settings in its menu.
- **Printable enclosures.** We have drawn up five printable enclosure concepts and a printable wiring sheet.

## Firmware

| Date | Release |
|---|---|
| 2026-09-24 | First firmware: Diana's voice assistant on the Cardputer ADV |
| 2026-12-08 | 1.1.0: Diana can answer through TMach on your own network |
| 2026-12-09 | 1.1.1: every Diana skill works on TMach; settings open on both screens |

The firmware installs from a microSD card.

For more information, please [contact us](/en/contact/).
