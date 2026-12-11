---
author: IoTJ
title: "MediaTek Genio 720へのNixOS移植：CortadodeckでDianaが完全ローカルに動作"
date: 2026-07-25
lastmod: 2026-12-11
description: IoTone Japanは、GTIのCortadodeckのためにNixOSをMediaTek Genio 720へ移植し、その上でDianaの音声処理の一連の流れが端末上だけで動作することを検証しました。
tags:
    - nixos
    - mediatek
    - genio
    - arm64
    - diana-ai
    - cyberdeck
    - case-8
---

IoTone Japanは、GTIの **Cortadodeck** のために **NixOS** を **MediaTek Genio 720** へ移植し、2026年7月25日、その上でDianaの音声アシスタント全体がローカルで動作することを検証しました。

## 移植の内容

- Genio 720（MT8391）上の **NixOS 26.05**。Cortex-A78×2、Cortex-A55×6のCPUコア、8 GBのLPDDR5メモリ、UFSストレージを搭載しています。
- **ハーメティックで再現可能。** Dianaを含むシステム全体が1つのNixクロージャです。DianaはNixOSモジュールとしてインストールされ、言語モデル、ウォームアップ、音声サービスはシステムユニットとして管理されます。
- **Mali-G57 GPU** のOpenCLが移植版上で動作しています。
- **ボードのオーディオ** をCortadodeckのスピーカーとヘッドセット入力に合わせて設定し、2基のMIPIカメラも認識しています。
- **公開情報のみで構築。** 移植には、MediaTekの公開ドキュメントと当社によるハードウェア上の計測結果のみを使用しています。

## 端末上で動作するDiana

音声認識、言語モデル、音声合成はすべてCortadodeck上で動作し、クラウドサービスは使用しません。ボード上で行った音声認識の評価では、すべてのテスト用リクエストを正しく理解し、起動時に一度だけウォームアップを行った後は、最初の質問に約4秒で応答します。

この移植は、当社が開発中のArm64・x86_64向け[NixOSサービス](/news/diana_ai_platform_roadmap_dec2026/)と、CASE-8サイバーデッキEDU版に搭載するローカルファーストのDianaの基盤となっています。サイバーデッキの仕様と当社の研究成果は、[PONY-Cyberdeck-25](https://github.com/IoTone/PONY-Cyberdeck-25/)でオープンハードウェアとして公開しています。

*2026年12月9日記録。*
