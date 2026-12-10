---
author: IoTJ
title: "ロードマップ事前発表：音声エージェントのためのプラットフォーム「Diana AI」"
date: 2026-12-09
lastmod: 2026-12-11
description: IoTone Japanは、ローカル音声エージェントのためのプラットフォーム「Diana AI」のロードマップを、TMach AI、Arm64・x86_64向けNixOSサービス、CASE-8サイバーデッキ・リファレンスデザインとあわせて事前発表しました。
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

IoTone Japanは本日、音声エージェントのためのプラットフォーム **「Diana AI」** のロードマップを事前発表しました。Dianaはハッカソンのプロジェクトとして誕生し、当社のアプリ [DianaXR](/news/xreal_aura_launch_dianaxr_meshmore_oct2026/) に搭載されているアシスタントです。すべてのリポジトリとプラットフォームで共同開発を進めており、現在、他の製品、デバイス、チームがその上に構築できるプラットフォームへと発展させています。

本発表はロードマップの発表です。一般提供の日程は未定であり、各リリースは実施時に本ページにて記録します。

## Diana AI

Dianaは聞き、考え、話します。音声認識、実際のツールを呼び出せる言語モデル、音声出力を、**ローカル**で動作するよう設計された1つのアーキテクチャにまとめました。クラウドサービスを必要とせず、お客様自身のハードウェア上で動作します。

| プラットフォーム | 状況 |
|---|---|
| Windows | 移植済み |
| macOS | 移植済み |
| Linux（NVIDIA GPU） | 移植済み |
| Arm64 Linux（Mali GPU、MediaTek Genio 720） | 移植済み |
| M5Stack Cardputer ADV（[ハードウェア](/news/dianacardputer_hardware_dec2026/)） | 移植済み |
| Android | 開発中 |
| iOS | 開発中 |
| WASM／WebGPU（ブラウザ） | 開発中 |

DianaはすでにTMach AIと連携しています。Cardputer ADVでは、Dianaのすべてのスキルが TMachサーバー上で動作します。

## TMach AI

[TMach AI](https://github.com/IoTone/Telemachus) は、チーム向けのセルフホスト型AIワークスペースです。チャット、ツールを使うエージェント、文書処理、翻訳、検索、ワークフローを、アカウントと権限管理のもとで、お客様自身のハードウェア上で提供します。インターネット接続がまったくなくても動作し、インターフェースは日本語と英語に対応しています。

TMachはIoTone, Inc.がMITライセンスで公開しているオープンソースソフトウェアで、IoTone Japanが商用提供しています。システム全体を解説した無料の開発者向けブック [*TMach for Developers*](https://iotone.github.io/Telemachus/docs/book/) も公開しています。

## Arm64・x86_64向けNixOSサービス

Diana AIとTMachをシステムサービスとしてインストールする、ハーメティックなNixパッケージとNixOSモジュールです。Arm64のエッジボードでもx86_64のサーバーでも同じビルドが動作するため、デプロイを正確に再現できます。NixOSサービスは日本市場向けに開発中です。

IoTone Japanは、CortadodeckのためにNixOSをMediaTek Genio 720へ移植しました。Dianaのローカル音声処理の一連の流れは、この移植版の上で動作しています。

## CASE-8 サイバーデッキ・リファレンスデザイン

CASE-8サイバーデッキは、GTIのCortadodeckをベースにしたリファレンスデザインです。[Kickstarterキャンペーン](https://www.kickstarter.com/projects/874883570/case8)は終了しており、本プロジェクトはGoogleのイノベーション賞（賞金1万ドル）を受賞しました。IoTone Japanは **EDU** 版（[CASE 8 for Education](https://globalscaletechnologies.com/product/case-8-for-education/)）のソフトウェアを開発しており、音声認識・言語モデル・音声出力をすべて端末上で実行する、ローカルファーストのDiana AIを搭載します。

当社によるサイバーデッキの取り組みは、オープンハードウェアとして公開しています。[PONY-Cyberdeck-25リポジトリ](https://github.com/IoTone/PONY-Cyberdeck-25/)では、機能仕様書、EDU版の設計と部品表（Cortadodeck 720、5インチMIPI-DSIディスプレイ、1セルLiPoバッテリー）、研究中のすべての機能の状況を、MITライセンスで公開しています。目指すのは、プログラミング学習、AIの活用、コミュニケーションのために、自分で組み立て、改造し、ずっと使い続けられるコンピューターです。

- **データはあなただけのもの。** AIは他社のクラウドではなく、端末上で動作します。
- **長期サポート。** NixOSによる安定した再現可能なプラットフォームで、2〜3年ごとの買い替えを促しません。
- **実機で検証済み。** 当社の[NixOS移植版](/news/nixos_genio720_cortadodeck_jul2026/)は、Cortadodeck上でディスプレイ、GPU（Vulkan 1.3、WebGPU）、NPU、2基のカメラ、オーディオ、Wi-Fi・Bluetooth、niriデスクトップ、教育向けのインストール可能なアプリパック、Dianaを動作させています。
- **インターネットに頼らない通信。** ピアツーピアのメッシュ通信のプロトタイプを開発中です。

*2026年12月11日、オープンハードウェアのリポジトリについて追記しました。*

## パートナー募集

音声エージェント、デバイス、プライベートAIの導入に取り組むパートナーを募集しています。[お問い合わせ](/contact/)ください。
