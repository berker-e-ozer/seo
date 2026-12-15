# Yer Fıstığı Kavrulmuş XL (9327276130604) besin değeri, 2026-11-30.
# USDA kavrulmuş yer fıstığı (yenen iç kısım, 100 g). Sodyum seçeneğe göre değişir:
# tuzsuzda ~6 mg; tuzlu seçenekte 100 g'da ~1-2 g tuz (kullanıcı) = ~400-800 mg sodyum.
# Eski değer yedek-mukerrer-2-2026-11-30.json içinde.
import json, pathlib, importlib.util, sys
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("m", d / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
g = lambda v, base: f"%{round(v / base * 100)}"
rows = [("Enerji", "585 kcal"), ("Toplam Yağ", f"49.7 g — {g(49.7, 70)}"), ("Doymuş Yağ", f"6.9 g — {g(6.9, 20)}"),
        ("Trans Yağ", "0 g"), ("Kolesterol", "0 mg — %0"),
        ("Sodyum", "tuzsuzda 6 mg; tuzlu seçenekte yaklaşık 400-800 mg (100 g'da 1-2 g tuz)"),
        ("Toplam Karbonhidrat", f"21.5 g — {g(21.5, 275)}"), ("Lif", f"8.0 g — {g(8.0, 28)}"),
        ("Toplam Şeker", "4.2 g"), ("Protein", "23.7 g")]
val = m.besin(rows)
out = [{"ownerId": "gid://shopify/Product/9327276130604", "namespace": "custom", "key": "nutritional_info", "type": "rich_text_field", "value": val}]
pathlib.Path(sys.argv[1]).write_text(json.dumps({"m": out}, ensure_ascii=True), encoding="utf-8")
print("ok")
