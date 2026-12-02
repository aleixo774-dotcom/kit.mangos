"""Gera uma página curta por assunto (ex.: /uniformes/) com título e prévia próprios (WhatsApp, redes)
que redireciona para a página principal em modo foco (?ver=slug). Rode após mudar títulos/slugs."""
import os, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM = "https://kit.mangosassessoria.com.br"
PAGINAS = {
 "quem-somos": ("Quem somos", "Mangos, correspondente bancário e corretora de seguros em Batatais/SP."),
 "logos": ("Logos da Mangos", "Logos em PNG sem fundo e SVG, em azul, rosa, branca e verde, mais assinaturas com descritor."),
 "favicon": ("Favicon e ícones", "Favicon, ícones de app e o símbolo \"m·\" em vários tamanhos."),
 "foto-de-perfil": ("Foto de perfil", "Foto de perfil oficial para Instagram, WhatsApp, Google e demais redes."),
 "redes-sociais": ("Capas e banners", "Capas de LinkedIn, Facebook e YouTube e imagem de compartilhamento."),
 "cores": ("Cores da marca", "Azul noturno, rosa e verde-limão, com códigos e combinações aprovadas."),
 "modo-escuro": ("Modo escuro", "Cores por papel, símbolo, contraste e componentes do modo escuro."),
 "tipografia": ("Tipografia", "Montserrat: pesos e hierarquia de uso."),
 "uniformes": ("Uniformes da Mangos", "Modelos de camiseta e polo, tecidos, cor do silk e arte vetorial para a gráfica."),
 "uso-da-marca": ("Uso da marca", "Qual logo usar em cada fundo, erros comuns, respiro e tamanho mínimo."),
 "uso-com-ia": ("Uso da marca com IA", "Prompts, checklist e regras para materiais gerados por inteligência artificial."),
 "parceiros": ("Pacote de marca Mangos", "Logos em PNG sem fundo e SVG, símbolo, cores, regras de uso e orientações para IA da Mangos, correspondente bancário e corretora de seguros."),
 "contato": ("Contato e dados oficiais", "Site, telefone, e-mail, endereço e horário de atendimento da Mangos."),
}
for slug, (t, d) in PAGINAS.items():
    titulo = f"{t} · Kit de Marca Mangos"; e = lambda x: html.escape(x, quote=True)
    pg = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(d)}"><meta name="robots" content="noindex"><meta name="theme-color" content="#010146">
<link rel="icon" href="../assets/favicon/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon/favicon-32.png"><link rel="apple-touch-icon" href="../assets/favicon/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="mangos.">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(d)}">
<meta property="og:url" content="{DOM}/{slug}/"><meta property="og:image" content="{DOM}/assets/social/og-kit-1200x630.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="0;url=../?ver={slug}&amp;solo=1"><script>location.replace("../?ver={slug}&solo=1")</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#010146;color:#fff;font:600 16px/1.5 Montserrat,system-ui,sans-serif;text-align:center}}a{{color:#b7fe00}}</style>
</head><body><p>Abrindo <b>{e(t)}</b>…<br><a href="../?ver={slug}&amp;solo=1">Toque aqui se não abrir</a></p></body></html>
'''
    os.makedirs(f"{R}/{slug}", exist_ok=True)
    open(f"{R}/{slug}/index.html", "w", encoding="utf-8").write(pg)
print(len(PAGINAS), "páginas geradas:", ", ".join(PAGINAS))
