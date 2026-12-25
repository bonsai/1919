# minyo-archive — 自治体史・民謡アーカイブの公開度サーベイ

## 目的

47都道府県（可能なら市町村まで）の「自治体の歴史文書などデジタルデータ公開度・WEBサイト充実度・更新度・見やすさ・外人向け対応・AI対応」を**6軸**で通信簿化する。アーバンデータといえば行政機関が提供するデータ（ハザードマップ等）だが、**図書館・文書館・研究所・博物館の国立研究所分**も同じ物差しで測る（行政以外の情報提供 also）。

## 調査範囲

- 町史・市史・郷土史料のデジタル公開（PDF全文／ADEAC／NDLデジCOL／スキャンのみ）
- 県アーカイブ（WAVE型）の有無
- 研究機関の民謡データ公開（歴民博・全国文化財総覧・大学アーカイブ）
- 行政サイトの6軸評価（別工程）

## 進捗

- [x] 和歌山県・海南市・旧下津町: 実測済み（`data/processed/shishi_publication_records.jsonl` 26件、2026-12-23）
- [x] 全国無料公開事例: 度会町・厚真・大網白里・湯河原・港区・大府・玄海＋公開なし对照组（大津・吹田）
- [ ] 44県分の6軸評価
- [x] 助成金・自治体メモ: `analysis/subsidy-gov-memo-20261225.md`（2026-12-25・自治体が申請主体の助成金の要点と通信簿への接続）
- [ ] assessments/cultural_assessments.jsonl 反映（dimension: documentation / access）

## データ

- `data/processed/shishi_publication_records.jsonl` — 調査記録26件（自治体史・WAVE・研究機関・報告書）
- `analysis/` — 分析メモ
- 出典の正本: `bonsai/minyo-radar` `docs/04-data/shishi-free-publishing-survey-20261223.md`（URL検証済み）

## 参照

- bonsai/47 #1（6軸基準・STANDARD.md）
- minyou-projects #128（47県通信簿）
- 1919 #11（本トピック）
