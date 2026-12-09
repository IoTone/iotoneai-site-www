---
author: IoTJ
title: "Diana for Cardputer ADV: Hardware Design Posts"
date: 2026-12-09
description: IoTone Japan publishes hardware design photos of Diana for the M5Stack Cardputer ADV with an external 2.8-inch touchscreen. Firmware 1.1 answers through TMach.
tags:
    - diana-ai
    - cardputer
    - hardware
    - esp32
    - tmach
    - voice-agents
---

IoTone Japan has started publishing hardware design posts for **Diana for Cardputer ADV**, the pocket edition of [Diana AI](/en/news/diana_ai_platform_roadmap_dec2026/). The first photos are on GitHub: **[DianaCardputer issue #1](https://github.com/IoTone/DianaCardputer/issues/1)**.

## The hardware

- **M5Stack Cardputer ADV**: an ESP32-S3 handheld with a 56-key keyboard, a 1.14-inch screen, microphone and speaker.
- **A second screen.** A 2.8-inch touchscreen (ILI9341 display, XPT2046 touch) connects to the Cardputer's expansion socket and stands behind it on a hinged mount. It shows Diana's face, the conversation, and large **Talk**, **Speak** and **Menu** buttons, with a touch keyboard and settings in its menu.
- **Printable enclosures.** Five enclosure concepts and a printable wiring sheet are in the repository.

## Firmware

| Date | Release |
|---|---|
| 2026-09-24 | First firmware: Diana's voice assistant on the Cardputer ADV |
| 2026-12-08 | 1.1.0: Diana can answer through TMach on your own network |
| 2026-12-09 | 1.1.1: every Diana skill works on TMach; settings open on both screens |

The source code is on [GitHub](https://github.com/IoTone/DianaCardputer). The firmware installs from a microSD card.

For more information, please [contact us](/en/contact/).
