---
author: IoTJ
title: "Announcing Cyberscope RKT1: Repeatable Security Audits from Pinned SBOMs"
date: 2026-12-09
description: IoTone Japan announces Cyberscope RKT1, a security audit tool for source code, binaries, firmware and cloud deployments. In use internally since November 2026; commercial licensing for businesses is planned.
tags:
    - cyberscope
    - security
    - sbom
    - post-quantum
    - devsecops
---

IoTone Japan today announces **Cyberscope RKT1**, a tool for setting up security audits of source code, binaries, firmware and cloud deployments, and for running them again later.

## Record to date

| Date | Event |
|---|---|
| 2026-11-03 | Development begins |
| 2026-11-10 | Version 0.1.0 |
| 2026-11-12 | Version 0.2.0: install script and Nix delivery |
| 2026-12-06 | Version 0.3.0: post-quantum cryptography inventory |
| 2026-12-07 | Releases signed with post-quantum ML-DSA-87 keys |

Cyberscope RKT1 is in use inside IoTone Japan today, including for the security audit of our own [RobotARme](/en/news/robotarme_announce_dec2026/) platform. It is not yet available to customers.

## What it does

- **Starts every audit from a pinned SBOM.** The software bill of materials is recorded with its hash, generator and date, so every finding can be traced to exactly what was examined.
- **Checks against pinned vulnerability feeds.** CISA KEV (known exploited), FIRST EPSS (likelihood of exploitation), OSV.dev and NVD. The same inputs always give the same findings.
- **Scans the code itself** for weak cryptography, hardcoded credentials and private keys, and unsafe deployment settings in Dockerfiles, Kubernetes, Terraform and CloudFormation.
- **Inventories cryptography for the post-quantum transition**, so you can see what must change before quantum-capable attackers arrive.
- **Turns findings into work.** Each finding is graded on a four-level urgency scale and becomes an item on a punch list with an owner and a status. A later `revisit` reports what changed: new vulnerabilities, newly exploited ones, and what was fixed.
- **Works offline.** Analysis runs on your machine. Cyberscope never sends source code or binaries anywhere. It is an auditing tool only and does no active probing.

Reports are produced as Markdown, self-contained HTML, SARIF and JSON.

## Availability

Cyberscope RKT1 runs on macOS (Apple silicon), Windows (x86_64) and Linux (x86_64 and arm64), and will be distributed and kept up to date through RobotARme. We plan to offer commercial licences to businesses; we will record that release here when it happens.

To discuss an audit or early access, please [contact us](/en/contact/).
