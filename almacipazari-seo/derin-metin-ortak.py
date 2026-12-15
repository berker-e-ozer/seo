# Taslak ürünlerin derinleştirilmiş "Nasıl Hazırlanır / Nerede Kullanılır" metinleri için ortak yardımcılar (2026-11-30).
# Yapı aktif ürünlerden alındı: giriş paragrafı + 2-3 üretim alt başlığı; kullanımda giriş + 3-4 alt başlık + kapanış.
# Kural: organik, laboratuvar, sağlık/şifa yok. Harekete geçiren cümle serbest (kullanıcı kararı 2026-12-01). Bilinmeyen satıcıya özgü iddia yazılmaz.
import json, pathlib, importlib.util
d = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("m", d / "meta-alan-metinleri-build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

YASAK = ("organik", "laboratuvar", "sağlık", "şifa", "bağışıklık", "faydalı", "eşsiz", "!",
         "mucize", "tedavi", "iyi gelir", "detoks")

def kelime(lines):
    return sum(len(x.replace("**", "").split()) for x in lines if not x.startswith("#"))

def urun(ad, prod, use):
    """prod: [giriş, '### b', p, ...]; use: [giriş, '### b', p, ..., kapanış]"""
    P = [f"## {ad} Nasıl Hazırlanır?"] + prod
    U = [f"## {ad} Nerede Kullanılır?"] + use
    for x in P + U:
        for w in YASAK:
            assert w not in x.lower(), (ad, w, x)
    uyari = []
    if kelime(prod) < 50: uyari.append(f"üretim kısa {kelime(prod)}")
    if kelime(use) < 50: uyari.append(f"kullanım kısa {kelime(use)}")
    if sum(1 for x in use if x.startswith("### ")) < 3: uyari.append("kullanım alt başlık < 3")
    return dict(ad=ad, production=m.rt(P), usage=m.rt(U), _p=P, _u=U, pw=kelime(prod), uw=kelime(use), uyari=uyari)
