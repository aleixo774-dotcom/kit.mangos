"""Quadros A2 (42 x 59,4 cm) · coleção Grafite: minimalista, preto e cinza, com um único ponto rosa (o ponto final da logo).
Gera quadros/grafite/*.png (prévia) e *.pdf (vetorial). Uso: CHROMIUM=<caminho> python3 tools/build_quadros_grafite.py"""
from playwright.sync_api import sync_playwright
import os, base64, glob, math

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, OUT = f"{R}/assets", f"{R}/quadros/grafite"
os.makedirs(OUT, exist_ok=True)
W, H = 1600, 2263
FONT = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">'

# neutros do kit (preto = texto #1A1A1A, claro = #F5F5F5); cinzas por transparência, sem criar cor nova
T = {
    "grafite": dict(bg="#1A1A1A", tx="#FFFFFF", mute="rgba(255,255,255,.46)", soft="rgba(255,255,255,.66)", line="rgba(255,255,255,.16)", ring="#FFFFFF",
                    rop=.07, dot="#FF4593", logo="branco", card="rgba(255,255,255,.06)", step="rgba(255,255,255,.09)", stepon="#E4E4EC"),
    "claro": dict(bg="#F5F5F5", tx="#1A1A1A", mute="rgba(26,26,26,.52)", soft="rgba(26,26,26,.70)", line="#E4E4EC", ring="#1A1A1A",
                  rop=.06, dot="#DB0063", logo="azul", card="#FFFFFF", step="rgba(26,26,26,.07)", stepon="#1A1A1A"),
}


def b64(p):
    return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()


def logo(t, w=340):
    return f"<img src='{b64(f'{A}/logos/mangos-logo-{T[t]['logo']}-2000.png')}' style='width:{w}px;display:block'>"


def ring(cx, cy, d, cor, op, bw=3):
    return (f'<div style="position:absolute;left:{cx-d/2:.0f}px;top:{cy-d/2:.0f}px;width:{d:.0f}px;height:{d:.0f}px;'
            f'border-radius:50%;border:{bw}px solid {cor};opacity:{op}"></div>')


def aneis(t, cx=.98, cy=.10):
    k = T[t]
    return "".join(ring(W*cx, H*cy, d, k["ring"], k["rop"]) for d in (700, 1100, 1500, 1900))


def ponto(t, d=60):
    k = T[t]
    return f'<div style="position:absolute;right:140px;bottom:150px;width:{d}px;height:{d}px;border-radius:50%;background:{k["dot"]};z-index:3"></div>'


def inline_dot(t):
    return f'<span style="display:inline-block;width:.15em;height:.15em;border-radius:50%;background:{T[t]["dot"]};margin-left:.07em"></span>'


CSS = """*{margin:0;box-sizing:border-box}html,body{width:1600px;height:2263px}
body{font-family:Montserrat,sans-serif;position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.a{position:absolute;inset:0;overflow:hidden}
.c{position:absolute;inset:0;padding:150px 140px;display:flex;flex-direction:column;z-index:2}
.t{font-weight:800;letter-spacing:-.04em;line-height:1}
.p{font-weight:600;line-height:1.35}
"""


def doc(t, fundo, corpo, extra=""):
    return (f'<html><head><meta charset="utf-8">{FONT}<style>{CSS}body{{background:{T[t]["bg"]}}}</style></head><body>'
            f'<div class="a">{fundo}</div><div class="c" style="color:{T[t]["tx"]}">{logo(t)}{corpo}</div>{extra}</body></html>')


def linhas(t, itens, fs, fim=None):
    """itens: [(texto, 'tx'|'mute')]; fim='ponto' põe o ponto rosa depois da última palavra"""
    k = T[t]
    h = ""
    for i, (txt, tom) in enumerate(itens):
        cor = k["tx"] if tom == "tx" else k["mute"]
        d = inline_dot(t) if (fim == "ponto" and i == len(itens)-1) else ""
        h += f'<div style="color:{cor}">{txt}{d}</div>'
    return f'<div class="t" style="font-size:{fs}px">{h}</div>'


def cartaz(t, itens, fs, sub=None, fim=None, cantinho=True, cx=.98, cy=.10):
    k = T[t]
    sb = f'<div class="p" style="font-size:50px;color:{k["soft"]};margin-top:60px;max-width:1100px">{sub}</div>' if sub else ""
    corpo = f'<div style="flex:1"></div>{linhas(t, itens, fs, fim)}{sb}'
    return doc(t, aneis(t, cx, cy), corpo, ponto(t) if cantinho and fim != "ponto" else "")


def lista(t, titulo, itens, fs=130, numerar=True, cab=None, cx=.98, cy=.10, destaque_ultimo=False):
    k = T[t]
    rows = ""
    for i, it in enumerate(itens):
        nome, desc = (it if isinstance(it, tuple) else (it, None))
        n = f'<span style="font-weight:700;font-size:44px;color:{k["soft"]};width:90px;flex:none">0{i+1}</span>' if numerar else ""
        ds = f'<div class="p" style="font-size:42px;color:{k["soft"]};margin-top:12px">{desc}</div>' if desc else ""
        rows += (f'<div style="display:flex;align-items:baseline;gap:30px;padding:46px 0;border-top:3px solid {k["line"]}">{n}'
                 f'<div><div class="t" style="font-size:{fs}px">{nome}</div>{ds}</div></div>')
    cabh = (f'<div class="p" style="font-weight:700;font-size:44px;color:{k["soft"]};margin-top:120px">{cab}</div>' if cab else "")
    tit = f'<div style="margin-top:120px">{titulo}</div>' if titulo else ""
    corpo = f'{cabh}{tit}<div style="flex:1"></div><div style="border-bottom:3px solid {k["line"]}">{rows}</div>'
    return doc(t, aneis(t, cx, cy), corpo, ponto(t))


def xicara():
    k = T["grafite"]
    s = '#FFFFFF'
    svg = f"""<svg viewBox="0 0 400 400" width="860" height="860" style="position:absolute;left:370px;top:350px" fill="none" stroke="{s}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">
      <path d="M90 150h200v90a100 100 0 0 1-200 0z"/><path d="M290 175a46 46 0 0 1 0 92"/><path d="M55 359h270"/></svg>
      <svg viewBox="0 0 400 400" width="860" height="860" style="position:absolute;left:370px;top:350px">
      <circle cx="150" cy="104" r="14" fill="rgba(255,255,255,.35)"/><circle cx="195" cy="64" r="11" fill="rgba(255,255,255,.35)"/>
      <circle cx="240" cy="98" r="13" fill="rgba(255,255,255,.35)"/><circle cx="200" cy="26" r="10" fill="{k['dot']}"/></svg>"""
    return doc("grafite", aneis("grafite", .98, .08),
               f'<div style="flex:1"></div>{linhas("grafite", [("Primeiro", "mute"), ("o café.", "mute"), ("Depois a gente", "tx"), ("realiza!", "tx")], 150)}', ponto("grafite")).replace(
        '<div class="c"', svg + '<div class="c"', 1)


def ti():
    k = T["grafite"]
    pts = "".join(f'<i style="width:40px;height:40px;border-radius:50%;background:{c}"></i>'
                  for c in (k["dot"], "rgba(255,255,255,.3)", "rgba(255,255,255,.3)"))
    card = (f'<div style="background:{k["card"]};border:3px solid {k["line"]};border-radius:64px;padding:56px 80px 90px">'
            f'<div style="display:flex;gap:24px;margin-bottom:80px">{pts}</div>'
            f'{linhas("grafite", [("Se tudo", "mute"), ("funciona,", "mute"), ("tem TI", "tx"), ("por trás.", "tx")], 150)}</div>')
    sub = f'<div class="p" style="font-size:48px;color:{k["soft"]};margin-top:56px">Obrigado por cuidar do que ninguém vê.</div>'
    return doc("grafite", aneis("grafite", .98, .10), f'<div style="flex:1"></div>{card}{sub}')



def indicador(t, n, total, rosa_final=True):
    """bolinhas no canto: mostra em que quadro da sequência a pessoa está (o atual é cheio)"""
    k = T[t]
    h = ""
    for i in range(total):
        atual = (i == n-1)
        cor = (k["dot"] if (atual and rosa_final and n == total) else k["tx"]) if atual else "transparent"
        h += f'<i style="width:30px;height:30px;border-radius:50%;background:{cor};border:3px solid {k["tx"] if atual else k["line"]};display:block;opacity:{1 if atual else .7}"></i>'
    return f'<div style="position:absolute;right:140px;top:165px;display:flex;gap:16px;z-index:3">{h}</div>'


def escada_g(txt, atual, desce, fs, ind):
    k = T["grafite"]
    larg, gap = 240, 22
    x0 = W - 140 - (5*larg + 4*gap)
    d = ""
    for i in range(5):
        h = 230 + ((4-i) if desce else i)*190
        cor = k["stepon"] if i == atual else k["step"]
        d += (f'<div style="position:absolute;left:{x0+i*(larg+gap)}px;bottom:0;width:{larg}px;height:{h}px;background:{cor};border-radius:44px 44px 0 0"></div>')
        if i == atual:
            d += (f'<div style="position:absolute;left:{x0+i*(larg+gap)+larg/2-56}px;bottom:{h+36}px;width:112px;height:112px;'
                  f'border-radius:50%;background:{k["dot"]}"></div>')
    corpo = f'<div style="margin-top:130px">{linhas("grafite", txt, fs)}</div>'
    return doc("grafite", aneis("grafite", .02, .45) + d, corpo, indicador("grafite", *ind))


def escada(n):
    txt = {1: [("Cada degrau", "mute"), ("conta.", "tx")], 2: [("Quem", "mute"), ("acredita,", "mute"), ("sobe.", "tx")],
           3: [("você acredita,", "mute"), ("a gente realiza!", "tx")]}[n]
    return escada_g(txt, {1: 0, 2: 2, 3: 4}[n], False, 170 if n != 3 else 140, (n, 3))


def desce(n):
    txt = {1: [("Mais um dia", "mute"), ("realizado.", "tx")], 2: [("Descanse.", "mute"), ("Amanhã a gente", "tx"), ("realiza de novo.", "tx")],
           3: [("Até amanhã,", "mute"), ("time.", "tx")]}[n]
    return escada_g(txt, {1: 0, 2: 2, 3: 4}[n], True, 160 if n != 2 else 130, (n, 3))


def jornada(n):
    k = T["grafite"]
    pal = [("Escute.", "Quem é a pessoa e o que ela precisa?"), ("Entenda.", "Qual é o sonho por trás do pedido?"),
           ("Explique.", "Condições claras, sem pressa."), ("Resolva.", "Junto, com a melhor opção."),
           ("Acompanhe.", "Depois de fechar, a gente continua.")]
    w, sub = pal[n-1]
    fs = min(300, int(1300/(len(w)*0.6)))
    xs = [140 + i*(W-280)/4 for i in range(5)]
    y = 1480
    lin = f'<div style="position:absolute;left:0;right:0;top:{y}px;height:3px;background:{k["line"]}"></div>'
    nos = ""
    for i, x in enumerate(xs):
        if i < n-1:   nos += f'<div style="position:absolute;left:{x-18}px;top:{y-16}px;width:36px;height:36px;border-radius:50%;background:{k["tx"]}"></div>'
        elif i == n-1: nos += f'<div style="position:absolute;left:{x-40}px;top:{y-38}px;width:80px;height:80px;border-radius:50%;background:{k["dot"]}"></div>'
        else:         nos += f'<div style="position:absolute;left:{x-18}px;top:{y-16}px;width:36px;height:36px;border-radius:50%;border:3px solid {k["line"]};background:{k["bg"]}"></div>'
    corpo = (f'<div style="flex:1"></div><div class="p" style="font-weight:700;font-size:48px;color:{k["soft"]};margin-bottom:30px">0{n}</div>'
             f'<div class="t" style="font-size:{fs}px">{w}</div><div class="p" style="font-size:54px;color:{k["soft"]};margin-top:50px">{sub}</div>')
    return doc("grafite", aneis("grafite", .98, .10) + lin + nos, corpo, indicador("grafite", n, 5))


def aneis_seq(n):
    k = T["grafite"]
    cx, cy = W*0.5, 760
    r = ""
    for i in range(4):
        d = 300 + i*270
        if i < n:
            on = (i == n-1)
            r += ring(cx, cy, d, k["tx"], 1 if on else .35, 5 if on else 3)
    r += f'<div style="position:absolute;left:{cx-34}px;top:{cy-34}px;width:68px;height:68px;border-radius:50%;background:{k["dot"]}"></div>'
    rot = ["HOJE", "NA SEMANA", "NO MÊS", "NO ANO"][n-1]
    ln = [[("Um atendimento", "mute"), ("bem feito.", "tx")], [("Uma rotina", "mute"), ("que funciona.", "tx")],
          [("Uma meta", "mute"), ("batida.", "tx")], [("Uma história de", "mute"), ("confiança.", "tx")]][n-1]
    corpo = (f'<div style="flex:1"></div><div class="p" style="font-weight:800;letter-spacing:.14em;font-size:44px;color:{k["soft"]};margin-bottom:34px">{rot}</div>'
             f'{linhas("grafite", ln, 150)}')
    return doc("grafite", r, corpo, indicador("grafite", n, 4, rosa_final=False))


def triptico(n):
    ln = {1: ([("você", "mute"), ("acredita,", "tx")], 250), 2: ([("a gente", "tx")], 320), 3: ([("realiza!", "tx")], 285)}[n]
    extra = indicador("grafite", n, 3)
    if n == 3:
        extra += f'<div style="position:absolute;right:140px;bottom:150px;width:150px;height:150px;border-radius:50%;background:{T["grafite"]["dot"]};z-index:3"></div>'
    return doc("grafite", aneis("grafite", .98, .10), f'<div style="flex:1"></div>{linhas("grafite", ln[0], ln[1])}', extra)


def cafe_g(n):
    k = T["grafite"]
    nivel = {1: 150, 2: 245, 3: 345}[n]
    cup = f"""<svg viewBox="0 0 400 400" width="860" height="860" style="position:absolute;left:370px;top:380px" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">
      <defs><clipPath id="c"><path d="M90 150h200v90a100 100 0 0 1-200 0z"/></clipPath></defs>
      <rect x="80" y="{nivel}" width="220" height="200" fill="rgba(255,255,255,.88)" stroke="none" clip-path="url(#c)"/>
      <path d="M90 150h200v90a100 100 0 0 1-200 0z"/><path d="M290 175a46 46 0 0 1 0 92"/><path d="M55 359h270"/>
      {'<circle cx="150" cy="104" r="14" fill="rgba(255,255,255,.35)" stroke="none"/><circle cx="195" cy="64" r="11" fill="rgba(255,255,255,.35)" stroke="none"/><circle cx="240" cy="98" r="13" fill="rgba(255,255,255,.35)" stroke="none"/>' if n == 1 else ''}
      {'<circle cx="170" cy="100" r="12" fill="rgba(255,255,255,.35)" stroke="none"/><circle cx="215" cy="62" r="9" fill="rgba(255,255,255,.35)" stroke="none"/>' if n == 2 else ''}
      {f'<circle cx="200" cy="70" r="26" fill="{k["dot"]}" stroke="none"/>' if n == 3 else ''}</svg>"""
    ln = {1: [("Primeiro", "mute"), ("o café.", "tx")], 2: [("Depois", "mute"), ("o foco.", "tx")],
          3: [("E aí a gente", "mute"), ("realiza!", "tx")]}[n]
    return doc("grafite", aneis("grafite", .98, .08) + cup, f'<div style="flex:1"></div>{linhas("grafite", ln, 160)}', indicador("grafite", n, 3))


def ti_g(n):
    k = T["grafite"]
    pts = "".join(f'<i style="width:40px;height:40px;border-radius:50%;background:{c}"></i>' for c in (k["dot"], "rgba(255,255,255,.3)", "rgba(255,255,255,.3)"))
    ln = {1: [("Iniciando", "mute"), ("o dia…", "tx")], 2: [("Conectando", "mute"), ("o time…", "tx")], 3: [("Tudo", "mute"), ("funcionando.", "tx")]}[n]
    pct = {1: 33, 2: 66, 3: 100}[n]
    sub = {1: "Café, bom dia e sistema no ar.", 2: "Pessoas e tecnologia na mesma sintonia.", 3: "Obrigado, TI."}[n]
    barra = (f'<div style="margin-top:70px;height:36px;border-radius:18px;background:rgba(255,255,255,.12);position:relative">'
             f'<div style="position:absolute;left:0;top:0;bottom:0;width:{pct}%;border-radius:18px;background:#E4E4EC"></div>'
             f'<div style="position:absolute;left:calc({pct}% - 28px);top:-10px;width:56px;height:56px;border-radius:50%;background:{k["dot"]}"></div></div>')
    card = (f'<div style="background:{k["card"]};border:3px solid {k["line"]};border-radius:64px;padding:56px 80px 90px">'
            f'<div style="display:flex;gap:24px;margin-bottom:80px">{pts}</div>{linhas("grafite", ln, 140)}{barra}</div>')
    s2 = f'<div class="p" style="font-size:48px;color:{k["soft"]};margin-top:56px">{sub}</div>'
    return doc("grafite", aneis("grafite", .98, .10), f'<div style="flex:1"></div>{card}{s2}', indicador("grafite", n, 3))


def ciclo(n):
    import math
    k = T["grafite"]
    cx, cy, r = 800, 760, 300
    circ = 2*math.pi*r
    ang = math.radians(-90 + 360*n/4)
    ex, ey = cx + r*math.cos(ang), cy + r*math.sin(ang)
    svg = f"""<svg viewBox="0 0 1600 2263" width="1600" height="2263" style="position:absolute;left:0;top:0">
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{k['line']}" stroke-width="6"/>
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"
        stroke-dasharray="{circ*n/4:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>
      <circle cx="{ex:.1f}" cy="{ey:.1f}" r="34" fill="{k['dot']}"/>
      <text x="{cx}" y="{cy+110}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="320" fill="#fff">{n}</text></svg>"""
    w, sub = [("Ouvir.", "Toda ideia tem vez."), ("Decidir.", "Toda decisão tem dono."),
              ("Fazer.", "Prazo combinado, prazo cumprido."), ("Revisar.", "Aprender faz parte do jogo.")][n-1]
    corpo = (f'<div style="flex:1"></div><div class="t" style="font-size:230px">{w}</div>'
             f'<div class="p" style="font-size:56px;color:{k["soft"]};margin-top:46px">{sub}</div>')
    return doc("grafite", aneis("grafite", .98, .06) + svg, corpo, indicador("grafite", n, 4, rosa_final=False))


PECAS = {
    # peças avulsas
    "corredor-1-slogan-grafite": cartaz("grafite", [("você", "mute"), ("acredita,", "mute"), ("a gente", "tx"), ("realiza!", "tx")], 230),
    "corredor-2-slogan-claro": cartaz("claro", [("você", "mute"), ("acredita,", "mute"), ("a gente", "tx"), ("realiza!", "tx")], 230),
    "corredor-3-ninguem-realiza-sozinho": cartaz("grafite", [("Aqui, ninguém", "mute"), ("realiza", "mute"), ("sozinho", "tx")], 170, "Cada conquista é do time inteiro.", fim="ponto"),
    "corredor-4-jeito-mangos": lista("claro", None, [("Humano", "Olhamos para a pessoa, não só para o contrato."),
        ("Transparente", "Explicamos tudo antes de fechar."), ("Próximo", "Presença no balcão, no telefone e no WhatsApp."),
        ("Positivo", "Foco na solução, sempre.")], 128, cab="O jeito Mangos de atender"),
    "corredor-5-obrigado-time": cartaz("claro", [("Obrigado,", "mute"), ("time", "tx")], 230, "Todo atendimento bem feito começa em alguém daqui.", fim="ponto"),
    "vendas-1-sonho-de-alguem": cartaz("grafite", [("Hoje é dia", "mute"), ("de realizar", "mute"), ("o sonho de", "tx"), ("alguém", "tx")], 190, fim="ponto"),
    "vendas-2-escute-primeiro": lista("grafite", None, ["Escute primeiro.", "Explique com clareza.", "Resolva junto."], 104),
    "cafe-avulso-primeiro-o-cafe": xicara(),
    "reuniao-avulso-ideia-decisao": cartaz("claro", [("Toda ideia", "mute"), ("tem vez.", "mute"), ("Toda decisão", "tx"), ("tem dono", "tx")], 180, fim="ponto"),
    "reuniao-avulso-proximo-passo": lista("grafite", linhas("grafite", [("Reunião boa", "mute"), ("termina com", "mute"), ("próximo passo:", "tx")], 130),
        ["Quem?", "O quê?", "Até quando?"], 150, numerar=False),
    "ti-avulso-se-funciona": ti(),
}
SERIES = [("seq-1-escada-sobe", escada, 3), ("seq-2-escada-desce", desce, 3), ("seq-3-jornada", jornada, 5),
          ("seq-4-aneis", aneis_seq, 4), ("seq-5-triptico-slogan", triptico, 3), ("seq-6-cafe", cafe_g, 3),
          ("seq-7-ti-carregando", ti_g, 3), ("seq-8-ciclo-reuniao", ciclo, 4)]
for nome, fn, tot in SERIES:
    for i in range(1, tot+1):
        PECAS[f"{nome}-{i}"] = fn(i)

if __name__ == "__main__":
    for f in glob.glob(f"{OUT}/*"):
        os.remove(f)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for nome, html in PECAS.items():
            pg.set_content(html); pg.evaluate("document.fonts.ready")
            pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(450)
            pg.screenshot(path=f"{OUT}/quadro-{nome}.png")
            pg.pdf(path=f"{OUT}/quadro-{nome}.pdf", width=f"{W}px", height=f"{H}px", print_background=True, page_ranges="1")
            print("ok", nome)
        b.close()
    from PIL import Image
    S = (240, 340)
    def folha(grupos, saida, colmax):
        lin = [g for g in grupos]
        c = Image.new("RGB", (colmax*(S[0]+14)+14, len(lin)*(S[1]+14)+14), "#888")
        for r, fs_ in enumerate(lin):
            for i, f in enumerate(fs_):
                c.paste(Image.open(f).convert("RGB").resize(S), (14+i*(S[0]+14), 14+r*(S[1]+14)))
        c.save(saida)
    gr = [[f"{OUT}/quadro-{nome}-{i}.png" for i in range(1, tot+1)] for nome, _, tot in SERIES]
    folha(gr[:4], f"{OUT}/_sequencias-1.png", 5); folha(gr[4:], f"{OUT}/_sequencias-2.png", 5)
    av = sorted(f for f in glob.glob(f"{OUT}/quadro-*.png") if not os.path.basename(f).startswith("quadro-seq-"))
    c = Image.new("RGB", (6*(S[0]+14)+14, ((len(av)+5)//6)*(S[1]+14)+14), "#888")
    for i, f in enumerate(av):
        c.paste(Image.open(f).convert("RGB").resize(S), (14+(i % 6)*(S[0]+14), 14+(i//6)*(S[1]+14)))
    c.save(f"{OUT}/_visao-geral.png")
