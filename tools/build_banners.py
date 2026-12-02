"""Banners de lona do escritório (80 x 120 cm, proporção 2:3), no kit de marca 2026.
Gera banners/*.png (prévia, 1600x2400) e banners/*.pdf (vetorial, para a gráfica).
Uso: CHROMIUM=<caminho> python3 tools/build_banners.py
(requer Playwright e segno)"""
from playwright.sync_api import sync_playwright
from urllib.parse import quote
import os, base64, segno, math

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, OUT = f"{R}/assets", f"{R}/banners"
os.makedirs(OUT, exist_ok=True)
W, H = 1600, 2400
FONT = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">'

AZUL, ROSA, LIMA, BRANCO = "#010146", "#DB0063", "#B7FE00", "#FFFFFF"
ZAP = "551636620186"
FONE, SITE, INSTA = "(16) 3662-0186", "mangosassessoria.com.br", "@mangosoficial"
END = "Rua Major Antônio Cândido, 170 · Centro · Batatais/SP"


def b64(p, mime="image/png"):
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()


def qr(msg, cor):
    q = segno.make(f"https://wa.me/{ZAP}?text={quote(msg)}", error="m", micro=False)
    return q.svg_inline(scale=1, dark=cor, light=None, border=0, omitsize=True)


# ---- ícones (traço, 24x24) ----
IC = {
    "maleta": '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3 13h18"/>',
    "pessoa": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.6 3.1-6 7-6s7 2.4 7 6"/>',
    "calendario": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/><circle cx="12" cy="15" r="1.6"/>',
    "casa": '<path d="M4 11 12 4l8 7v8.5a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/>',
    "escudo": '<path d="M12 3.5 19 6v5.5c0 4.3-2.9 7.6-7 9-4.1-1.4-7-4.7-7-9V6z"/><path d="m9 12 2.2 2.2L15.2 10"/>',
    "predio": '<rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M9 8h2M13 8h2M9 12h2M13 12h2M10 20.5v-4h4v4"/>',
    "etiqueta": '<path d="M3.5 12.2V4.5a1 1 0 0 1 1-1h7.7a1 1 0 0 1 .7.3l7.3 7.3a1 1 0 0 1 0 1.4l-7.7 7.7a1 1 0 0 1-1.4 0L3.8 12.9a1 1 0 0 1-.3-.7z"/><circle cx="8.3" cy="8.3" r="1.4"/>',
    "telas": '<rect x="2.5" y="5" width="14" height="10" rx="1.8"/><path d="M6.5 19h6M9.5 15v4"/><rect x="17.5" y="9" width="4" height="9" rx="1.2"/>',
    "raio": '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
}


def ic(nome, cor, sw=1.8):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round">{IC[nome]}</svg>')


def ring(cx, cy, d, cor, op, dashed=False, bw=3, dot=None):
    st = "dashed" if dashed else "solid"
    h = (f'<div style="position:absolute;left:{cx-d/2:.0f}px;top:{cy-d/2:.0f}px;width:{d:.0f}px;height:{d:.0f}px;'
         f'border-radius:50%;border:{bw}px {st} {cor};opacity:{op}"></div>')
    if dot:
        ang, c, dd = dot
        x = cx + d/2*math.cos(math.radians(ang)); y = cy + d/2*math.sin(math.radians(ang))
        h += f'<div style="position:absolute;left:{x-dd/2:.0f}px;top:{y-dd/2:.0f}px;width:{dd}px;height:{dd}px;border-radius:50%;background:{c}"></div>'
    return h


def aneis(tema):
    """círculos finos em marca d'água (permitidos no kit), nos cantos livres da peça"""
    if tema == "claro":
        base, acc, dot2 = AZUL, ROSA, ROSA
        o = ring(W*0.92, H*0.12, 760, base, .07, bw=4) + ring(W*0.92, H*0.12, 1150, base, .05, bw=4)
        o += ring(W*0.92, H*0.12, 920, acc, .40, True, 4, dot=(120, acc, 34))
        o += ring(W*0.02, H*0.62, 620, base, .06, bw=4) + ring(W*0.02, H*0.62, 980, base, .04, bw=4)
        return o
    base = BRANCO
    acc = LIMA if tema == "azul" else LIMA
    pont = ROSA if tema == "azul" else LIMA
    o = ""
    cx, cy = W*0.95, H*0.20
    for d, op in ((820, .10), (1240, .07), (1700, .05)):
        o += ring(cx, cy, d, base, op, bw=4)
    o += ring(cx, cy, 1030, acc, .45, True, 4, dot=(-62, pont, 38))
    cx, cy = W*0.02, H*0.60
    for d, op in ((640, .09), (1020, .06)):
        o += ring(cx, cy, d, base, op, bw=4)
    o += ring(cx, cy, 830, acc, .30, True, 4)
    return o


CSS = """
*{margin:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx}
body{font-family:Montserrat,sans-serif;position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.a{position:absolute;inset:0;overflow:hidden}
.c{position:absolute;left:0;top:0;width:%(W)spx;height:%(H)spx;padding:130px 130px 100px;display:flex;flex-direction:column;z-index:2}
.logo{height:auto;display:block}
.faixa{position:absolute;left:0;right:0;top:0;height:14px;z-index:5;background:linear-gradient(90deg,#db0063,#ff6b35 25%%,#ffbe00 50%%,#b7fe00 75%%,#010146)}
.tag{display:inline-flex;align-items:center;gap:22px;align-self:flex-start;font-weight:800;font-size:46px;letter-spacing:.06em;padding:26px 50px;border-radius:100px}
.tag i{width:20px;height:20px;border-radius:50%%;background:currentColor;display:block}
h1{font-weight:800;letter-spacing:-.035em;line-height:1.02}
.sub{font-weight:700;line-height:1.3}
.cards{display:flex;gap:28px}
.card{flex:1;border-radius:40px;padding:34px 32px 32px;display:flex;flex-direction:column;gap:18px;font-weight:700;font-size:38px;line-height:1.2}
.card svg{width:76px;height:76px;flex:none}
.cta{border-radius:56px;display:flex;align-items:center;gap:56px;padding:44px 56px}
.cta .t{flex:1}
.cta .k{font-weight:700;font-size:42px;line-height:1.2}
.cta .n{font-weight:800;font-size:100px;letter-spacing:-.03em;line-height:1.05;margin-top:10px;white-space:nowrap}
.cta .z{font-weight:700;font-size:38px;margin-top:14px;opacity:.95}
.qr{width:270px;height:270px;border-radius:32px;background:#fff;padding:26px;flex:none;display:flex;flex-direction:column;align-items:center;gap:0}
.qr svg{width:100%%;height:100%%;display:block}
.qrl{font-weight:700;font-size:28px;text-align:center;margin-top:12px;line-height:1.2}
.rod{display:flex;flex-direction:column;gap:14px;font-size:34px;font-weight:600}
.rod .s{font-weight:800;font-size:46px;letter-spacing:-.01em}
.rod .l{font-weight:400;font-size:27px;line-height:1.4;opacity:.8}
""" % dict(W=W, H=H)


def pagina(corpo, bg, aneis_html):
    return (f'<html><head><meta charset="utf-8">{FONT}<style>{CSS}body{{background:{bg}}}</style></head><body>'
            f'<div class="a">{aneis_html}</div><div class="faixa"></div>{corpo}</body></html>')


def hero(tag, l1, l2, sub, legal, msg, tema):
    """banner de produto em destaque. tema: azul (fundo #010146) ou rosa (fundo #DB0063)"""
    if tema == "azul":
        bg, tx, dest, tagbg, tagtx = AZUL, BRANCO, LIMA, LIMA, AZUL
        logo = "mangos-assinatura-assessoria-financeira-e-seguros-branco-2000.png"
        card_bg, card_tx, card_ic = "#15153D", BRANCO, LIMA
        cta_bg, cta_tx, qr_cor = ROSA, BRANCO, AZUL
    else:
        bg, tx, dest, tagbg, tagtx = ROSA, BRANCO, LIMA, AZUL, BRANCO
        logo = "mangos-assinatura-assessoria-financeira-e-seguros-branco-2000.png"
        card_bg, card_tx, card_ic = BRANCO, AZUL, ROSA
        cta_bg, cta_tx, qr_cor = AZUL, BRANCO, AZUL
    cards = "".join(
        f'<div class="card" style="background:{card_bg};color:{card_tx}">{ic(i, card_ic)}<span>{t}</span></div>'
        for i, t in (("etiqueta", "Sem taxa para<br>liberar crédito"), ("telas", "Atendimento<br>digital e presencial"),
                     ("raio", "Resposta<br>rápida")))
    corpo = f"""<div class="c" style="color:{tx}">
  <img class="logo" src="{b64(f'{A}/logos/{logo}')}" style="width:900px">
  <div style="margin-top:90px"><span class="tag" style="background:{tagbg};color:{tagtx}"><i></i>{tag}</span></div>
  <h1 style="font-size:150px;margin-top:50px">{l1}<br><span style="color:{dest}">{l2}</span></h1>
  <p class="sub" style="font-size:50px;margin-top:44px;max-width:1340px">{sub}</p>
  <div style="flex:1"></div>
  <div class="cards" style="margin-top:40px">{cards}</div>
  <div class="cta" style="background:{cta_bg};color:{cta_tx};margin-top:36px">
    <div class="t"><div class="k">Fale com a gente no WhatsApp</div><div class="n">{FONE}</div>
    <div class="z">{SITE}</div></div>
    <div><div class="qr">{qr(msg, qr_cor)}</div><div class="qrl">Escaneie e<br>fale com a gente</div></div>
  </div>
  <div class="rod" style="margin-top:40px"><div class="s">você acredita, a gente realiza!</div>
    <div>{END} · {INSTA}</div><div class="l">{legal}</div></div>
</div>"""
    return pagina(corpo, bg, aneis(tema))


def portfolio():
    itens = [("maleta", "CONSIGNADO CLT", "Crédito do Trabalhador · carteira assinada", True),
             ("pessoa", "CONSIGNADO INSS", "Aposentados e pensionistas · servidores e órgãos federais", False),
             ("calendario", "SAQUE-ANIVERSÁRIO FGTS", "Antecipação do saque-aniversário", False),
             ("casa", "CONSÓRCIO", "Imóvel, veículo ou serviço", False),
             ("escudo", "SEGUROS", "Auto, vida, residência, empresa e mais", False)]
    linhas = ""
    for i, t, s, d in itens:
        bg, tt, st, ib, ic_c = (AZUL, BRANCO, "#E7E7F3", ROSA, BRANCO) if d else (BRANCO, AZUL, "#4D4D6E", "#F5F5F5", ROSA)
        borda = "" if d else "border:3px solid #E4E4EC;"
        linhas += (f'<div style="display:flex;align-items:center;gap:40px;background:{bg};{borda}border-radius:44px;padding:22px 48px;'
                   f'box-shadow:0 14px 34px rgba(1,1,70,.08)"><div style="width:118px;height:118px;border-radius:50%;background:{ib};'
                   f'display:flex;align-items:center;justify-content:center;flex:none"><div style="width:68px;height:68px">{ic(i, ic_c, 1.9)}</div></div>'
                   f'<div><div style="font-weight:800;font-size:58px;letter-spacing:-.02em;color:{tt};line-height:1.05">{t}</div>'
                   f'<div style="font-weight:600;font-size:32px;color:{st};margin-top:8px;line-height:1.25">{s}</div></div></div>')
    msg = "Olá! Vi o banner da Mangos e quero conhecer as soluções."
    corpo = f"""<div class="c" style="color:{AZUL}">
  <img class="logo" src="{b64(f'{A}/logos/mangos-assinatura-assessoria-financeira-e-seguros-azul-2000.png')}" style="width:900px">
  <h1 style="font-size:136px;margin-top:80px">você acredita,<br><span style="color:{ROSA}">a gente realiza!</span></h1>
  <div style="display:flex;flex-direction:column;gap:22px;margin-top:64px">{linhas}</div>
  <div style="flex:1;min-height:36px"></div>
  <div class="cta" style="background:{ROSA};color:{BRANCO}">
    <div class="t"><div class="k">Fale com a gente no WhatsApp</div><div class="n">{FONE}</div><div class="z">{SITE}</div></div>
    <div><div class="qr">{qr(msg, AZUL)}</div><div class="qrl">Escaneie e<br>fale com a gente</div></div>
  </div>
  <div class="rod" style="margin-top:40px;color:{AZUL}"><div>{END} · {INSTA}</div>
    <div class="l" style="color:#4D4D6E;opacity:1">Todo crédito sujeito a análise e aprovação da instituição financeira. Taxas, prazos e condições definidos pelos bancos e confirmados antes da contratação.</div></div>
</div>"""
    return pagina(corpo, "#F5F5F5", aneis("claro"))


PECAS = {
    "banner-1-consignado-clt": hero(
        "CONSIGNADO CLT", "Carteira assinada?", "Peça seu consignado.",
        "Crédito do Trabalhador: parcelas descontadas direto na folha.",
        "Sujeito a análise de crédito, margem consignável e regras da empresa e da instituição financeira. Taxas e condições definidas pelos bancos e confirmadas antes da contratação.",
        "Olá! Vi o banner da Mangos e quero saber mais sobre o consignado CLT.", "azul"),
    "banner-2-consignado-inss": hero(
        "CONSIGNADO INSS", "Recebe do INSS?", "Peça seu consignado.",
        "Aposentados e pensionistas: parcelas descontadas direto do benefício.",
        "Sujeito a análise de crédito, margem consignável e averbação. Taxas e condições definidas pelos bancos e confirmadas antes da contratação.",
        "Olá! Vi o banner da Mangos e quero saber mais sobre o consignado INSS.", "rosa"),
    "banner-3-portfolio": portfolio(),
}

if __name__ == "__main__" and not os.environ.get("WIND") and not os.environ.get("BANNER"):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for nome, html in PECAS.items():
            pg.set_content(html)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_function("document.fonts.status==='loaded'")
            pg.wait_for_timeout(600)
            pg.screenshot(path=f"{OUT}/{nome}.png")
            pg.pdf(path=f"{OUT}/{nome}.pdf", width=f"{W}px", height=f"{H}px", print_background=True, page_ranges="1")
            print("ok", nome)
        b.close()


# ======================= WINDBANNER (bandeira de vento) =======================
# Faixa vertical 900x3360 (~1:3,7, ex.: 75 x 280 cm). Lida de longe e de passagem:
# poucas palavras, uma palavra gigante, telefone enorme, sem QR (não lê a metros de distância).
WW, WH = 900, 3360
WCSS = """*{margin:0;box-sizing:border-box}html,body{width:900px;height:3360px}
body{font-family:Montserrat,sans-serif;position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.a{position:absolute;inset:0;overflow:hidden}
.c{position:absolute;inset:0;padding:120px 80px 110px 110px;display:flex;flex-direction:column;z-index:2}
h1,.g{font-weight:800;letter-spacing:-.04em;line-height:.95}
.li{display:flex;align-items:center;gap:34px;font-weight:700;font-size:60px;line-height:1.15}
.li svg{width:112px;height:112px;flex:none}
"""


def wind(palavra, fsz, cima, baixo, tema, hs=124):
    if tema == "azul":
        bg, tx, dest, caixa, caixa_tx, ic_c = AZUL, BRANCO, LIMA, ROSA, BRANCO, LIMA
    else:
        bg, tx, dest, caixa, caixa_tx, ic_c = ROSA, BRANCO, LIMA, AZUL, BRANCO, LIMA
    logo = b64(f"{A}/logos/mangos-assinatura-assessoria-financeira-e-seguros-branco-2000.png")
    lis = "".join(f'<div class="li">{ic(i, ic_c)}<span>{t}</span></div>' for i, t in
                  (("etiqueta", "Sem taxa para<br>liberar crédito"), ("telas", "Atendimento<br>digital e presencial"),
                   ("raio", "Resposta rápida")))
    a = ""
    for d, op in ((900, .10), (1400, .07), (1900, .05)):
        a += ring(WW*0.98, WH*0.30, d, BRANCO, op, bw=5)
    a += ring(WW*0.98, WH*0.30, 1150, LIMA, .45, True, 5, dot=(-100, LIMA if tema == "rosa" else ROSA, 44))
    a += ring(WW*0.0, WH*0.72, 800, BRANCO, .09, bw=5)
    corpo = f"""<div class="c" style="color:{tx}">
  <img src="{b64(f'{A}/logos/mangos-assinatura-assessoria-financeira-e-seguros-branco-2000.png')}" style="width:700px;display:block">
  <div style="font-weight:800;font-size:104px;letter-spacing:-.02em;margin-top:190px;line-height:1">{cima}</div>
  <div class="g" style="font-size:{fsz}px;color:{dest};margin-top:10px">{palavra}</div>
  <h1 style="font-size:{hs}px;margin-top:56px;letter-spacing:-.03em;line-height:1.02">{baixo}</h1>
  <div style="display:flex;flex-direction:column;gap:64px;margin-top:190px">{lis}</div>
  <div style="flex:1"></div>
  <div style="background:{caixa};color:{caixa_tx};border-radius:64px;padding:60px 48px 56px">
    <div style="font-weight:800;font-size:76px;letter-spacing:-.02em;line-height:1.05">Entre e fale<br>com a gente!</div>
    <div style="display:flex;align-items:center;gap:22px;margin-top:34px;font-weight:600;font-size:38px">
      <svg viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg><span>WhatsApp e telefone</span></div>
    <div style="font-weight:800;font-size:82px;letter-spacing:-.04em;margin-top:14px;white-space:nowrap">{FONE}</div>
  </div>
  <div style="margin-top:56px;font-weight:800;font-size:44px;line-height:1.2;letter-spacing:-.01em">você acredita,<br>a gente realiza!</div>
  <div style="margin-top:22px;font-weight:600;font-size:32px;opacity:.85">{SITE}</div>
</div>"""
    return (f'<html><head><meta charset="utf-8">{FONT}<style>{WCSS}body{{background:{bg}}}</style></head><body>'
            f'<div class="a">{a}</div><div style="position:absolute;left:0;right:0;top:0;height:16px;z-index:5;'
            f'background:linear-gradient(90deg,#db0063,#ff6b35 25%,#ffbe00 50%,#b7fe00 75%,#010146)"></div>{corpo}</body></html>')


WIND = {
    "windbanner-1-consignado-clt": wind("CLT", 400, "Consignado", "Carteira<br>assinada?<br>Peça o seu.", "azul"),
    "windbanner-2-consignado-inss": wind("INSS", 300, "Consignado", "Aposentado?<br>Pensionista?<br>Peça o seu.", "rosa", hs=100),
}


def render_wind():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": WW, "height": WH}, device_scale_factor=1)
        for nome, html in WIND.items():
            pg.set_content(html); pg.evaluate("document.fonts.ready")
            pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(600)
            pg.screenshot(path=f"{OUT}/{nome}.png")
            pg.pdf(path=f"{OUT}/{nome}.pdf", width=f"{WW}px", height=f"{WH}px", print_background=True, page_ranges="1")
            print("ok", nome)
        b.close()


if __name__ == "__main__" and os.environ.get("WIND") == "1":
    render_wind()


# ============ WINDBANNER · conceitos com todos os produtos ============
PROD = [("maleta", "Consignado", "CLT", "Carteira assinada"),
        ("pessoa", "Consignado", "INSS", "Aposentados e pensionistas"),
        ("calendario", "Antecipação", "FGTS", "Saque-aniversário"),
        ("casa", "Consórcio", "", "Imóvel, veículo ou serviço"),
        ("escudo", "Seguros", "", "Auto, vida, residência, empresa")]
ALTCSS = WCSS.replace(".c{position:absolute;inset:0;padding:120px 80px 110px 110px", ".c{position:absolute;inset:0;padding:130px 80px 110px 110px")
FAIXA = ('<div style="position:absolute;left:0;right:0;top:0;height:16px;z-index:5;background:linear-gradient(90deg,'
         '#db0063,#ff6b35 25%,#ffbe00 50%,#b7fe00 75%,#010146)"></div>')


def _doc(bg, aneis_html, corpo):
    return (f'<html><head><meta charset="utf-8">{FONT}<style>{ALTCSS}body{{background:{bg}}}</style></head><body>'
            f'<div class="a">{aneis_html}</div>{FAIXA}{corpo}</body></html>')


def _logo(cor, w):
    return f"<img src='{b64(f'{A}/logos/mangos-assinatura-assessoria-financeira-e-seguros-{cor}-2000.png')}' style='width:{w}px;display:block'>"


def alt_minimalista():
    linhas = "".join(
        f'<div style="display:flex;align-items:center;gap:44px;padding:66px 0;border-top:3px solid #E4E4EC">'
        f'<i style="width:34px;height:34px;border-radius:50%;background:{ROSA};flex:none"></i>'
        f'<div><div style="font-weight:800;font-size:68px;letter-spacing:-.03em;line-height:1;color:{AZUL}">{n}{" "+c if c else ""}</div>'
        f'<div style="font-weight:600;font-size:36px;color:#4D4D6E;margin-top:12px">{s}</div></div></div>'
        for _, n, c, s in PROD)
    a = ring(WW*1.0, WH*0.10, 900, AZUL, .06, bw=5) + ring(WW*1.0, WH*0.10, 1300, AZUL, .04, bw=5)
    corpo = f"""<div class="c" style="color:{AZUL}">
  {_logo('azul', 680)}
  <div style="font-weight:800;font-size:118px;letter-spacing:-.04em;line-height:.98;margin-top:200px">você acredita,<br><span style="color:{ROSA}">a gente<br>realiza!</span></div>
  <div style="margin-top:150px;border-bottom:3px solid #E4E4EC">{linhas}</div>
  <div style="flex:1"></div>
  <div style="font-weight:600;font-size:40px;color:#4D4D6E">Fale com a gente</div>
  <div style="font-weight:800;font-size:92px;letter-spacing:-.04em;margin-top:6px;white-space:nowrap">{FONE}</div>
  <div style="font-weight:700;font-size:38px;color:{ROSA};margin-top:12px">{SITE}</div>
</div>"""
    return _doc(BRANCO, a, corpo)


def alt_profissional():
    linhas = "".join(
        f'<div style="display:flex;align-items:baseline;gap:36px;padding:74px 0;border-top:2px solid rgba(255,255,255,.2)">'
        f'<span style="font-weight:800;font-size:40px;color:{LIMA};width:70px;flex:none">0{i+1}</span>'
        f'<div><div style="font-weight:800;font-size:64px;letter-spacing:-.03em;line-height:1.02">{n}{" "+c if c else ""}</div>'
        f'<div style="font-weight:600;font-size:34px;color:#AEB0CF;margin-top:10px">{s}</div></div></div>'
        for i, (_, n, c, s) in enumerate(PROD))
    a = "".join(ring(WW*1.0, WH*0.16, d, BRANCO, op, bw=5) for d, op in ((800, .09), (1250, .06), (1700, .04)))
    a += ring(WW*1.0, WH*0.16, 1020, LIMA, .4, True, 5, dot=(-112, ROSA, 42))
    corpo = f"""<div class="c" style="color:{BRANCO}">
  {_logo('branco', 700)}
  <div style="font-weight:800;font-size:112px;letter-spacing:-.04em;line-height:1;margin-top:190px">Crédito,<br>seguros e<br><span style="color:{LIMA}">consórcio.</span></div>
  <div style="font-weight:600;font-size:44px;color:#E7E7F3;margin-top:44px;line-height:1.3">Atendimento digital e presencial.</div>
  <div style="margin-top:120px;border-bottom:2px solid rgba(255,255,255,.2)">{linhas}</div>
  <div style="flex:1"></div>
  <div style="background:{ROSA};border-radius:60px;padding:54px 48px 50px">
    <div style="font-weight:700;font-size:44px">Fale com a gente</div>
    <div style="font-weight:800;font-size:82px;letter-spacing:-.04em;margin-top:8px;white-space:nowrap">{FONE}</div>
    <div style="font-weight:600;font-size:36px;margin-top:10px">{SITE}</div>
  </div>
</div>"""
    return _doc(AZUL, a, corpo)


def alt_ludico():
    cores = [(BRANCO, AZUL, ROSA), (AZUL, BRANCO, LIMA), (LIMA, AZUL, ROSA), (BRANCO, AZUL, ROSA), (AZUL, BRANCO, LIMA)]
    d = 500
    pos = [40, 300, 40, 300, 60]   # deslocamento horizontal em zigue-zague (bolhas encostando)
    bolhas = ""
    top0 = 700
    for k, ((i, n, c, s), (bg, tx, ic_c)) in enumerate(zip(PROD, cores)):
        x = pos[k]; y = top0 + k*385
        titulo = n if not c else f"{n}<br>{c}"
        bolhas += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{bg};color:{tx};'
                   f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;'
                   f'box-shadow:0 20px 50px rgba(1,1,70,.22)"><div style="width:96px;height:96px">{ic(i, ic_c, 1.9)}</div>'
                   f'<div style="font-weight:800;font-size:50px;letter-spacing:-.03em;line-height:1.02">{titulo}</div>'
                   f'<div style="font-weight:600;font-size:26px;line-height:1.25;max-width:360px;opacity:.9">{s}</div></div>')
    a = (ring(WW*0.05, WH*0.14, 700, BRANCO, .14, bw=5) + ring(WW*0.05, WH*0.14, 1050, BRANCO, .09, bw=5)
         + ring(WW*0.95, WH*0.62, 900, BRANCO, .12, True, 5, dot=(200, LIMA, 44)))
    corpo = f"""<div class="c" style="color:{BRANCO}">
  {_logo('branco', 680)}
  <div style="font-weight:800;font-size:80px;letter-spacing:-.04em;line-height:1;margin-top:90px">você acredita,<br><span style="color:{LIMA}">a gente realiza!</span></div>
</div>
<div style="position:absolute;inset:0;z-index:3">{bolhas}</div>
<div class="c" style="z-index:4;justify-content:flex-end;color:{BRANCO};padding-bottom:100px">
  <div style="background:{AZUL};border-radius:60px;padding:50px 48px 46px">
    <div style="font-weight:800;font-size:54px;letter-spacing:-.02em;color:{LIMA}">Fale com a gente!</div>
    <div style="font-weight:800;font-size:82px;letter-spacing:-.04em;margin-top:8px;white-space:nowrap">{FONE}</div>
    <div style="font-weight:600;font-size:36px;margin-top:8px">{SITE}</div>
  </div>
</div>"""
    return _doc(ROSA, a, corpo)


WIND_ALT = {"windbanner-A-minimalista": alt_minimalista, "windbanner-B-profissional": alt_profissional,
            "windbanner-C-ludico": alt_ludico}
if __name__ == "__main__" and os.environ.get("WIND") == "alt":
    WIND = {k: f() for k, f in WIND_ALT.items()}
    render_wind()


# ============ BANNER 2:3 · conceitos com todos os produtos ============
LEGAL = ("Todo crédito sujeito a análise e aprovação da instituição financeira; seguros e consórcio, às regras das seguradoras e administradoras. "
         "Taxas, prazos e condições definidos pelas instituições e confirmados antes da contratação.")


def _cta(bg, tx, msg, qrcor, fone_fs=104):
    return (f'<div class="cta" style="background:{bg};color:{tx}"><div class="t"><div class="k">Fale com a gente no WhatsApp</div>'
            f'<div class="n" style="font-size:{fone_fs}px">{FONE}</div><div class="z">{SITE}</div></div>'
            f'<div><div class="qr">{qr(msg, qrcor)}</div><div class="qrl">Escaneie e<br>fale com a gente</div></div></div>')


def ban_minimalista():
    linhas = "".join(
        f'<div style="display:flex;align-items:center;gap:44px;padding:44px 0;border-top:3px solid #E4E4EC">'
        f'<i style="width:36px;height:36px;border-radius:50%;background:{ROSA};flex:none"></i>'
        f'<div style="font-weight:800;font-size:72px;letter-spacing:-.03em;color:{AZUL};line-height:1">{n}{" "+c if c else ""}</div>'
        f'<div style="flex:1"></div><div style="font-weight:600;font-size:36px;color:#4D4D6E;text-align:right;line-height:1.2">{s}</div></div>'
        for _, n, c, s in PROD)
    a = ring(W*1.0, H*0.08, 900, AZUL, .06, bw=4) + ring(W*1.0, H*0.08, 1300, AZUL, .04, bw=4)
    corpo = f"""<div class="c" style="color:{AZUL}">
  {_logo('azul', 900)}
  <div style="font-weight:800;font-size:150px;letter-spacing:-.04em;line-height:.98;margin-top:100px">você acredita,<br><span style="color:{ROSA}">a gente realiza!</span></div>
  <div style="margin-top:90px;border-bottom:3px solid #E4E4EC">{linhas}</div>
  <div style="flex:1"></div>
  {_cta(ROSA, BRANCO, "Olá! Vi o banner da Mangos e quero conhecer as soluções.", AZUL)}
  <div style="margin-top:36px;font-weight:600;font-size:30px;color:#4D4D6E">{END} · {INSTA}</div>
  <div style="margin-top:12px;font-size:24px;line-height:1.4;color:#4D4D6E">{LEGAL}</div>
</div>"""
    return pagina(corpo, BRANCO, a)


def ban_profissional():
    linhas = "".join(
        f'<div style="display:flex;align-items:baseline;gap:40px;padding:34px 0;border-top:2px solid rgba(255,255,255,.2)">'
        f'<span style="font-weight:800;font-size:44px;color:{LIMA};width:80px;flex:none">0{i+1}</span>'
        f'<div style="font-weight:800;font-size:68px;letter-spacing:-.03em;line-height:1">{n}{" "+c if c else ""}</div>'
        f'<div style="flex:1"></div><div style="font-weight:600;font-size:34px;color:#AEB0CF;text-align:right">{s}</div></div>'
        for i, (_, n, c, s) in enumerate(PROD))
    corpo = f"""<div class="c" style="color:{BRANCO}">
  {_logo('branco', 900)}
  <div style="font-weight:800;font-size:150px;letter-spacing:-.04em;line-height:1;margin-top:110px">Crédito, seguros<br><span style="color:{LIMA}">e consórcio.</span></div>
  <div style="font-weight:600;font-size:48px;color:#E7E7F3;margin-top:36px">Atendimento digital e presencial.</div>
  <div style="margin-top:80px;border-bottom:2px solid rgba(255,255,255,.2)">{linhas}</div>
  <div style="flex:1"></div>
  {_cta(ROSA, BRANCO, "Olá! Vi o banner da Mangos e quero conhecer as soluções.", AZUL)}
  <div style="margin-top:36px;font-weight:600;font-size:30px">{END} · {INSTA}</div>
  <div style="margin-top:12px;font-size:24px;line-height:1.4;opacity:.8">{LEGAL}</div>
</div>"""
    return pagina(corpo, AZUL, aneis("azul"))


def ban_ludico():
    cores = [(BRANCO, AZUL, ROSA), (AZUL, BRANCO, LIMA), (LIMA, AZUL, ROSA), (BRANCO, AZUL, ROSA), (AZUL, BRANCO, LIMA)]
    d = 500
    pos = [(150, 610), (950, 610), (550, 970), (150, 1330), (950, 1330)]
    b = ""
    for (i, n, c, s), (bg, tx, icc), (x, y) in zip(PROD, cores, pos):
        t = n if not c else f"{n}<br>{c}"
        b += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{bg};color:{tx};'
              f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:12px;'
              f'box-shadow:0 20px 50px rgba(1,1,70,.22)"><div style="width:92px;height:92px">{ic(i, icc, 1.9)}</div>'
              f'<div style="font-weight:800;font-size:50px;letter-spacing:-.03em;line-height:1.02">{t}</div>'
              f'<div style="font-weight:600;font-size:27px;line-height:1.25;max-width:370px;opacity:.9">{s}</div></div>')
    a = (ring(W*0.04, H*0.12, 800, BRANCO, .14, bw=4) + ring(W*0.04, H*0.12, 1200, BRANCO, .08, bw=4)
         + ring(W*0.97, H*0.55, 900, BRANCO, .12, True, 4, dot=(200, LIMA, 40)))
    corpo = f"""<div class="c" style="color:{BRANCO}">
  {_logo('branco', 900)}
  <div style="font-weight:800;font-size:100px;letter-spacing:-.04em;line-height:1;margin-top:50px">você acredita,<br><span style="color:{LIMA}">a gente realiza!</span></div>
</div>
<div style="position:absolute;inset:0;z-index:3">{b}</div>
<div class="c" style="z-index:4;justify-content:flex-end">
  <div style="background:{AZUL};color:{BRANCO};border-radius:56px;padding:40px 64px;display:flex;align-items:center;justify-content:space-between;gap:40px">
    <div><div style="font-weight:800;font-size:60px;letter-spacing:-.02em;color:{LIMA}">Fale com a gente!</div>
    <div style="font-weight:800;font-size:104px;letter-spacing:-.03em;line-height:1.05;white-space:nowrap">{FONE}</div>
    <div style="font-weight:600;font-size:36px">{SITE} · {INSTA}</div></div>
  </div>
  <div style="margin-top:22px;font-size:23px;line-height:1.4;opacity:.9">{LEGAL}</div>
</div>"""
    return pagina(corpo, ROSA, a)


BAN_ALT = {"banner-A-minimalista": ban_minimalista, "banner-B-profissional": ban_profissional, "banner-C-ludico": ban_ludico}
if __name__ == "__main__" and os.environ.get("BANNER") == "alt":
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for nome, f in BAN_ALT.items():
            pg.set_content(f()); pg.evaluate("document.fonts.ready")
            pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(600)
            pg.screenshot(path=f"{OUT}/{nome}.png")
            pg.pdf(path=f"{OUT}/{nome}.pdf", width=f"{W}px", height=f"{H}px", print_background=True, page_ranges="1")
            print("ok", nome)
        b.close()
