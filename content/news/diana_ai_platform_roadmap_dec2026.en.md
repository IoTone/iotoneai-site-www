---
author: IoTJ
title: "Roadmap Pre-Announcement: Diana AI, a Platform for Voice Agents"
date: 2026-12-09
description: IoTone Japan pre-announces Diana AI as a platform for local voice agents, together with TMach AI, NixOS Services for Arm64 and x86_64, and the CASE-8 Cyberdeck reference design.
tags:
    - diana-ai
    - voice-agents
    - ai
    - tmach
    - nixos
    - cyberdeck
    - case-8
    - roadmap
---

IoTone Japan today pre-announces the roadmap for **Diana AI**, a platform for voice agents. Diana began as the assistant inside our [DianaXR](/en/news/xreal_aura_launch_dianaxr_meshmore_oct2026/) app. We are now making it a platform that other products, devices and teams can build on.

This is a roadmap announcement. Dates for general availability have not been set; we will record each release here as it happens.

## Diana AI

Diana listens, thinks and speaks. Speech recognition, a language model that can call real tools, and speech output are combined in one architecture designed to run **locally**, on hardware you own, with no cloud service required.

| Platform | Status |
|---|---|
| Windows | Ported |
| macOS | Ported |
| Linux with NVIDIA GPU | Ported |
| Linux on Arm64 with Mali GPU (MediaTek Genio 720) | Ported |
| M5Stack Cardputer ADV | Ported |
| Android | In development |
| iOS | In development |
| WASM / WebGPU (in the browser) | In development |

Diana already integrates with TMach AI: on the Cardputer ADV, every Diana skill runs against a TMach server.

## TMach AI

[TMach AI](https://github.com/IoTone/Telemachus) is a self-hosted AI workspace for teams: chat, an agent that uses tools, document processing, translation, search and workflows, behind real accounts and permissions, on hardware you own. It works with no internet connection at all, and its interface ships in English and Japanese.

TMach is open source from IoTone, Inc. under the MIT license, and is offered commercially by IoTone Japan. A free developer book, [*TMach for Developers*](https://iotone.github.io/Telemachus/docs/book/), covers the whole system.

## NixOS Services for Arm64 and x86_64

Hermetic Nix packaging and NixOS modules that install Diana AI and TMach as system services. The same build runs on Arm64 edge boards and on x86_64 servers, so a deployment can be reproduced exactly.

## CASE-8 Cyberdeck Reference Design

The CASE-8 Cyberdeck is a reference design based on GTI's Cortadocase ([Kickstarter](https://www.kickstarter.com/projects/874883570/case8)). IoTone Japan is making the software for the **EDU** edition, which features a local-first Diana AI design: speech recognition, the language model and speech output all run on the device.

## Work with us

We are looking for partners building voice agents, devices and private AI deployments. Please [contact us](/en/contact/).
