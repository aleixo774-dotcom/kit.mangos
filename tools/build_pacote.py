"""Gera o pacote de marca para parceiros (ZIP) e o guia rápido (PDF).
Uso: CHROMIUM=<caminho> python3 tools/build_pacote.py   (requer Playwright)"""
import os, zipfile, glob
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = f"{R}/assets"; D = f"{R}/downloads"; os.makedirs(D, exist_ok=True)
PDF = f"{D}/mangos-guia-rapido.pdf"

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM"), args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 900, "height": 1200})
    pg.goto(f"file://{R}/index.html?ver=parceiros&solo=1"); pg.wait_for_timeout(800)
    pg.evaluate("""async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)}""")
    pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(1200)
    pg.emulate_media(media="print")
    pg.pdf(path=PDF, format="A4", print_background=True, margin={"top": "10mm", "bottom": "12mm", "left": "6mm", "right": "6mm"},
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font:600 8px Montserrat,Arial,sans-serif;color:#4d4d6e;width:100%;text-align:center">Mangos · correspondente bancário e corretora de seguros · mangosassessoria.com.br · página <span class="pageNumber"></span> de <span class="totalPages"></span></div>')
    b.close()

LEIAME = """MANGOS · PACOTE DE MARCA
Correspondente bancário e corretora de seguros · Batatais/SP
mangosassessoria.com.br

CONTEÚDO
- logos/    Logos em PNG sem fundo (2000 e 1000 px) e SVG, nas cores azul, rosa, branca e verde
- simbolo/  Símbolo "m·" em PNG e SVG
- ia/       Prompts de marca e checklist para materiais criados com IA
- Guia-rapido-Mangos.pdf   Regras de uso, cores e exemplos do que não fazer

CORES OFICIAIS
Azul noturno #010146 · Rosa #DB0063 · Verde-limão #B7FE00 · Branco #FFFFFF
FONTE: Montserrat (Google Fonts)

REGRAS ESSENCIAIS
- Use sempre os arquivos deste pacote. Nunca redesenhe, digite, estique, gire ou recolora a logo.
- Logo azul e rosa: fundos claros. Logo branca: fundos escuros e rosa. Logo verde: fundos escuros e, em peças grandes, rosa.
- Deixe ao redor da logo uma área livre do tamanho do ponto final. Tamanho mínimo: 90 px (digital) e 20 mm (impresso).
- Texto sobre verde-limão: azul-escuro #010146.
- Slogan sempre assim: "você acredita, a gente realiza!" (você em minúsculo).
- IA: nunca deixe a IA desenhar a logo; insira o arquivo oficial. Use o prompt da pasta ia/ e revise o material.

APROVAÇÃO
O uso da marca por terceiros é autorizado mediante aprovação prévia.
Antes de publicar, envie a peça para: mangos@mangosassessoria.com.br · WhatsApp (16) 3662-0186
"""
zp = f"{D}/mangos-pacote-parceiros.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for cor in ("azul", "rosa", "branco", "verde"):
        for w in (2000, 1000): z.write(f"{A}/logos/mangos-logo-{cor}-{w}.png", f"logos/mangos-logo-{cor}-{w}.png")
        z.write(f"{A}/logos/mangos-logo-{cor}.svg", f"logos/mangos-logo-{cor}.svg")
    for f in ("simbolo-mangos-1024.png", "simbolo-mangos-512.png", "simbolo-mangos.svg"):
        z.write(f"{A}/simbolo/{f}", f"simbolo/{f}")
    z.write(f"{A}/ia/mangos-prompt-ia.txt", "ia/Prompts-IA-Mangos.txt")
    z.write(PDF, "Guia-rapido-Mangos.pdf"); z.writestr("LEIA-ME.txt", LEIAME)
print("gerado:", os.path.getsize(PDF)//1024, "KB (pdf) ·", os.path.getsize(zp)//1024, "KB (zip)")
