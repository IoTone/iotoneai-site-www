---
author: IoTJ
title: "Diana for Cardputer ADV：ハードウェアデザインの公開"
date: 2026-12-09
description: IoTone Japanは、2.8インチの外付けタッチスクリーンを備えたM5Stack Cardputer ADV版Dianaのハードウェアデザイン写真を公開しました。ファームウェア1.1はTMachを通じて応答します。
tags:
    - diana-ai
    - cardputer
    - hardware
    - esp32
    - tmach
    - voice-agents
---

IoTone Japanは、[Diana AI](/news/diana_ai_platform_roadmap_dec2026/)のポケット版 **「Diana for Cardputer ADV」** のハードウェアデザインの公開を始めました。最初の写真はGitHubに掲載しています：**[DianaCardputer issue #1](https://github.com/IoTone/DianaCardputer/issues/1)**

## ハードウェア

- **M5Stack Cardputer ADV**：56キーのキーボード、1.14インチ画面、マイク、スピーカーを備えたESP32-S3搭載のハンドヘルド端末。
- **2台目の画面。** 2.8インチのタッチスクリーン（ILI9341ディスプレイ、XPT2046タッチ）をCardputerの拡張ソケットに接続し、ヒンジ付きのマウントで本体の後ろに立てます。Dianaの顔、会話、大きな **Talk**・**Speak**・**Menu** ボタンを表示し、メニューからタッチキーボードと設定を利用できます。
- **3Dプリント用の筐体。** 5種類の筐体コンセプトと印刷用の配線図をリポジトリで公開しています。

## ファームウェア

| 日付 | リリース |
|---|---|
| 2026-09-24 | 最初のファームウェア：Cardputer ADV上のDiana音声アシスタント |
| 2026-12-08 | 1.1.0：自分のネットワーク上のTMachを通じて応答可能に |
| 2026-12-09 | 1.1.1：Dianaのすべてのスキルが TMach上で動作、設定を両方の画面から開けるように |

ソースコードは[GitHub](https://github.com/IoTone/DianaCardputer)で公開しています。ファームウェアはmicroSDカードからインストールします。

詳細については[お問い合わせ](/contact/)ください。
