# 独立開発と既存資産
確認済み管理資料（読むのみ）:
- WARHAMMER NAVI 共通開発指示書 V1.0: https://docs.google.com/document/d/15ccVxq7XhzcjI9kx9dn1L6Eu_cxUQjYPP8g0P1NjN0o/edit
- NAVI_BETA210_STATUS.md: https://drive.google.com/file/d/1TA7-xjF3RKMC2UXzQh46hslzhkX-cVp5/view
既存の common_ability.js, phase.js, tracker.js の責務・戦闘ダイス支援への接続記録を確認。現行ソースそのものは取得・統合していない。既存の審査済み能力・公式データを推測で複製しない。旧公開main、監視、Windows原本は無変更。

## 将来の接続境界
engine.mjs はゲーム非依存の抽選、順序、集計、除外、振り直しを担当。app.mjs は操作・表示・結果履歴。アダプターでは各ゲームの固有ルールを実装し、engineの共通処理を利用する。ゲーム別アダプターの実装・公式データ統合は次工程。
将来のバトルイベントは gameId,battleId,round,actor,phase,action,target,before,after,eventId,source,verified を保持し、状態更新時に取り消し可能にする。
能力には出典・版・ページ・発動イベント・条件・所有者・必須任意・使用回数・有効期限を保持し、不明条件は要確認として自動適用しない。

- 先行: スピアヘッド。残存兵数×武器攻撃数、ヒット→ウーンド→セーヴ→加護→ダメージ、追加/復活/負傷の記録。各段階を確定前に確認、振り直し、特殊効果を挿入可能。
- ターン開始、ラウンド開始、ヒーローフェイズ等の能力トリガー。魔法・祈祷・対抗判定・突撃の固有処理。汎用合計判定は現版で可能。
- AoS、40K、KT、UWを別アダプター化。ダメージ割当、通常/クリティカル、相殺、専用絵柄などをそれぞれ正式資料と照合。
- 既存NAVI連携は共通イベント・能力形式を照合してから別ブランチで検証。本番反映にはユーザー承認を求める。
