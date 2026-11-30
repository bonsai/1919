#!/usr/bin/env python3
"""Build the nuclear-plant / municipality distance dataset and map.

Outputs:
  data/nuclear_plants.jsonl        発電用原子炉の立地点マスター
  data/nuclear_distances.jsonl     自治体ごとの最寄り原発距離（municipality_code で JOIN）
  visualizations/nuclear-map.svg   原発と 30km / 50km 同心円の地図
  visualizations/nuclear-map.html  地図を眺める用ページ

Inputs (not committed; download URLs are documented in visualizations/nuclear-map.md):
  data/municipalities.jsonl                  自治体マスター（要: 先に生成）
  --p05-dir DIR                              国土数値情報 P05-22 の都道府県別 GeoJSON を展開したディレクトリ
  --japan-geojson FILE                       都道府県ポリゴンの GeoJSON（dataofjapan/land）

Distance method:
  役場本庁の点（P05 分類コード1）から発電所代表点までの球面距離（haversine、地球半径 6,371,008.8m）。
  結果はメートル単位の整数で記録するが、座標精度（役場・発電所とも代表点で概ね数百m〜1km級）
  のため、メートル未満はもちろん、10m単位の桁にも実質的な意味はない。nuclear-map.md 参照。

防災担当部門について:
  部署名は個別に確認できた自治体だけを書く方針のため、本スクリプトでは一律 null +「要確認」。
  立地自治体と UPZ（おおむね30km圏）の目安に該当する自治体には、原子力災害対策特別措置法に
  基づく地域防災計画（原子力災害対策編）の策定義務がある旨を根拠として記録する。
  なお公式の重点区域は自治体区域の重なりで定まるため、役場点距離による判定とは一致しない。
"""
import argparse
import json
import math
from pathlib import Path

AS_OF = "2026-12-01"
EARTH_R_M = 6_371_008.8

# ---------------------------------------------------------------------------
# 発電用原子炉の立地点（代表点座標は各発電所の公開座標。出典: src-wikipedia-nuclear-plants-jp）
# status は 2026-12-01 時点の要約。詳細は notes に記す。
# 核燃料サイクル施設（六ヶ所再処理工場等）や研究炉は対象外。
# ---------------------------------------------------------------------------
PLANTS = [
    # plant_id, name, operator, prefecture, host municipality names, lat, lng, status, notes
    ("plant-tomari", "泊発電所", "北海道電力", "北海道", ["泊村"], 43.03611, 140.51250, "停止中",
     "全3基停止中。3号機は2025年7月30日に新規制基準の設置変更許可を受けた。"),
    ("plant-ohma", "大間原子力発電所", "電源開発", "青森県", ["大間町"], 41.50972, 140.91028, "建設中",
     "1基建設中（未運転）。フルMOXのABWR。"),
    ("plant-higashidori", "東通原子力発電所", "東北電力・東京電力ホールディングス", "青森県", ["東通村"], 41.18810, 141.39030, "停止中",
     "東北電力1号機が停止中。東京電力1号機は建設中断中。両社の敷地を1立地点として扱う。"),
    ("plant-onagawa", "女川原子力発電所", "東北電力", "宮城県", ["女川町", "石巻市"], 38.40100, 141.49900, "稼働中",
     "2号機が2024年10月29日に再稼働。1号機は廃止措置中、3号機は停止中。敷地は女川町と石巻市にまたがる。"),
    ("plant-fukushima-daiichi", "福島第一原子力発電所", "東京電力ホールディングス", "福島県", ["大熊町", "双葉町"], 37.42300, 141.03300, "廃止措置中",
     "全6基が廃止措置中（2011年の事故炉を含む）。"),
    ("plant-fukushima-daini", "福島第二原子力発電所", "東京電力ホールディングス", "福島県", ["楢葉町", "富岡町"], 37.31700, 141.02500, "廃止措置中",
     "全4基の廃止が2019年に決定し、廃止措置中。"),
    ("plant-kashiwazaki-kariwa", "柏崎刈羽原子力発電所", "東京電力ホールディングス", "新潟県", ["柏崎市", "刈羽村"], 37.42800, 138.59600, "稼働中",
     "6号機が2026年1月19日に再稼働（制御棒警報による停止を経て同年2月9日に再起動）。他の基は停止中。"),
    ("plant-tokai", "東海発電所", "日本原子力発電", "茨城県", ["東海村"], 36.46600, 140.60700, "廃止措置中",
     "日本初の商業炉（ガス冷却炉）。1998年に営業運転を終了し廃止措置中。東海第二発電所と隣接する。"),
    ("plant-tokai-daini", "東海第二発電所", "日本原子力発電", "茨城県", ["東海村"], 36.46400, 140.60600, "停止中",
     "新規制基準の設置変更許可済み。安全対策工事のため停止中。東海発電所と隣接する。"),
    ("plant-hamaoka", "浜岡原子力発電所", "中部電力", "静岡県", ["御前崎市"], 34.62300, 138.14200, "停止中",
     "3〜5号機が停止中（新規制基準審査・対策工事）。1・2号機は廃止措置中。"),
    ("plant-shika", "志賀原子力発電所", "北陸電力", "石川県", ["志賀町"], 37.06100, 136.72600, "停止中",
     "全2基停止中。2号機は新規制基準審査中。"),
    ("plant-tsuruga", "敦賀発電所", "日本原子力発電", "福井県", ["敦賀市"], 35.75200, 136.02100, "停止中",
     "2号機が停止中。1号機は廃止措置中。"),
    ("plant-fugen", "新型転換炉原型炉ふげん", "日本原子力研究開発機構", "福井県", ["敦賀市"], 35.75400, 136.01600, "廃止措置中",
     "原型炉（ATR）。2003年に運転を終了し廃止措置中。敦賀発電所に隣接する。"),
    ("plant-monju", "高速増殖原型炉もんじゅ", "日本原子力研究開発機構", "福井県", ["敦賀市"], 35.74000, 135.98800, "廃止措置中",
     "原型炉（高速増殖炉）。廃止措置中。"),
    ("plant-mihama", "美浜発電所", "関西電力", "福井県", ["美浜町"], 35.70300, 135.96300, "稼働中",
     "3号機が稼働中。1・2号機は廃止措置中。"),
    ("plant-ohi", "大飯発電所", "関西電力", "福井県", ["おおい町"], 35.54100, 135.65200, "稼働中",
     "3・4号機が稼働中。1・2号機は廃止措置中。"),
    ("plant-takahama", "高浜発電所", "関西電力", "福井県", ["高浜町"], 35.52100, 135.50400, "稼働中",
     "1〜4号機が新規制基準で再稼働済み（定期検査等により一時的に停止する場合がある）。"),
    ("plant-shimane", "島根原子力発電所", "中国電力", "島根県", ["松江市"], 35.53800, 133.01300, "稼働中",
     "2号機が2024年12月7日に再稼働。1号機は廃止措置中、3号機は建設中。"),
    ("plant-ikata", "伊方発電所", "四国電力", "愛媛県", ["伊方町"], 33.49100, 132.31100, "稼働中",
     "3号機が稼働中。1・2号機は廃止措置中。"),
    ("plant-genkai", "玄海原子力発電所", "九州電力", "佐賀県", ["玄海町"], 33.51500, 129.83700, "稼働中",
     "3・4号機が稼働中。1・2号機は廃止措置中。"),
    ("plant-sendai", "川内原子力発電所", "九州電力", "鹿児島県", ["薩摩川内市"], 31.83400, 130.19000, "稼働中",
     "1・2号機が稼働中。"),
]

NORTHERN6 = [
    ("016951", "色丹村"), ("016969", "泊村"), ("016977", "留夜別村"),
    ("016985", "留別村"), ("016993", "紗那村"), ("017001", "蘂取村"),
]


def haversine_m(lat1, lng1, lat2, lng2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_R_M * math.asin(math.sqrt(a))


def destination(lat, lng, bearing_deg, dist_m):
    """球面上の到達点（地図の同心円描画用）。"""
    d = dist_m / EARTH_R_M
    b = math.radians(bearing_deg)
    p1 = math.radians(lat)
    l1 = math.radians(lng)
    p2 = math.asin(math.sin(p1) * math.cos(d) + math.cos(p1) * math.sin(d) * math.cos(b))
    l2 = l1 + math.atan2(math.sin(b) * math.sin(d) * math.cos(p1),
                         math.cos(d) - math.sin(p1) * math.sin(p2))
    return math.degrees(p2), math.degrees(l2)


def load_halls(p05_dir):
    """P05-22 GeoJSON から役場・庁舎（分類コード1と2）を (5桁コード, 名称) で索引化する。"""
    by_code = {}
    by_name = {}
    for path in sorted(Path(p05_dir).glob("*/*.geojson")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for ft in data.get("features", []):
            props = ft.get("properties") or {}
            if str(props.get("P05_002")) not in ("1", "2"):
                continue
            coords = (ft.get("geometry") or {}).get("coordinates")
            if not coords:
                continue
            rec = {
                "code5": str(props.get("P05_001")),
                "facility_class": str(props.get("P05_002")),
                "name": (props.get("P05_003") or "").strip(),
                "address": (props.get("P05_004") or "").strip(),
                "lng": float(coords[0]),
                "lat": float(coords[1]),
            }
            by_code.setdefault(rec["code5"], []).append(rec)
            by_name.setdefault(rec["name"], []).append(rec)
    return by_code, by_name


# P05-22 で本庁が分類コード2（庁舎）として記録され、自動判定できない自治体の例外指定。
# いずれも P05 の所在地住所と、各自治体の本庁所在地として知られる庁舎を照合して指定した。
HALL_OVERRIDES = {
    "012041": "総合庁舎",                # 旭川市（6条通9、市役所所在地）
    "015598": "湧別庁舎",                # 湧別町（栄町112-1）
    "016101": "静内庁舎",                # 新ひだか町（静内御幸町3-2-50、旧静内町役場）
    "052116": "潟上市役所天王出張所",    # 潟上市（天王字上江川47-441、市役所所在地）
    "052159": "仙北市役所角館庁舎",      # 仙北市（角館町中菅沢81-8）
    "092151": "烏山庁舎",                # 那須烏山市（中央1-1-1、市役所所在地）
    "232343": "北名古屋市役所東庁舎",    # 北名古屋市（熊之庄御榊60）
    "244724": "南伊勢町役場南勢庁舎",    # 南伊勢町（五ヶ所浦3057）
    "322067": "安来庁舎",                # 安来市（安来町878-2）
    "325058": "吉賀町役場六日市庁舎",    # 吉賀町（六日市750）
}


def pick_hall(mun, by_code, by_name):
    """自治体の本庁を選ぶ。戻り値: (hall or None, match_method)"""
    code6 = mun["municipality_code"]
    code5 = code6[:5]
    name = mun["name"]
    expected = {f"{name}役所", f"{name}役場"}
    all_cands = by_code.get(code5, [])
    cands = [c for c in all_cands if c["facility_class"] == "1"]
    for c in cands:
        if c["name"] in expected:
            return c, "code_and_name"
    for nm in expected:
        for c in by_name.get(nm, []):
            if c["facility_class"] == "1":
                return c, "name_only"  # 役場が他自治体に立地するケース（例: 竹富町役場は石垣市内）
    for c in all_cands:
        if c["facility_class"] == "2" and c["name"] in expected:
            return c, "class2_name"  # 例: 筑北村役場は分類2で記録されている
    override = HALL_OVERRIDES.get(code6)
    if override:
        for c in all_cands:
            if c["name"] == override:
                return c, "override_verified"
    named = [c for c in cands if name in c["name"] and ("役所" in c["name"] or "役場" in c["name"])]
    if len(named) == 1:
        return named[0], "code_and_partial_name"
    if len(cands) == 1:
        return cands[0], "code_only_single"
    if cands:
        return cands[0], "code_only_first_unverified"
    return None, "not_found"


def douglas_peucker(points, tol):
    if len(points) < 3:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        i0, i1 = stack.pop()
        ax, ay = points[i0]
        bx, by = points[i1]
        dx, dy = bx - ax, by - ay
        denom = math.hypot(dx, dy) or 1e-12
        dmax, idx = 0.0, -1
        for i in range(i0 + 1, i1):
            px, py = points[i]
            d = abs(dy * px - dx * py + bx * ay - by * ax) / denom
            if d > dmax:
                dmax, idx = d, i
        if dmax > tol and idx > 0:
            keep[idx] = True
            stack.append((i0, idx))
            stack.append((idx, i1))
    return [p for p, k in zip(points, keep) if k]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p05-dir", required=True)
    ap.add_argument("--japan-geojson", required=True)
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = Path(args.root)

    municipalities = [json.loads(l) for l in (root / "data/municipalities.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    by_name_mun = {}
    for m in municipalities:
        by_name_mun.setdefault((m["prefecture"], m["name"]), m)

    # --- 発電所マスター ---
    plants = []
    host_codes = {}  # plant_id -> [municipality_code]
    for pid, name, operator, pref, hosts, lat, lng, status, notes in PLANTS:
        codes = []
        for h in hosts:
            m = by_name_mun.get((pref, h))
            if m is None:
                raise SystemExit(f"Host municipality not found: {pref} {h}")
            codes.append(m["municipality_code"])
        host_codes[pid] = codes
        plants.append({
            "plant_id": pid,
            "name": name,
            "operator": operator,
            "prefecture": pref,
            "host_municipalities": hosts,
            "host_municipality_codes": codes,
            "latitude": lat,
            "longitude": lng,
            "status": status,
            "status_as_of": AS_OF,
            "coordinate_note": "立地点の代表点（公開されている発電所座標）。敷地は広いため、距離計算では代表点との距離であることに留意。",
            "source_ids": ["src-wikipedia-nuclear-plants-jp", "src-nra-facilities"],
            "notes": notes,
        })
    host_code_set = {c for codes in host_codes.values() for c in codes}

    # --- 役場と距離 ---
    by_code, by_name = load_halls(args.p05_dir)
    records = []
    for mun in municipalities:
        hall, method = pick_hall(mun, by_code, by_name)
        rec = {
            "municipality_code": mun["municipality_code"],
            "name": mun["name"],
            "prefecture": mun["prefecture"],
            "hall": None,
            "nearest_plant_id": None,
            "nearest_plant_name": None,
            "distance_m": None,
            "within_30km": None,
            "within_50km": None,
            "is_host_municipality": mun["municipality_code"] in host_code_set,
            "nuclear_disaster_plan": {
                "obligation": None,
                "basis": None,
                "department_name": None,
                "department_status": "要確認",
            },
            "source_ids": ["src-soumu-code", "src-mlit-ksj-p05-2022", "src-wikipedia-nuclear-plants-jp"],
            "as_of_date": AS_OF,
            "notes": None,
        }
        if hall is not None:
            rec["hall"] = {
                "name": hall["name"],
                "address": hall["address"],
                "latitude": round(hall["lat"], 6),
                "longitude": round(hall["lng"], 6),
                "match_method": method,
                "source_id": "src-mlit-ksj-p05-2022",
            }
            best = None
            for p in plants:
                d = haversine_m(hall["lat"], hall["lng"], p["latitude"], p["longitude"])
                if best is None or d < best[0]:
                    best = (d, p)
            d, p = best
            rec["nearest_plant_id"] = p["plant_id"]
            rec["nearest_plant_name"] = p["name"]
            rec["distance_m"] = int(round(d))
            rec["within_30km"] = d <= 30_000
            rec["within_50km"] = d <= 50_000
            if rec["is_host_municipality"]:
                rec["nuclear_disaster_plan"]["obligation"] = "あり"
                rec["nuclear_disaster_plan"]["basis"] = "原子力発電所の立地自治体。原子力災害対策特別措置法に基づく地域防災計画（原子力災害対策編）の策定対象。"
            elif rec["within_30km"]:
                rec["nuclear_disaster_plan"]["obligation"] = "あり（目安）"
                rec["nuclear_disaster_plan"]["basis"] = "役場が最寄り発電所から30km圏内（UPZの目安）に位置する。公式の原子力災害対策重点区域は自治体区域と円の重なりで定まるため、実際の指定状況は内閣府・各自治体の地域防災計画で要確認。"
            else:
                rec["nuclear_disaster_plan"]["obligation"] = "なし（役場距離基準）"
                rec["nuclear_disaster_plan"]["basis"] = "役場が最寄り発電所から30km圏外。区域の一部が重点区域にかかる自治体は本データでは判定できない。"
            if method in ("code_only_first_unverified",):
                rec["notes"] = "役場の同定が候補の先頭採用であり未検証。距離は参考値。"
        else:
            rec["notes"] = "P05-22 に本庁レコードが同定できず、距離は未算出。"
        records.append(rec)

    # 北方領土6村（役場が実効支配地域内にないため距離は算出しない）
    for code, name in NORTHERN6:
        records.append({
            "municipality_code": code,
            "name": name,
            "prefecture": "北海道",
            "hall": None,
            "nearest_plant_id": None,
            "nearest_plant_name": None,
            "distance_m": None,
            "within_30km": None,
            "within_50km": None,
            "is_host_municipality": False,
            "nuclear_disaster_plan": {
                "obligation": None,
                "basis": None,
                "department_name": None,
                "department_status": "要確認",
            },
            "source_ids": ["src-soumu-code"],
            "as_of_date": AS_OF,
            "notes": "北方領土の村。役場所在地が実効支配地域内にないため距離は算出しない。data/municipalities.jsonl の母集団（1,741団体）には含まれない。",
        })
    records.sort(key=lambda r: r["municipality_code"])

    with (root / "data/nuclear_plants.jsonl").open("w", encoding="utf-8") as f:
        for p in plants:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    with (root / "data/nuclear_distances.jsonl").open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # --- 地図 ---
    svg, html = build_map(args.japan_geojson, plants, records)
    (root / "visualizations/nuclear-map.svg").write_text(svg, encoding="utf-8")
    (root / "visualizations/nuclear-map.html").write_text(html, encoding="utf-8")

    n = [r for r in records if r["distance_m"] is not None]
    w30 = sum(1 for r in n if r["within_30km"])
    w50 = sum(1 for r in n if r["within_50km"])
    print(f"plants: {len(plants)}")
    print(f"municipalities with distance: {len(n)} / {len(records)}")
    print(f"within 30km: {w30}  within 50km: {w50}  ({w50 / len(n) * 100:.1f}%)")
    halls_missing = [r["name"] for r in records if r["hall"] is None and r["municipality_code"] not in dict(NORTHERN6)]
    print("hall not found:", halls_missing)


def build_map(japan_geojson_path, plants, records):
    japan = json.loads(Path(japan_geojson_path).read_text(encoding="utf-8"))
    LNG0, LNG1, LAT0, LAT1 = 128.5, 146.6, 30.8, 46.1
    KX = math.cos(math.radians(37.5))  # 緯度補正（経度方向の縮み）
    W = 1100
    sx = W / ((LNG1 - LNG0) * KX)
    H = (LAT1 - LAT0) * sx

    def proj(lat, lng):
        return ((lng - LNG0) * KX * sx, (LAT1 - lat) * sx)

    def ring_path(coords, tol=0.012):
        pts = [proj(lat, lng) for lng, lat in coords]
        if len(pts) > 1 and pts[0] == pts[-1]:
            pts = pts[:-1]  # 閉じたリングの重複点を落とす（DP の退化防止）
        pts = douglas_peucker(pts, tol * sx)
        if len(pts) < 3:
            return ""
        return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"

    land = []
    for ft in japan["features"]:
        geom = ft["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for poly in polys:
            for ring in poly:
                xs = [c[0] for c in ring]
                ys = [c[1] for c in ring]
                if max(xs) - min(xs) < 0.03 and max(ys) - min(ys) < 0.03:
                    continue
                d = ring_path(ring)
                if d:
                    land.append(d)

    def circle_path(lat, lng, dist_m, step=6):
        pts = []
        for b in range(0, 360, step):
            la, ln = destination(lat, lng, b, dist_m)
            pts.append(proj(la, ln))
        return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"

    # 近接する発電所はラベルをまとめる（福井クラスター対策）
    clusters = []
    for p in plants:
        placed = False
        for c in clusters:
            if haversine_m(p["latitude"], p["longitude"], c[0]["latitude"], c[0]["longitude"]) < 6000:
                c.append(p)
                placed = True
                break
        if not placed:
            clusters.append([p])

    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" font-family="sans-serif">')
    parts.append(f'<rect width="{W:.0f}" height="{H:.0f}" fill="#eef4f8"/>')
    parts.append(f'<path d="{"".join(land)}" fill="#e6efdf" stroke="#9db38f" stroke-width="0.7"/>')
    for p in plants:
        parts.append(f'<path d="{circle_path(p["latitude"], p["longitude"], 50000)}" fill="rgba(216,64,32,0.10)" stroke="rgba(216,64,32,0.55)" stroke-width="1"/>')
    for p in plants:
        parts.append(f'<path d="{circle_path(p["latitude"], p["longitude"], 30000)}" fill="none" stroke="rgba(216,64,32,0.8)" stroke-width="1" stroke-dasharray="4,3"/>')
    for r in records:
        if r["hall"] is None:
            continue
        x, y = proj(r["hall"]["latitude"], r["hall"]["longitude"])
        if r["is_host_municipality"]:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#a00" stroke="#fff" stroke-width="0.8"/>')
        elif r["within_50km"]:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="#d84020"/>')
        else:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="#2e8b57"/>')
    for c in clusters:
        lat = sum(p["latitude"] for p in c) / len(c)
        lng = sum(p["longitude"] for p in c) / len(c)
        x, y = proj(lat, lng)
        short = {"新型転換炉原型炉ふげん": "ふげん", "高速増殖原型炉もんじゅ": "もんじゅ"}
        label = "・".join(short.get(p["name"], p["name"].replace("原子力発電所", "").replace("発電所", "")) for p in c)
        parts.append(f'<rect x="{x - 3:.1f}" y="{y - 3:.1f}" width="6" height="6" fill="#111"/>')
        parts.append(f'<text x="{x + 6:.1f}" y="{y + 3:.1f}" font-size="10.5" fill="#111">{label}</text>')
    parts.append(f'<text x="18" y="30" font-size="19" fill="#111">原発と自治体 ― 50km圏マップ（役場所在地基準）</text>')
    parts.append(f'<text x="18" y="50" font-size="11" fill="#333">赤い円: 発電所から50km ／ 破線: 30km（UPZの目安） ／ 点: 自治体の役場（緑=50km圏外、赤=50km圏内、濃赤=立地自治体）</text>')
    parts.append(f'<text x="18" y="{H - 14:.0f}" font-size="10" fill="#555">基準日 {AS_OF}。距離は役場本庁と発電所代表点の球面距離。方法と限界は visualizations/nuclear-map.md を参照。</text>')
    parts.append("</svg>")
    svg = "".join(parts)

    n = [r for r in records if r["distance_m"] is not None]
    w30 = sum(1 for r in n if r["within_30km"])
    w50 = sum(1 for r in n if r["within_50km"])
    rows = []
    for p in plants:
        near = [r for r in n if r["nearest_plant_id"] == p["plant_id"]]
        c30 = sum(1 for r in near if r["within_30km"])
        c50 = sum(1 for r in near if r["within_50km"])
        rows.append(f'<tr><td>{p["name"]}</td><td>{p["prefecture"]}</td><td>{p["status"]}</td><td>{c30}</td><td>{c50}</td></tr>')
    html = f"""<!DOCTYPE html>
<html lang="ja">
<head><meta charset="utf-8"><title>原発と自治体 ― 50km圏マップ</title>
<style>body{{font-family:sans-serif;margin:24px;color:#222}}table{{border-collapse:collapse}}td,th{{border:1px solid #bbb;padding:4px 10px;font-size:14px}}</style>
</head>
<body>
<h1>原発と自治体 ― 50km圏マップ</h1>
<p>対象自治体 {len(n)} 団体のうち、役場が最寄り発電所から <strong>30km圏内: {w30} 団体</strong>、
<strong>50km圏内: {w50} 団体（{w50 / len(n) * 100:.1f}%）</strong>。50km圏に入らない地域が「原発のない地域」として見える。</p>
{svg}
<h2>発電所ごとの最寄り自治体数（役場距離）</h2>
<table><tr><th>発電所</th><th>都道府県</th><th>状態</th><th>30km圏内</th><th>50km圏内</th></tr>
{''.join(rows)}
</table>
<p>方法・出典・限界は <code>visualizations/nuclear-map.md</code>、データは <code>data/nuclear_plants.jsonl</code> と
<code>data/nuclear_distances.jsonl</code> を参照。基準日 {AS_OF}。</p>
</body>
</html>
"""
    return svg, html


if __name__ == "__main__":
    main()
