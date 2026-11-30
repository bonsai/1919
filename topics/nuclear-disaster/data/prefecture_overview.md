# 都道府県別 原発立地・原子力防災対応の初期一覧

基準日: 2026-12-01

`nuclear_power_plant_site` は商用発電用原子炉の発電所立地県を示す。運転中かどうかではなく、建設中・停止中・廃止措置中を含む立地の有無。所在地の基礎確認は原子力規制委員会の発電所別情報を参照。

`nuclear_disaster_plan_status` は都道府県地域防災計画の原子力災害対策編を一次資料で確認してから更新する。`not_checked` は未調査であり、未策定・未対応を意味しない。

`wide_area_evacuate_or_host_role_status` は避難元・避難先・受入れ等の広域連携上の役割を別途確認する項目。原発立地の有無とは独立して判定する。

原子力災害対策編の策定対象は、原子力災害対策重点区域を設定する都道府県・市町村。PAZ/UPZは概ね5km/30kmであり、本プロジェクトの60kmは独自の調査範囲。60km圏内に入ることだけで法定重点区域とは判定しない。

## データ

```jsonl
{"prefecture_code":"01","prefecture":"北海道","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"02","prefecture":"青森県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"03","prefecture":"岩手県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"04","prefecture":"宮城県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"05","prefecture":"秋田県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"06","prefecture":"山形県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"07","prefecture":"福島県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"08","prefecture":"茨城県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"09","prefecture":"栃木県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"10","prefecture":"群馬県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"11","prefecture":"埼玉県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"12","prefecture":"千葉県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"13","prefecture":"東京都","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"14","prefecture":"神奈川県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"15","prefecture":"新潟県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"16","prefecture":"富山県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"17","prefecture":"石川県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"18","prefecture":"福井県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"19","prefecture":"山梨県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"20","prefecture":"長野県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"21","prefecture":"岐阜県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"22","prefecture":"静岡県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"23","prefecture":"愛知県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"24","prefecture":"三重県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"25","prefecture":"滋賀県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"26","prefecture":"京都府","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"27","prefecture":"大阪府","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"28","prefecture":"兵庫県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"29","prefecture":"奈良県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"30","prefecture":"和歌山県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"31","prefecture":"鳥取県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"32","prefecture":"島根県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"33","prefecture":"岡山県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"34","prefecture":"広島県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"35","prefecture":"山口県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"36","prefecture":"徳島県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"37","prefecture":"香川県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"38","prefecture":"愛媛県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"39","prefecture":"高知県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"40","prefecture":"福岡県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"41","prefecture":"佐賀県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"42","prefecture":"長崎県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"43","prefecture":"熊本県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"44","prefecture":"大分県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"45","prefecture":"宮崎県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"46","prefecture":"鹿児島県","nuclear_power_plant_site":true,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
{"prefecture_code":"47","prefecture":"沖縄県","nuclear_power_plant_site":false,"nuclear_disaster_plan_status":"not_checked","wide_area_evacuate_or_host_role_status":"not_checked","as_of":"2026-12-01"}
```

## 公的資料

- 原子力規制委員会 発電所別情報: https://www.nra.go.jp/Selection/hatudensho_betu_index.html
- 内閣府 原子力防災「計画・指針・マニュアル等」: https://www8.cao.go.jp/genshiryoku_bousai/keikaku/keikaku.html
- 令和8年版 防災白書「地域防災計画・避難計画の策定と支援」: https://www.bousai.go.jp/kaigirep/hakusho/r08/honbun/1b_2s_03_01.html
