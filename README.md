# Kit de Marca Mangos 2026

Página: `index.html` (GitHub Pages, publicado a partir da `main`).

- `assets/` logos, favicons, foto de perfil e capas (PNG)
- `assets/uniformes/` modelos de camiseta/polo (SVG+PNG) e arte vetorial do logo para silk (SVG+PDF)
- `downloads/` pacotes .zip
- `quem-somos/`, `logos/`, `uniformes/`... uma página curta por assunto, para enviar o link (abre só aquela parte do kit). Gere com `python3 tools/build_atalhos.py`
- `downloads/mangos-pacote-parceiros.zip` e `mangos-guia-rapido.pdf`: pacote de marca para parceiros. Gere com `CHROMIUM=<caminho> python3 tools/build_pacote.py`
- `assets/assinatura/` imagens usadas na assinatura de e-mail (ex.: `mangos-aneis.png`). **Não renomear nem mover**: os endereços estão em e-mails já enviados
- `assets/ia/` prompts de IA e regras de marca (fonte: `tools/marca_ia.py`)
- `tools/` scripts que geram tudo a partir dos originais em `tools/fonte/`

Regerar: `python3 tools/build_assets.py && CHROMIUM=<caminho> python3 tools/render_social.py && CHROMIUM=<caminho> python3 tools/build_uniformes.py && python3 tools/build_zips.py`
(requer Pillow, Playwright e potracer).
