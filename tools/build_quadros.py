"""Quadros decorativos A2 (42 x 59,4 cm, retrato) no kit de marca 2026.
Gera quadros/*.png (prévia 1600x2263) e quadros/*.pdf (vetorial; a gráfica amplia para A2 sem perda).
Uso: CHROMIUM=<caminho> python3 tools/build_quadros.py"""
from playwright.sync_api import sync_playwright
import os, base64, math

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, OUT = f"{R}/assets", f"{R}/quadros"
os.makedirs(OUT, exist_ok=True)
W, H = 1600, 2263  # 420 x 594 mm
AZUL, ROSA, LIMA, BRANCO, CARTAO = "#010146", "#DB0063", "#B7FE00", "#FFFFFF", "#15153D"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">'


def b64(p):
    return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()


def logo(cor, w=400):
    return f"<img src='{b64(f'{A}/logos/mangos-logo-{cor}-2000.png')}' style='width:{w}px;display:block'>"


def ring(cx, cy, d, cor, op, dashed=False, bw=4, dot=None):
    st = "dashed" if dashed else "solid"
    h = (f'<div style="position:absolute;left:{cx-d/2:.0f}px;top:{cy-d/2:.0f}px;width:{d:.0f}px;height:{d:.0f}px;'
         f'border-radius:50%;border:{bw}px {st} {cor};opacity:{op}"></div>')
    if dot:
        ang, c, dd = dot
        x = cx + d/2*math.cos(math.radians(ang)); y = cy + d/2*math.sin(math.radians(ang))
        h += f'<div style="position:absolute;left:{x-dd/2:.0f}px;top:{y-dd/2:.0f}px;width:{dd}px;height:{dd}px;border-radius:50%;background:{c}"></div>'
    return h


def aneis(escuro, cx=0.96, cy=0.16, acc=None):
    base = BRANCO if escuro else AZUL
    acc = acc or (LIMA if escuro else ROSA)
    pt = ROSA if escuro else ROSA
    o = "".join(ring(W*cx, H*cy, d, base, op) for d, op in ((820, .10), (1240, .07), (1700, .05)))
    o += ring(W*cx, H*cy, 1030, acc, .45, True, 4, dot=(150, pt, 40))
    o += ring(W*0.0, H*0.80, 760, base, .08) + ring(W*0.0, H*0.80, 1180, base, .05)
    return o


CSS = """*{margin:0;box-sizing:border-box}html,body{width:1600px;height:2263px}
body{font-family:Montserrat,sans-serif;position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.a{position:absolute;inset:0;overflow:hidden}
.c{position:absolute;inset:0;padding:150px 140px 140px;display:flex;flex-direction:column;z-index:2}
.t{font-weight:800;letter-spacing:-.04em;line-height:.98}
.p{font-weight:600;line-height:1.3}
"""


def doc(bg, fundo, corpo):
    return (f'<html><head><meta charset="utf-8">{FONT}<style>{CSS}body{{background:{bg}}}</style></head><body>'
            f'<div class="a">{fundo}</div>{corpo}</body></html>')


def slogan(escuro):
    bg, tx, dest = (AZUL, BRANCO, LIMA) if escuro else (BRANCO, AZUL, ROSA)
    c = f"""<div class="c" style="color:{tx}">{logo('branco' if escuro else 'azul')}
  <div style="flex:1"></div>
  <div class="t" style="font-size:262px">você<br>acredita,<br><span style="color:{dest}">a gente<br>realiza!</span></div></div>"""
    return doc(bg, aneis(escuro), c)


PROD = [("Consignado CLT", "Carteira assinada"), ("Consignado INSS", "Aposentados e pensionistas"),
        ("Antecipação FGTS", "Saque-aniversário"), ("Consórcio", "Imóvel, veículo ou serviço"),
        ("Seguros", "Auto, vida, residência, empresa")]


def produtos():
    ln = "".join(
        f'<div style="display:flex;align-items:center;gap:50px;padding:36px 0;border-top:3px solid #E4E4EC">'
        f'<i style="width:44px;height:44px;border-radius:50%;background:{ROSA};flex:none"></i>'
        f'<div><div style="font-weight:800;font-size:88px;letter-spacing:-.03em;line-height:1">{n}</div>'
        f'<div class="p" style="font-size:44px;color:#4D4D6E;margin-top:14px">{s}</div></div></div>' for n, s in PROD)
    c = f"""<div class="c" style="color:{AZUL}">{logo('azul')}
  <div class="t" style="font-size:150px;margin-top:150px">Crédito,<br>seguros e<br><span style="color:{ROSA}">consórcio.</span></div>
  <div class="p" style="font-size:52px;color:#4D4D6E;margin-top:44px">Atendimento digital e presencial.</div>
  <div style="flex:1"></div><div style="border-bottom:3px solid #E4E4EC">{ln}</div></div>"""
    return doc(BRANCO, aneis(False, .98, .10), c)


def vendas():
    itens = [("01", "Escute primeiro."), ("02", "Explique com clareza."), ("03", "Resolva junto.")]
    ln = "".join(
        f'<div style="padding:70px 0;border-top:3px solid rgba(255,255,255,.2)"><div style="font-weight:800;font-size:56px;color:{LIMA}">{n}</div>'
        f'<div class="t" style="font-size:150px;margin-top:20px">{t}</div></div>' for n, t in itens)
    c = f"""<div class="c" style="color:{BRANCO}">{logo('branco')}
  <div style="flex:1"></div><div style="border-bottom:3px solid rgba(255,255,255,.2)">{ln}</div></div>"""
    return doc(AZUL, aneis(True, .95, .10), c)


def reuniao():
    c = f"""<div class="c" style="color:{AZUL}">{logo('azul')}
  <div style="flex:1"></div>
  <div class="t" style="font-size:250px">Aqui a<br>gente fala<br><span style="color:{ROSA}">claro.</span></div>
  <div class="p" style="font-size:56px;color:#4D4D6E;margin-top:70px;max-width:1100px">Condições explicadas e confirmadas antes de você contratar.</div></div>"""
    return doc("#F5F5F5", aneis(False, .95, .18), c)


def cafe():
    xicara = f"""<svg viewBox="0 0 400 400" width="900" height="900" style="position:absolute;left:350px;top:330px">
      <path d="M90 150h200v90a100 100 0 0 1-200 0z" fill="{BRANCO}"/>
      <path d="M290 175a46 46 0 0 1 0 92" fill="none" stroke="{BRANCO}" stroke-width="24" stroke-linecap="round"/>
      <rect x="55" y="348" width="270" height="22" rx="11" fill="{BRANCO}"/>
      <circle cx="150" cy="104" r="15" fill="{LIMA}"/><circle cx="195" cy="64" r="11" fill="{LIMA}"/><circle cx="240" cy="98" r="13" fill="{LIMA}"/>
      <circle cx="200" cy="30" r="7" fill="{LIMA}"/></svg>"""
    c = f"""<div class="c" style="color:{BRANCO}">{logo('branco')}{xicara}
  <div style="flex:1"></div>
  <div class="t" style="font-size:200px">Primeiro<br>o café.</div>
  <div class="t" style="font-size:150px;color:{LIMA};margin-top:36px">Depois a gente<br>realiza!</div></div>"""
    return doc(ROSA, aneis(True, .96, .12, acc=LIMA), c)


def ti():
    c = f"""<div class="c" style="color:{BRANCO}">{logo('branco')}
  <div style="flex:1"></div>
  <div style="background:{CARTAO};border-radius:70px;padding:60px 80px 90px;box-shadow:0 30px 70px rgba(0,0,0,.3)">
    <div style="display:flex;gap:26px;margin-bottom:80px"><i style="width:44px;height:44px;border-radius:50%;background:{ROSA}"></i>
    <i style="width:44px;height:44px;border-radius:50%;background:{LIMA}"></i><i style="width:44px;height:44px;border-radius:50%;background:{BRANCO}"></i></div>
    <div class="t" style="font-size:156px">Quem cuida<br>do sistema<br><span style="color:{LIMA}">cuida do<br>cliente.</span></div></div>
  <div class="p" style="font-size:50px;color:#AEB0CF;margin-top:60px;max-width:1100px">Por trás de cada atendimento tem tecnologia funcionando, e gente cuidando.</div></div>"""
    return doc(AZUL, aneis(True, .95, .10), c)


def obrigado():
    def bola(x, y, n, s, cor):
        return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:400px;height:400px;border-radius:50%;border:6px solid {cor};'
                f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:{AZUL}">'
                f'<div class="t" style="font-size:104px;color:{cor};white-space:nowrap">{n}</div><div class="p" style="font-size:38px;margin-top:10px">{s}</div></div>')
    c = f"""<div class="c" style="color:{AZUL}">{logo('azul')}
  <div class="t" style="font-size:190px;margin-top:150px">Obrigado<br>por <span style="color:{ROSA}">acreditar.</span></div></div>
  <div style="position:absolute;inset:0;z-index:3">{bola(140, 1200, '8+', 'anos de mercado', ROSA)}{bola(600, 1360, '12 mil+', 'clientes', AZUL)}{bola(1060, 1200, '4,9', 'no Google', ROSA)}</div>"""
    return doc("#F5F5F5", aneis(False, .95, .52), c)


def escada(n):
    textos = {1: ("Cada degrau<br>conta.", BRANCO), 2: ("Quem<br>acredita,<br>sobe.", BRANCO),
              3: ('você acredita,<br><span style="color:%s">a gente<br>realiza!</span>' % LIMA, BRANCO)}
    txt, tx = textos[n]
    degr = ""
    larg, gap = 240, 22
    x0 = W - 140 - (5*larg + 4*gap)
    atual = {1: 0, 2: 2, 3: 4}[n]
    for k in range(5):
        h = 230 + k*190
        cor = LIMA if k == atual else BRANCO
        op = 1 if k == atual else .12
        degr += (f'<div style="position:absolute;left:{x0+k*(larg+gap)}px;bottom:0;width:{larg}px;height:{h}px;'
                 f'background:{cor};opacity:{op};border-radius:44px 44px 0 0"></div>')
        if k == atual:
            degr += (f'<div style="position:absolute;left:{x0+k*(larg+gap)+larg/2-62}px;bottom:{h+36}px;width:124px;height:124px;'
                     f'border-radius:50%;background:{ROSA}"></div>')
            degr += ring(x0+k*(larg+gap)+larg/2, H-h-36-62, 260, BRANCO, .35, True, 4)
    c = f"""<div class="c" style="color:{tx}">{logo('branco')}
  <div class="t" style="font-size:{ 190 if n!=3 else 170 }px;margin-top:150px">{txt}</div></div>"""
    fundo = ring(W*0.0, H*0.40, 900, BRANCO, .08) + ring(W*0.0, H*0.40, 1400, BRANCO, .05) + degr
    return doc(AZUL, fundo, c)



# ---------- peças para colaboradores (cultura, motivação, rotina) ----------
TEMAS = {"azul": (AZUL, BRANCO, LIMA, True), "claro": ("#F5F5F5", AZUL, ROSA, False), "branco": (BRANCO, AZUL, ROSA, False),
         "rosa": (ROSA, BRANCO, LIMA, True)}


def texto(tema, titulo, fs=230, sub=None, cx=.95, cy=.14):
    """cartaz tipográfico: logo no topo, frase grande embaixo. titulo aceita <br> e <b> (cor de destaque)."""
    bg, tx, dest, escuro = TEMAS[tema]
    titulo = titulo.replace("<b>", f'<span style="color:{dest}">').replace("</b>", "</span>")
    sb = (f'<div class="p" style="font-size:54px;color:{"#E7E7F3" if escuro else "#4D4D6E"};margin-top:64px;max-width:1150px">{sub}</div>'
          if sub else "")
    c = f"""<div class="c" style="color:{tx}">{logo('branco' if escuro else 'azul')}<div style="flex:1"></div>
  <div class="t" style="font-size:{fs}px">{titulo}</div>{sb}</div>"""
    return doc(bg, aneis(escuro, cx, cy, acc=LIMA if escuro else ROSA), c)


def jeito():
    itens = [("Humano", "Olhamos para a pessoa, não só para o contrato."), ("Transparente", "Explicamos tudo antes de fechar."),
             ("Próximo", "Presença no balcão, no telefone e no WhatsApp."), ("Positivo", "Foco na solução, sempre.")]
    ln = "".join(
        f'<div style="display:flex;align-items:center;gap:56px;padding:46px 0;border-top:3px solid #E4E4EC">'
        f'<i style="width:60px;height:60px;border-radius:50%;background:{ROSA};flex:none"></i>'
        f'<div><div class="t" style="font-size:132px">{n}.</div><div class="p" style="font-size:46px;color:#4D4D6E;margin-top:12px">{d}</div></div></div>'
        for n, d in itens)
    c = f"""<div class="c" style="color:{AZUL}">{logo('azul')}
  <div class="p" style="font-size:54px;font-weight:700;color:{ROSA};margin-top:130px">O jeito Mangos de atender</div><div style="flex:1"></div>
  <div style="border-bottom:3px solid #E4E4EC">{ln}</div></div>"""
    return doc(BRANCO, aneis(False, .98, .10), c)


def bora():
    bol = ""
    for x, y, d, cor, op in ((1180, 330, 300, LIMA, 1), (1000, 600, 150, BRANCO, 1), (1330, 700, 110, AZUL, 1),
                             (1220, 90, 120, BRANCO, 1), (880, 270, 70, AZUL, 1)):
        bol += f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{cor};opacity:{op}"></div>'
    c = f"""<div class="c" style="color:{BRANCO}">{logo('branco')}<div style="flex:1"></div>
  <div class="t" style="font-size:400px">Bora</div><div class="t" style="font-size:232px;color:{LIMA}">realizar!</div></div>"""
    return doc(ROSA, aneis(True, .0, .62, acc=LIMA) + bol, c)


def passos():
    itens = ["Quem?", "O quê?", "Até quando?"]
    ln = "".join(
        f'<div style="display:flex;align-items:center;gap:56px;padding:56px 0;border-top:3px solid #E4E4EC">'
        f'<i style="width:64px;height:64px;border-radius:50%;background:{ROSA};flex:none"></i><div class="t" style="font-size:170px">{t}</div></div>'
        for t in itens)
    c = f"""<div class="c" style="color:{AZUL}">{logo('azul')}
  <div class="t" style="font-size:150px;margin-top:150px">Reunião boa<br>termina com<br><span style="color:{ROSA}">próximo passo.</span></div><div style="flex:1"></div>
  <div style="border-bottom:3px solid #E4E4EC">{ln}</div></div>"""
    return doc(BRANCO, aneis(False, .98, .55), c)


def cafe2():
    x = f"""<svg viewBox="0 0 400 400" width="900" height="900" style="position:absolute;left:350px;top:330px">
      <path d="M90 150h200v90a100 100 0 0 1-200 0z" fill="{ROSA}"/>
      <path d="M290 175a46 46 0 0 1 0 92" fill="none" stroke="{ROSA}" stroke-width="24" stroke-linecap="round"/>
      <rect x="55" y="348" width="270" height="22" rx="11" fill="{AZUL}"/>
      <circle cx="150" cy="104" r="15" fill="{AZUL}"/><circle cx="195" cy="64" r="11" fill="{AZUL}"/><circle cx="240" cy="98" r="13" fill="{AZUL}"/>
      <circle cx="200" cy="30" r="7" fill="{AZUL}"/></svg>"""
    c = f"""<div class="c" style="color:{AZUL}">{logo('azul')}{x}<div style="flex:1"></div>
  <div class="t" style="font-size:190px">Pausa boa<br>é pausa com<br><span style="color:{ROSA}">gente boa.</span></div></div>"""
    return doc("#F5F5F5", aneis(False, .96, .12), c)


def ti2(tema, linhas, sub):
    bg, tx, dest, escuro = TEMAS[tema]
    card = CARTAO if escuro else BRANCO
    pts = (ROSA, LIMA, BRANCO) if escuro else (ROSA, AZUL, "#E4E4EC")
    linhas = linhas.replace("<b>", f'<span style="color:{dest}">').replace("</b>", "</span>")
    sombra = "0 30px 70px rgba(0,0,0,.3)" if escuro else "0 30px 70px rgba(1,1,70,.12)"
    c = f"""<div class="c" style="color:{tx}">{logo('branco' if escuro else 'azul')}<div style="flex:1"></div>
  <div style="background:{card};border-radius:70px;padding:60px 80px 90px;box-shadow:{sombra}">
    <div style="display:flex;gap:26px;margin-bottom:80px">{''.join(f'<i style="width:44px;height:44px;border-radius:50%;background:{c}"></i>' for c in pts)}</div>
    <div class="t" style="font-size:156px">{linhas}</div></div>
  <div class="p" style="font-size:50px;color:{'#AEB0CF' if escuro else '#4D4D6E'};margin-top:60px;max-width:1100px">{sub}</div></div>"""
    return doc(bg, aneis(escuro, .95, .10, acc=LIMA if escuro else ROSA), c)


def _escada(n):
    return escada(n)


PECAS = {
    # corredores
    "corredor-1-slogan-claro": slogan(False), "corredor-2-slogan-azul": slogan(True),
    "corredor-3-ninguem-realiza-sozinho": texto("azul", "Aqui, ninguém<br>realiza<br><b>sozinho.</b>", 230, "Cada conquista é do time inteiro."),
    "corredor-4-jeito-mangos": jeito(),
    "corredor-5-bora-realizar": bora(),
    "corredor-6-obrigado-time": texto("claro", "Obrigado,<br><b>time.</b>", 250, "Todo atendimento bem feito começa em alguém daqui."),
    # sala de vendas
    "vendas-1-sonho-de-alguem": texto("azul", "Hoje é dia<br>de realizar<br>o <b>sonho de<br>alguém.</b>", 190),
    "vendas-2-plano-de-alguem": texto("branco", "Não é só<br>crédito.<br>É o <b>plano<br>de alguém.</b>", 230),
    "vendas-3-escute-primeiro": vendas(),
    # café
    "cafe-1-primeiro-o-cafe": cafe(), "cafe-2-pausa-boa": cafe2(),
    # reunião
    "reuniao-1-ideia-decisao": texto("claro", "Toda ideia<br>tem vez.<br>Toda decisão<br><b>tem dono.</b>", 200),
    "reuniao-2-proximo-passo": passos(),
    # TI
    "ti-1-se-funciona": ti2("azul", "Se tudo<br>funciona,<br><b>tem TI<br>por trás.</b>", "Obrigado por cuidar do que ninguém vê."),
    "ti-2-quem-cuida": ti2("claro", "Quem cuida<br>do sistema<br><b>cuida do<br>cliente.</b>", "Por trás de cada atendimento tem tecnologia funcionando, e gente cuidando."),
    # escadas (3 em sequência)
    "escada-1": escada(1), "escada-2": escada(2), "escada-3": escada(3),
}

if __name__ == "__main__":
    import glob
    for f in glob.glob(f"{OUT}/quadro-*") + glob.glob(f"{OUT}/_visao-geral.png"):
        os.remove(f)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None, args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for nome, html in PECAS.items():
            pg.set_content(html); pg.evaluate("document.fonts.ready")
            pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(500)
            pg.screenshot(path=f"{OUT}/quadro-{nome}.png")
            pg.pdf(path=f"{OUT}/quadro-{nome}.pdf", width=f"{W}px", height=f"{H}px", print_background=True, page_ranges="1")
            print("ok", nome)
        b.close()
    from PIL import Image
    fs = sorted(glob.glob(f"{OUT}/quadro-*.png")); S = (320, 453); cols = 6; rows = (len(fs)+cols-1)//cols
    c = Image.new("RGB", (cols*(S[0]+16)+16, rows*(S[1]+16)+16), "#E4E4EC")
    for i, f in enumerate(fs):
        c.paste(Image.open(f).convert("RGB").resize(S), (16+(i % cols)*(S[0]+16), 16+(i//cols)*(S[1]+16)))
    c.save(f"{OUT}/_visao-geral.png")
