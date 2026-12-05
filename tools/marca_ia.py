"""Fonte única das orientações de IA do kit Mangos.
Usada pela página (index.html) e para gerar assets/ia/*. Edite aqui e rode tools/build_marca_ia.py."""
import json, os

PROMPT_MESTRE = """CONTEXTO DA MARCA
Você vai criar materiais para a Mangos, correspondente bancário e corretora de seguros de Batatais/SP, com atendimento em todo o Brasil.
Slogan, exatamente assim: "você acredita, a gente realiza!" (sempre "você" em minúsculo, mesmo no início de frase, título ou imagem; com exclamação no final).
Tom de voz: humano, transparente, próximo e positivo, sem exagero. Frases curtas; use "você" em vez de "o cliente".
Nunca prometa aprovação garantida, taxas, prazos ou coberturas (dependem da instituição ou da seguradora). Não invente números, depoimentos, taxas, selos, endereços ou telefones.

LOGO (REGRA MAIS IMPORTANTE)
- NÃO desenhe, escreva, recrie, estilize nem "adapte" a logo. Deixe um espaço vazio reservado para ela: a logo oficial será inserida depois, como arquivo.
- O nome da logo é "mangos." (minúsculo, com ponto final). Em texto corrido escreva "Mangos".
- Nunca escreva "mangos." em outra fonte para imitar a logo.

CORES (use exatamente estes valores, sem aproximar)
- Azul noturno #010146 · Rosa #DB0063 · Verde-limão #B7FE00 · Branco #FFFFFF
- Neutros: cinza claro #F5F5F5 · texto #1A1A1A · texto suave #4D4D6E · linha #E4E4EC
- Modo escuro: fundo #0B0B27 · cartões #15153D · cinza #1C1C4A · azul de botões #23237A · títulos #EEF0FF · texto #E7E7F3 · secundário #AEB0CF · rosa #FF4593
- Não use nenhuma outra cor nem tons "parecidos". Sem degradês coloridos (exceção: faixa fina institucional rosa > laranja > amarelo > verde > azul, só como separador).
- Texto sobre verde-limão: sempre azul-escuro #010146. Texto sobre azul: branco. Texto sobre rosa: branco.
- Verde-limão só em fundo escuro (azul, preto, cinza escuro) ou sobre o rosa #DB0063 em logo e elementos grandes. Nunca em fundo branco ou claro.

TIPOGRAFIA
- Somente Montserrat: títulos ExtraBold (800), corpo Regular (400), chamadas Bold (700).

ESTILO
- Visual limpo, fundos lisos, muito respiro, cantos arredondados, sombras leves. Sem efeitos 3D, brilhos, texturas ou ícones de dinheiro voando.
- Círculos finos e anéis em marca d'água são permitidos como detalhe decorativo.
- Pessoas reais, diversas, sorrindo, em ambientes acolhedores.
- Contraste: texto normal mínimo 4,5:1; texto grande mínimo 3:1.

TEXTO
- Português do Brasil, com acentuação correta. Confira todo texto que aparecer na peça, letra por letra.
- Escrita: nomes de produtos e serviços com maiúscula em cada palavra, exceto de, do, da, dos, das, no, na, nos, nas, e, para, com, em, a, o (ex.: Saque do FGTS, Crédito Consignado, Empréstimo na Energia). Siglas em maiúsculo (FGTS, CLT, INSS).
- Chamadas, frases e subtítulos em minúscula normal, só a primeira letra maiúscula (ex.: "Conheça as soluções que temos para você"). Nunca maiúscula em cada palavra em frases.
- Chamadas para ação leves e diretas, de acordo com o tipo de post: posts de vitrine (apresentam várias soluções) usam "Confira nosso site" (com "link na bio"); posts de oferta específica usam "Chama a gente no WhatsApp". Evite chamadas formais como "Entre em contato" ou "Clique aqui".
- Use somente os dados oficiais: mangosassessoria.com.br · (16) 3662-0186 · mangos@mangosassessoria.com.br · Rua Major Antônio Cândido, 170, Centro, Batatais/SP · segunda a sexta, 8h às 18h.
- CNPJ 25.434.104/0001-35 e SUSEP nº 242160170: use apenas quando a peça exigir e copie exatamente.

ENTREGA
- Ao final, liste as cores (hex) e a fonte usadas e confirme que NÃO desenhou a logo.
- Se faltar informação, pergunte em vez de inventar."""

PROMPT_IMAGEM = """Crie apenas a imagem de fundo ou ilustração, SEM texto, SEM letras, SEM números, SEM logotipo e SEM marca d'água. Deixe uma área lisa e limpa de [ex.: terço superior esquerdo] reservada para eu inserir a logo e o texto depois.

Paleta dominante: azul-noite profundo (#010146 ou #0B0B27) com acentos pontuais em rosa (#DB0063) e verde-limão (#B7FE00); ou fundo branco/cinza muito claro (#F5F5F5) com acentos em azul (#010146) e rosa (#DB0063). Nenhuma outra cor saturada.
Estilo: limpo, moderno, fundos lisos, muito respiro, cantos arredondados, sombras leves. Pode ter círculos e anéis finos em marca d'água. Sem 3D, sem brilho, sem textura, sem ícones de dinheiro.
Pessoas (se houver): reais, diversas, sorrindo, ambiente acolhedor, mãos e rostos naturais.
Formato: [ex.: 1080x1350, Instagram feed].

Importante: o modelo não reproduz cores exatas nem escreve texto de forma confiável. Por isso, depois de gerar, aplique logo, textos e cores oficiais em um editor (Canva, Figma, Photoshop) usando os arquivos do kit."""

PROMPT_TEXTO = """Escreva o texto para [peça: post, anúncio, e-mail, roteiro] da Mangos, correspondente bancário e corretora de seguros de Batatais/SP.
Objetivo: [objetivo]. Público: [público]. Produto: [crédito, seguro, consórcio].
Tom: humano, transparente, próximo, positivo, frases curtas, "você" em vez de "o cliente". Português do Brasil com acentuação correta.
Slogan (se couber), exatamente: "você acredita, a gente realiza!"
Não prometa aprovação garantida, taxas, prazos ou coberturas. Não invente números, depoimentos nem dados. Use apenas os contatos oficiais: mangosassessoria.com.br · (16) 3662-0186.
Chamada para ação: "Confira nosso site" em posts de vitrine (com "link na bio") e "Chama a gente no WhatsApp" em posts de oferta específica; evite "Entre em contato".
Escrita: nomes de produtos com maiúscula em cada palavra (exceto de, do, da, no, na, e, para, com); siglas em maiúsculo; frases em minúscula normal.
Entregue 3 opções curtas e aponte qualquer informação que eu preciso confirmar."""

CHECKLIST = [
    ("A logo é o arquivo oficial do kit?", "Nunca a logo gerada pela IA. Compare letra por letra com o arquivo."),
    ("O nome está como \"mangos.\" (minúsculo, com ponto)?", "Sem acento, sem maiúscula, sem fonte diferente."),
    ("As cores batem com o código?", "Use o conta-gotas e confira o hex: #010146, #DB0063, #B7FE00."),
    ("A fonte é Montserrat?", "Títulos ExtraBold, corpo Regular. Sem fontes decorativas."),
    ("O verde-limão está só em fundo escuro (ou no rosa, em logo grande)?", "Nunca em fundo branco ou claro."),
    ("O texto tem contraste suficiente?", "Normal 4,5:1; grande 3:1. Texto sobre verde é azul-escuro."),
    ("Todo texto da imagem está correto, sem letras trocadas?", "Leia palavra por palavra. A IA costuma errar acentos e letras."),
    ("Nomes de produtos com maiúscula em cada palavra e frases em minúscula normal?", "Saque do FGTS, Crédito Consignado, Corretora de Seguros. Palavras pequenas (de, do, na, e, para) ficam minúsculas e siglas em maiúsculo."),
    ("A chamada para ação é leve e segue o padrão?", "\"Confira nosso site\" (vitrine) ou \"Chama a gente no WhatsApp\" (oferta). Sem \"Entre em contato\"."),
    ("O slogan está exatamente como \"você acredita, a gente realiza!\"?", "Sempre \"você\" minúsculo, mesmo no início de título ou imagem. Sem alterar palavras."),
    ("Contatos, CNPJ e SUSEP estão iguais aos oficiais?", "Se a IA \"completou\" algum número, apague e copie do kit."),
    ("Não há promessa de aprovação, taxa, prazo ou cobertura?", "Peças de crédito e seguro precisam de cuidado extra."),
    ("Não há selos, logos de bancos ou depoimentos inventados?", "Só use logos de parceiros autorizados, com o arquivo oficial deles."),
    ("Pessoas, mãos e objetos estão naturais, sem deformações?", "Olhe dedos, rostos, texto em placas e fundos."),
    ("Sem sombra, brilho, contorno ou efeito na logo?", "Logo sempre limpa, proporcional e com respiro."),
]

ERROS_IA = [
    ("Logo inventada", "A IA redesenha o \"mangos.\" com letras e ponto diferentes."),
    ("Letras trocadas", "Palavras com letras erradas, acentos faltando ou textos sem sentido."),
    ("Cores \"parecidas\"", "Verde mais amarelado, rosa magenta, azul royal em vez do azul noturno."),
    ("Fonte diferente", "Troca a Montserrat por uma fonte parecida ou decorativa."),
    ("Dados inventados", "Telefones, CNPJ, SUSEP, taxas, selos e depoimentos que não existem."),
    ("Efeitos demais", "Brilhos, 3D, sombras pesadas e dinheiro voando."),
    ("Mãos e rostos", "Dedos a mais, rostos deformados, olhares estranhos."),
    ("Logos de terceiros", "Cria marcas de bancos e seguradoras que não são as oficiais."),
]

TOKENS = {
    "marca": {"nome": "Mangos", "logo": "mangos.", "slogan": "você acredita, a gente realiza!",
              "descricao": "Correspondente bancário e corretora de seguros · Batatais/SP",
              "site": "mangosassessoria.com.br"},
    "cores": {
        "azul_noturno": "#010146", "rosa": "#DB0063", "verde_limao": "#B7FE00", "branco": "#FFFFFF",
        "cinza_claro": "#F5F5F5", "texto": "#1A1A1A", "texto_suave": "#4D4D6E", "linha": "#E4E4EC"},
    "modo_escuro": {
        "fundo": "#0B0B27", "cartao": "#15153D", "cinza": "#1C1C4A", "azul_botoes": "#23237A",
        "titulos": "#EEF0FF", "texto": "#E7E7F3", "texto_suave": "#AEB0CF",
        "linha": "rgba(255,255,255,0.13)", "rosa": "#FF4593"},
    "tipografia": {"familia": "Montserrat", "titulos": 800, "corpo": 400, "chamadas": 700},
    "regras": [
        "Nunca redesenhar, digitar ou recolorir a logo: usar sempre os arquivos oficiais.",
        "Logo azul e rosa: fundos claros. Logo branca: fundos escuros e rosa. Logo verde: fundos escuros e, em peças grandes, rosa #DB0063.",
        "Texto sobre verde-limão: azul-escuro #010146. Texto sobre azul ou rosa: branco.",
        "Contraste: texto normal 4,5:1; texto grande 3:1.",
        "Tamanho mínimo da logo: 90 px (digital) e 20 mm (impresso); abaixo disso usar o símbolo m·.",
        "Respiro: área livre ao redor da logo igual ao diâmetro do ponto final.",
        "Escrita: nomes de produtos com maiúscula em cada palavra (exceto de, do, da, no, na, e, para, com); siglas em maiúsculo; frases, chamadas e subtítulos em minúscula normal; slogan sempre minúsculo.",
        "Chamadas para ação: \"Confira nosso site\" em posts de vitrine (com link na bio) e \"Chama a gente no WhatsApp\" em posts de oferta específica."],
    "chamadas": {"vitrine": "Confira nosso site", "oferta": "Chama a gente no WhatsApp"},
    "contato": {"telefone": "(16) 3662-0186", "email": "mangos@mangosassessoria.com.br",
                "endereco": "Rua Major Antônio Cândido, 170, Centro, Batatais/SP, CEP 14300-055",
                "horario": "Segunda a sexta, 8h às 18h (exceto feriados)",
                "cnpj": "25.434.104/0001-35", "susep": "242160170"},
}


def arquivo_txt():
    out = ["MANGOS · ORIENTAÇÕES DE MARCA PARA MATERIAIS GERADOS POR IA",
           "Kit de Marca 2026 · kit.mangosassessoria.com.br", "",
           "COMO USAR", "1. Cole o PROMPT MESTRE no início da conversa com a IA.",
           "2. Para imagens, use o PROMPT PARA IMAGEM: gere o fundo sem logo e sem texto.",
           "3. Insira logo e textos depois, com os arquivos oficiais do kit.",
           "4. Revise com o CHECKLIST antes de publicar.", "",
           "=" * 70, "PROMPT MESTRE", "=" * 70, PROMPT_MESTRE, "",
           "=" * 70, "PROMPT PARA IMAGEM (SEM LOGO E SEM TEXTO)", "=" * 70, PROMPT_IMAGEM, "",
           "=" * 70, "PROMPT PARA TEXTO", "=" * 70, PROMPT_TEXTO, "",
           "=" * 70, "CHECKLIST DE REVISÃO", "=" * 70]
    out += [f"[ ] {q}\n    {d}" for q, d in CHECKLIST]
    return "\n".join(out) + "\n"


def escrever(raiz):
    d = os.path.join(raiz, "assets", "ia"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "mangos-prompt-ia.txt"), "w", encoding="utf-8").write(arquivo_txt())
    open(os.path.join(d, "mangos-marca.json"), "w", encoding="utf-8").write(json.dumps(TOKENS, ensure_ascii=False, indent=2) + "\n")
    return d
