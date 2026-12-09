---
author: IoTJ
title: "Diana for Cardputer ADV：ハードウェアデザイン"
date: 2026-12-09
description: IoTone Japanは、2.8インチの外付けタッチスクリーンを備えたM5Stack Cardputer ADV版Dianaのハードウェアデザインを紹介します。ファームウェア1.1はTMachを通じて応答します。
tags:
    - diana-ai
    - cardputer
    - hardware
    - esp32
    - tmach
    - voice-agents
---

IoTone Japanは、[Diana AI](/news/diana_ai_platform_roadmap_dec2026/)のポケット版 **「Diana for Cardputer ADV」** のハードウェアデザインを紹介します。

<div class="x-photos">
<figure><img src="/images/products/diana-cardputer/2026-11-21-a.jpg" alt="Diana on the Cardputer ADV with the external touchscreen showing Talk, Stop and Menu buttons" loading="lazy"><figcaption>2026-11-21 · 初期のビルド：Talk・Stop・Menuを表示した外付け画面</figcaption></figure>
<figure><img src="/images/products/diana-cardputer/2026-11-21-b.jpg" alt="Side view: the touchscreen on a hinged mount behind the Cardputer ADV" loading="lazy"><figcaption>2026-11-21 · 側面：ヒンジ付きマウント</figcaption></figure>
<figure><img src="/images/products/diana-cardputer/2026-12-06-a.jpg" alt="Diana speaking, her face shown on both screens" loading="lazy"><figcaption>2026-12-06 · 話している様子。両方の画面に顔を表示</figcaption></figure>
<figure><img src="/images/products/diana-cardputer/2026-12-06-b.jpg" alt="Diana listening in Speak mode, the PTT, Speak and Menu buttons on the touchscreen" loading="lazy"><figcaption>2026-12-06 · Speakモードで聞き取り中</figcaption></figure>
</div>

## ハードウェア

- **M5Stack Cardputer ADV**：56キーのキーボード、1.14インチ画面、マイク、スピーカーを備えたESP32-S3搭載のハンドヘルド端末。
- **2台目の画面。** 2.8インチのタッチスクリーン（ILI9341ディスプレイ、XPT2046タッチ）をCardputerの拡張ソケットに接続し、ヒンジ付きのマウントで本体の後ろに立てます。Dianaの顔、会話、大きな **Talk**・**Speak**・**Menu** ボタンを表示し、メニューからタッチキーボードと設定を利用できます。
- **3Dプリント用の筐体。** 5種類の筐体コンセプトと印刷用の配線図を作成しました。

## ファームウェア

| 日付 | リリース |
|---|---|
| 2026-09-24 | 最初のファームウェア：Cardputer ADV上のDiana音声アシスタント |
| 2026-12-08 | 1.1.0：自分のネットワーク上のTMachを通じて応答可能に |
| 2026-12-09 | 1.1.1：Dianaのすべてのスキルが TMach上で動作、設定を両方の画面から開けるように |

ファームウェアはmicroSDカードからインストールします。

詳細については[お問い合わせ](/contact/)ください。
