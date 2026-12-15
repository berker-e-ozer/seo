# taslak-metinler-2026-11-27.json'u Shopify yüklerine çevirir (2026-11-27).
# Girdi: argv[1] = görsel listesi içeren GraphQL çıktısı, argv[2] = çıktı klasörü (scratchpad).
import json, sys, pathlib
d = pathlib.Path(__file__).parent
U = json.load(open(d / "taslak-metinler-2026-11-27.json", encoding="utf-8"))
G = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["products"]["nodes"]
OUT = pathlib.Path(sys.argv[2])
MEDIA = {n["id"]: [m["id"] for m in n["media"]["nodes"]] for n in G}

def write(name, q, v):
    (OUT / name).write_text(json.dumps({"q": q, "v": v}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

# 1) productUpdate: 8'erli partiler
for k in range(0, len(U), 31):
    ch = U[k:k + 31]; v = {}
    for j, u in enumerate(ch):
        inp = {"id": u["id"], "title": u["title"], "descriptionHtml": u["html"], "seo": {"title": u["seo_title"], "description": u["meta"]}}
        if u["new_handle"]:
            inp.update(handle=u["new_handle"], redirectNewHandle=True)
        v[f"p{j}"] = inp
    q = "mutation(" + ",".join(f"$p{j}:ProductUpdateInput!" for j in range(len(ch))) + "){" + \
        " ".join(f"u{j}:productUpdate(product:$p{j}){{product{{handle title}} userErrors{{field message}}}}" for j in range(len(ch))) + "}"
    write(f"a_prod_{k // 31}.json", q, v)

# 2) Görsel alt metinleri (ürün başına aynı alt + sıra)
files = []
for u in U:
    ids = MEDIA.get(u["id"], [])
    for i, mid in enumerate(ids):
        files.append({"id": mid, "alt": u["alt"] if i == 0 else f"{u['alt']} {i + 1}"})
write("a_alt.json", "mutation($f:[FileUpdateInput!]!){fileUpdate(files:$f){userErrors{field message code}}}", {"f": files})

# 3) Bölüm metinleri ve besin değeri
mf = []
for u in U:
    mf.append({"ownerId": u["id"], "namespace": "custom", "key": "production", "type": "rich_text_field", "value": u["production"]})
    mf.append({"ownerId": u["id"], "namespace": "custom", "key": "usage", "type": "rich_text_field", "value": u["usage"]})
    if u["nutrition"]:
        mf.append({"ownerId": u["id"], "namespace": "custom", "key": "nutritional_info", "type": "rich_text_field", "value": u["nutrition"]})
B = [mf[i:i + 25] for i in range(0, len(mf), 25)]
for k in range(0, len(B), 2):
    ch = B[k:k + 2]
    q = "mutation(" + ",".join(f"$m{j}:[MetafieldsSetInput!]!" for j in range(len(ch))) + "){" + \
        " ".join(f"s{j}:metafieldsSet(metafields:$m{j}){{userErrors{{field message code}}}}" for j in range(len(ch))) + "}"
    write(f"a_mf_{k // 2}.json", q, {f"m{j}": b for j, b in enumerate(ch)})
print("ürün", len(U), "görsel", len(files), "metafield", len(mf), "parti", len(B))
