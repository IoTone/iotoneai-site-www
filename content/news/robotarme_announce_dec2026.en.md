---
author: IoTJ
title: "Announcing RobotARme: Over-the-Air Updates for Robots, AR First"
date: 2026-12-09
description: IoTone Japan announces RobotARme, a platform for signed, staged software updates to robots, devices and desktop software. The service will open at robotar.me.
tags:
    - robotarme
    - robotics
    - iot
    - ota
    - security
    - post-quantum
    - android-xr
    - webxr
---

IoTone Japan today announces **RobotARme**, a platform for delivering software and firmware updates to robots, connected devices and desktop applications. We have been building RobotARme since January 2026. The public service will open at **[robotar.me](https://robotar.me)**; we will record the launch date here when it happens.

## What it does

- **Signed releases.** Every release is signed with two keys: a classical Ed25519 key and a post-quantum ML-DSA-87 key (FIPS 204). Devices check both. Firmware checksums can also carry stateful hash-based LMS signatures (RFC 8554).
- **Staged rollout and rollback.** Updates go out to fleet groups in stages and are rolled back when a device reports failure.
- **An update agent for desktops.** The RobotARme agent keeps software current on macOS, Windows and Linux, and verifies every update before it is installed.
- **Digital twins.** Devices can carry a 3D twin (a mesh or a Gaussian splat), captured with the contributor phone app.

## AR first

RobotARme is designed to be run from a headset. Operators can manage a fleet from a WebXR command center with AR passthrough, from the Android XR app on glasses, or from a terminal interface. Signing in on a headset uses a short code confirmed from a phone, so no one has to type a password in mid-air. The service is available in English and Japanese.

## First publisher

IoTone Japan is RobotARme's first publisher: our security tool [Cyberscope RKT1](/en/news/cyberscope_rkt1_announce_dec2026/) will be distributed and updated through it.

For more information, or to discuss using RobotARme for your fleet, please [contact us](/en/contact/).
