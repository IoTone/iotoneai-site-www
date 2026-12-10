---
author: IoTJ
title: "NixOS on the MediaTek Genio 720: Diana Runs Fully Local on the Cortadodeck"
date: 2026-07-25
lastmod: 2026-12-11
description: IoTone Japan ported NixOS to the MediaTek Genio 720 for GTI's Cortadodeck, and validated Diana's complete on-device voice loop on it.
tags:
    - nixos
    - mediatek
    - genio
    - arm64
    - diana-ai
    - cyberdeck
    - case-8
---

IoTone Japan has ported **NixOS** to the **MediaTek Genio 720** for GTI's **Cortadodeck**, and on July 25, 2026 validated Diana's complete voice assistant running locally on it.

## The port

- **NixOS 26.05** on the Genio 720 (MT8391): 2× Cortex-A78 and 6× Cortex-A55 cores, 8 GB of LPDDR5 and UFS storage.
- **Hermetic and reproducible.** The whole system, Diana included, is one Nix closure. Diana installs as a NixOS module, with its language model, warm-up and voice services managed as system units.
- **Mali-G57 GPU** with OpenCL working under the port.
- **Board audio** configured for the Cortadodeck's speaker and headset input, and both MIPI cameras detected.
- **Built from public sources only.** The port uses MediaTek's public documentation and our own measurements on the hardware.

## Diana on the device

Speech recognition, the language model and speech synthesis all run on the Cortadodeck itself, with no cloud service. On the board, Diana understood every test request in our speech-recognition evaluation, and, after a one-time warm-up at boot, answers its first question in about four seconds.

This port is the foundation for the [NixOS Services](/en/news/diana_ai_platform_roadmap_dec2026/) we are developing for Arm64 and x86_64, and for the local-first Diana in the CASE-8 Cyberdeck EDU edition. The deck's specification and our research are published as open hardware in [PONY-Cyberdeck-25](https://github.com/IoTone/PONY-Cyberdeck-25/).

*Recorded on 2026-12-09.*
