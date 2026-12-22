"""Builds /pt/index.html from the English home page (index.html) with Portuguese text.
Run after editing index.html: python3 _build/build_pt_home.py"""
import re, json, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
en = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

HEAD = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Instalação de Câmeras de Segurança, Wi-Fi e Home Theater | Brookfield e Danbury CT | InfoTen</title>
<meta name="description" content="A InfoTen Installations instala câmeras de segurança, Wi-Fi para a casa toda, home theater, casa inteligente e cabeamento para casas e empresas em Brookfield, Danbury e oeste de Connecticut. Orçamento grátis no local. Atendemos em português.">
<link rel="canonical" href="https://infotenusa.com/pt/">
<link rel="alternate" hreflang="en" href="https://infotenusa.com/">
<link rel="alternate" hreflang="pt" href="https://infotenusa.com/pt/">
<link rel="icon" href="/favicon.png">
<meta name="theme-color" content="#0a1420">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="InfoTen Installations | Câmeras, Wi-Fi, Home Theater e Casa Inteligente em CT">
<meta property="og:description" content="Instalações de tecnologia planejadas e bem feitas para casas e empresas no oeste de Connecticut. Orçamento grátis no local.">
<meta property="og:image" content="https://infotenusa.com/og-logo.png">
<meta property="og:url" content="https://infotenusa.com/pt/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600&family=Montserrat:wght@800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css?v=2">
'''
biz_ld = re.search(r'<script type="application/ld\+json">\s*\{\s*"@context":"https://schema.org",\s*"@type":"HomeAndConstructionBusiness".*?</script>', en, re.S).group(0)
body = en[en.index('</head>'):]

T = [
 ('not2OeEqoBPVZSLq2yqx', 'Ow3TLhSxl6LcEC8ONqOc'),
 ('data-form-name="InfoTen Website Estimate"', 'data-form-name="InfoTen Orcamento Site (PT)"'),
 ('title="InfoTen estimate request"', 'title="Pedido de orçamento InfoTen"'),
 ("Three quick steps and your request goes straight to our team. Prefer WhatsApp? You can send it there too.", 'Três passos rápidos e o seu pedido chega direto à nossa equipe. Prefere o WhatsApp? Também pode enviar por lá.'),
 ('<p class="fine">We use your details only to reply to you.', '<p class="fine">Usamos os seus dados só para responder você.'),
 ('<p class="fine">Usamos os seus dados só para responder você. <a class="link" href="/privacy/">Privacy policy</a>', '<p class="fine">Usamos os seus dados só para responder você. <a class="link" href="/privacy/" hreflang="en">Política de privacidade</a>'),
 ('>Prefer WhatsApp? Send your request there instead<', '>Prefere o WhatsApp? Envie por lá<'),
 ('aria-label="InfoTen Installations home"', 'aria-label="InfoTen Installations, página inicial"'),
 ('<a class="u" href="#solutions">Solutions</a><a class="u" href="#business">Businesses</a><a class="u" href="#process">Process</a><a class="u" href="#areas">Areas</a>',
  '<a class="u" href="#solutions">Soluções</a><a class="u" href="#business">Empresas</a><a class="u" href="#process">Como funciona</a><a class="u" href="#areas">Cidades</a>'),
 ('<span>Free estimate</span>', '<span>Orçamento grátis</span>'),
 ('href="/"', 'href="/pt/"'),
 ('<a class="lang" href="/pt/" hreflang="pt">PT</a>', '<a class="lang" href="/" hreflang="en">EN</a>'),
 ('Brookfield · Danbury · Western Connecticut', 'Brookfield · Danbury · Oeste de Connecticut'),
 ('Technology that <em>disappears</em> into your home.', 'Tecnologia que <em>desaparece</em> na sua casa.'),
 ('Security cameras, Wi-Fi, home theater and smart home, planned as one system and installed by one local team.',
  'Câmeras de segurança, Wi-Fi, home theater e casa inteligente, planejados como um só sistema e instalados por uma equipe local.'),
 ('Request a free estimate <i>→</i>', 'Pedir orçamento grátis <i>→</i>'),
 ('>Call (475) 206-9136<', '>Ligar (475) 206-9136<'),
 ('<b>7 years</b>installing in Connecticut', '<b>7 anos</b>instalando em Connecticut'),
 ('<b>500+</b>clients served', '<b>500+</b>clientes atendidos'),
 ('<b>Free</b>on-site estimate', '<b>Grátis</b>orçamento no local'),
 ('<b>EN · PT</b>English and Português', '<b>PT · EN</b>Português e inglês'),
 ('>Our approach<', '>Nosso jeito<'),
 ('Most homes end up with five apps, three installers and a router hidden in a closet. <span>We plan the cameras, the network and the sound together, so it all works together, and the wires stay out of sight.</span>',
  'Muitas casas acabam com cinco aplicativos, três instaladores e um roteador escondido no armário. <span>Nós planejamos as câmeras, a rede e o som juntos, para tudo funcionar junto, com os fios fora de vista.</span>'),
 ('<span class="label rv">Solutions</span>', '<span class="label rv">Soluções</span>'),
 ('Everything behind <em>the walls.</em>', 'Tudo por trás <em>das paredes.</em>'),
 ('Five things we install, for homes and businesses across Western Connecticut.', 'Cinco coisas que instalamos, para casas e empresas em todo o oeste de Connecticut.'),
 ('<span class="t">Security cameras</span>', '<span class="t">Câmeras de segurança</span>'),
 ('Wired PoE cameras, video doorbells and a recorder sized for weeks of footage, all on your phone. <a class="link" href="/security-camera-installation/">Security cameras</a>',
  'Câmeras PoE cabeadas, campainhas com vídeo e um gravador para semanas de gravação, tudo no seu celular. <a class="link" href="/pt/instalacao-de-cameras-de-seguranca/">Câmeras de segurança</a>'),
 ('<span class="t">Wi-Fi &amp; networks</span>', '<span class="t">Wi-Fi e redes</span>'),
 ('Mesh or wired access points with UniFi or TP-Link Deco, so every room and floor gets signal. <a class="link" href="/wifi-network-installation/">Wi-Fi &amp; networks</a>',
  'Mesh ou access points cabeados com UniFi ou TP-Link Deco, para ter sinal em todos os cômodos e andares. <a class="link" href="/wifi-network-installation/" hreflang="en">Wi-Fi e redes (em inglês)</a>'),
 ('<span class="t">Home theater &amp; TV</span>', '<span class="t">Home theater e TV</span>'),
 ('TVs mounted with hidden wires, surround sound, projectors and dedicated theater rooms. <a class="link" href="/home-theater-installation/">Home theater</a>',
  'TV na parede com fios escondidos, som surround, projetores e salas de cinema. <a class="link" href="/home-theater-installation/" hreflang="en">Home theater (em inglês)</a>'),
 ('<span class="t">Smart home &amp; locks</span>', '<span class="t">Casa inteligente e fechaduras</span>'),
 ('Smart locks, video doorbells and automations, set up together in one app. <a class="link" href="/smart-home-installation/">Smart home</a>',
  'Fechaduras inteligentes, campainhas com vídeo e automações, configuradas juntas em um só aplicativo. <a class="link" href="/smart-home-installation/" hreflang="en">Casa inteligente (em inglês)</a>'),
 ('<span class="t">Wiring &amp; racks</span>', '<span class="t">Cabeamento e racks</span>'),
 ('CAT6 and speaker wiring, with a central rack that is labeled and easy to service. <a class="link" href="/structured-wiring/">Structured wiring</a>',
  'Cabos CAT6 e de som, com um rack central identificado e fácil de manter. <a class="link" href="/structured-wiring/" hreflang="en">Cabeamento (em inglês)</a>'),
 ('alt="Discreet security camera in a modern home"', 'alt="Câmera de segurança discreta em uma casa moderna"'),
 ('alt="Network equipment with status lights"', 'alt="Equipamento de rede com luzes de status"'),
 ('alt="Living room home theater with a large screen"', 'alt="Home theater na sala com tela grande"'),
 ('alt="Smart lock on a white door"', 'alt="Fechadura inteligente em uma porta branca"'),
 ('alt="Network rack with patch panel and PoE switch, installed by InfoTen"', 'alt="Rack de rede com patch panel e switch PoE, instalado pela InfoTen"'),
 ('alt="Multi-camera system on a monitor, installed by InfoTen"', 'alt="Sistema com várias câmeras em um monitor, instalado pela InfoTen"'),
 ('<figcaption>From an InfoTen install</figcaption>', '<figcaption>De uma instalação da InfoTen</figcaption>'),
 ('>For businesses<', '>Para empresas<'),
 ('See your business <em>from anywhere.</em>', 'Veja a sua empresa <em>de qualquer lugar.</em>'),
 ('Stores, restaurants, offices and shops. We cover entrances, registers and parking, and build a network your business can rely on.',
  'Lojas, restaurantes, escritórios e oficinas. Cobrimos entradas, caixas e estacionamento, e montamos uma rede em que a sua empresa pode confiar.'),
 ('Multi-camera systems <span>Dome and PTZ cameras, NVR, remote viewing</span>', 'Sistemas com várias câmeras <span>Câmeras dome e PTZ, NVR, acesso remoto</span>'),
 ('Business Wi-Fi &amp; cabling <span>Access points, PoE switches, CAT6</span>', 'Wi-Fi e cabeamento para empresas <span>Access points, switches PoE, CAT6</span>'),
 ('Fiber internet <span>Availability check at your address</span>', 'Internet de fibra <span>Verificamos a disponibilidade no seu endereço</span>'),
 ('Request a business estimate <i>→</i>', 'Pedir orçamento para empresa <i>→</i>'),
 ('<span class="label rv">Process</span>', '<span class="label rv">Como funciona</span>'),
 ('From first call to <em>finished install.</em>', 'Do primeiro contato à <em>instalação pronta.</em>'),
 ('A clear plan before any work starts, and a clean job when we leave.', 'Um plano claro antes de começar, e tudo limpo quando terminamos.'),
 ('<h3>Free on-site visit</h3><p>We walk the property with you and learn how you live or run your business.</p>',
  '<h3>Visita grátis no local</h3><p>Andamos pelo imóvel com você e entendemos como você vive ou trabalha.</p>'),
 ("<h3>Itemized quote</h3><p>Equipment, labor and warranty listed line by line, so you know exactly what you're paying for.</p>",
  '<h3>Orçamento detalhado</h3><p>Equipamento, mão de obra e garantia item por item, para você saber exatamente o que está pagando.</p>'),
 ('<h3>Clean install</h3><p>Hidden wiring, labeled cables, and the space left clean.</p>',
  '<h3>Instalação caprichada</h3><p>Fios escondidos, cabos identificados e o espaço limpo no final.</p>'),
 ('<h3>Setup &amp; support</h3><p>Apps set up on your phone before we leave, and the same team when you need us.</p>',
  '<h3>Configuração e suporte</h3><p>Aplicativos configurados no seu celular antes de sairmos, e a mesma equipe quando precisar.</p>'),
 ('>From our job sites<', '>Das nossas obras<'),
 ('Real installs. <em>Real photos.</em>', 'Instalações reais. <em>Fotos reais.</em>'),
 ('Taken by our team on the job. See more on Instagram', 'Tiradas pela nossa equipe no trabalho. Veja mais no Instagram'),
 ('alt="InfoTen technician installing an outdoor camera"><figcaption>Outdoor camera install</figcaption>', 'alt="Técnico da InfoTen instalando uma câmera externa"><figcaption>Instalação de câmera externa</figcaption>'),
 ('alt="Outdoor camera on a home"><figcaption>Home exterior</figcaption>', 'alt="Câmera externa em uma casa"><figcaption>Área externa da casa</figcaption>'),
 ('alt="Network rack with patch panels"><figcaption>Network rack</figcaption>', 'alt="Rack de rede com patch panels"><figcaption>Rack de rede</figcaption>'),
 ('alt="Mesh Wi-Fi unit being connected"><figcaption>Mesh Wi-Fi</figcaption>', 'alt="Aparelho de Wi-Fi mesh sendo conectado"><figcaption>Wi-Fi mesh</figcaption>'),
 ('alt="Drilling for an exterior camera mount"><figcaption>Camera mount prep</figcaption>', 'alt="Furando a parede para o suporte de uma câmera externa"><figcaption>Preparo do suporte da câmera</figcaption>'),
 ('>Service area<', '>Onde atendemos<'),
 ('Based in Brookfield. <em>Serving Western Connecticut.</em>', 'Em Brookfield. <em>Atendendo o oeste de Connecticut.</em>'),
 ('Homes and businesses in Fairfield and Litchfield counties.', 'Casas e empresas nos condados de Fairfield e Litchfield.'),
 ('<a href="/danbury-ct/">Danbury</a>', '<a href="/pt/danbury-ct/">Danbury</a>'),
 ('<span class="label rv">Questions</span>', '<span class="label rv">Perguntas</span>'),
 ('Good <em>to know.</em>', 'Bom <em>saber.</em>'),
 ('<summary>How much does an install cost?</summary><p>It depends on the equipment and how the cables need to run. After a free on-site visit you get an itemized quote with equipment, labor and warranty listed separately.</p>',
  '<summary>Quanto custa uma instalação?</summary><p>Depende do equipamento e de como os cabos precisam passar. Depois de uma visita grátis no local, você recebe um orçamento detalhado com equipamento, mão de obra e garantia separados.</p>'),
 ('<summary>Wired or wireless cameras?</summary><p>For most homes and businesses we recommend wired PoE cameras. One cable carries power and video, so there are no batteries to charge and no dropouts when the Wi-Fi is busy.</p>',
  '<summary>Câmera com fio ou sem fio?</summary><p>Para a maioria das casas e empresas, recomendamos câmeras PoE com fio. Um só cabo leva energia e vídeo, então não tem bateria para carregar e a imagem não cai quando o Wi-Fi está ocupado.</p>'),
 ('<summary>Can you work with equipment I already have?</summary><p>We look at what you have during the visit and tell you what can stay and what should be replaced.</p>',
  '<summary>Vocês trabalham com o equipamento que eu já tenho?</summary><p>Olhamos o que você tem durante a visita e dizemos o que pode ficar e o que vale trocar.</p>'),
 ('<summary>Do you install for businesses?</summary><p>Yes. Cameras, business Wi-Fi and cabling for stores, restaurants, offices and shops, plus help checking fiber internet at your address.</p>',
  '<summary>Vocês instalam para empresas?</summary><p>Sim. Câmeras, Wi-Fi e cabeamento para lojas, restaurantes, escritórios e oficinas, e ajudamos a verificar internet de fibra no seu endereço.</p>'),
 ('<summary>Vocês atendem em português?</summary><p>Sim. Atendemos em português e em inglês, do orçamento ao suporte. <a class="link" href="/pt/">Veja o site em português</a>.</p>',
  '<summary>Do you speak English?</summary><p>Yes. We work in English and Portuguese. <a class="link" href="/" hreflang="en">See the site in English</a>.</p>'),
 ('<span class="label rv">Free estimate</span>', '<span class="label rv">Orçamento grátis</span>'),
 ('Tell us about <em>your project.</em>', 'Conte sobre <em>o seu projeto.</em>'),
 ('<b>Call or text</b>', '<b>Ligue ou mande mensagem</b>'),
 ('>Message us directly<', '>Fale direto com a gente<'),
 ('<b>Based in</b>', '<b>Endereço</b>'),
 ('<b>Languages</b><span>English · Português</span>', '<b>Idiomas</b><span>Português · English</span>'),
 ('Step 1 of 3', 'Passo 1 de 3'), ('Step 2 of 3', 'Passo 2 de 3'), ('Step 3 of 3', 'Passo 3 de 3'),
 ('<h3>What do you need?</h3>', '<h3>Do que você precisa?</h3>'),
 ('value="Security cameras"><span>', 'value="Câmeras de segurança"><span>'),
 ('</svg>Security cameras</span>', '</svg>Câmeras de segurança</span>'),
 ('value="Wi-Fi / network"', 'value="Wi-Fi / rede"'), ('</svg>Wi-Fi &amp; network</span>', '</svg>Wi-Fi e rede</span>'),
 ('value="Home theater / TV"', 'value="Home theater / TV"'), ('</svg>Home theater &amp; TV</span>', '</svg>Home theater e TV</span>'),
 ('value="Smart home / locks"', 'value="Casa inteligente / fechaduras"'), ('</svg>Smart home &amp; locks</span>', '</svg>Casa inteligente</span>'),
 ('value="Wiring / rack"', 'value="Cabeamento / rack"'), ('</svg>Wiring &amp; rack</span>', '</svg>Cabeamento e rack</span>'),
 ('value="Business fiber internet"', 'value="Internet de fibra para empresa"'), ('</svg>Business fiber</span>', '</svg>Fibra para empresa</span>'),
 ('<h3>Where is the project?</h3>', '<h3>Onde é o projeto?</h3>'),
 ('value="Home" checked><span>Home</span>', 'value="Casa" checked><span>Casa</span>'),
 ('value="Business"><span>Business</span>', 'value="Empresa"><span>Empresa</span>'),
 ('Town or ZIP code<input name="town" autocomplete="address-level2" placeholder="e.g. Danbury">', 'Cidade ou CEP (ZIP)<input name="town" autocomplete="address-level2" placeholder="ex.: Danbury">'),
 ('When are you looking to start?', 'Quando você quer começar?'),
 ('value="As soon as possible"><span>ASAP</span>', 'value="O quanto antes"><span>O quanto antes</span>'),
 ('value="Within a month"><span>This month</span>', 'value="Dentro de um mês"><span>Este mês</span>'),
 ('value="Just planning"><span>Planning</span>', 'value="Só planejando"><span>Planejando</span>'),
 ('<h3>How can we reach you?</h3>', '<h3>Como falamos com você?</h3>'),
 ('>Name<input', '>Nome<input'), ('>Phone<input', '>Telefone<input'),
 ('>Email (optional)<input', '>E-mail (opcional)<input'),
 ('Anything we should know?<textarea name="msg" placeholder="Example: 4 outdoor cameras for a two-story house">', 'Algo que devemos saber?<textarea name="msg" placeholder="Exemplo: 4 câmeras externas para uma casa de dois andares">'),
 ('>Company website<input', '>Site da empresa<input'),
 ('>← Back<', '>← Voltar<'),
 ('id="qnext">Continue <i>→</i>', 'id="qnext">Continuar <i>→</i>'),
 ('<p class="stepname">Almost done</p><h3>Press send in WhatsApp.</h3>', '<p class="stepname">Quase lá</p><h3>Aperte enviar no WhatsApp.</h3>'),
 ("<p>Your request is filled in and ready. If WhatsApp didn't open, call or text us at (475) 206-9136.</p>", '<p>O seu pedido está preenchido e pronto. Se o WhatsApp não abriu, ligue ou mande mensagem para (475) 206-9136.</p>'),
 ('Open WhatsApp again <i>→</i>', 'Abrir o WhatsApp de novo <i>→</i>'),
 ('Ready when <em>you are.</em>', 'Prontos quando <em>você estiver.</em>'),
 ('<h4>Solutions</h4>', '<h4>Soluções</h4>'), ('<h4>Areas</h4>', '<h4>Cidades</h4>'), ('<h4>More</h4>', '<h4>Mais</h4>'),
 ('<a href="/security-camera-installation/">Security cameras</a>', '<a href="/pt/instalacao-de-cameras-de-seguranca/">Câmeras de segurança</a>'),
 ('<a href="/wifi-network-installation/">Wi-Fi &amp; networks</a>', '<a href="/wifi-network-installation/" hreflang="en">Wi-Fi e redes</a>'),
 ('<a href="/home-theater-installation/">Home theater</a>', '<a href="/home-theater-installation/" hreflang="en">Home theater</a>'),
 ('<a href="/smart-home-installation/">Smart home</a>', '<a href="/smart-home-installation/" hreflang="en">Casa inteligente</a>'),
 ('<a href="/structured-wiring/">Structured wiring</a>', '<a href="/structured-wiring/" hreflang="en">Cabeamento</a>'),
 ('<a href="/pt/">Em português</a>', '<a href="/" hreflang="en">In English</a>'),
 ('<a href="/privacy/">Privacy policy</a>', '<a href="/privacy/" hreflang="en">Política de privacidade</a>'),
 ('<span>Brookfield, Connecticut</span>', '<span>Brookfield, Connecticut</span>'),
 ('<div class="mbar"><a href="tel:+14752069136">Call</a><a href="https://wa.me/14752069136">WhatsApp</a><a class="hl" href="#estimate">Free estimate</a></div>',
  '<div class="mbar"><a href="tel:+14752069136">Ligar</a><a href="https://wa.me/14752069136">WhatsApp</a><a class="hl" href="#estimate">Orçamento</a></div>'),
 ('aria-label="Message InfoTen on WhatsApp"', 'aria-label="Fale com a InfoTen no WhatsApp"'),
 ("err.textContent='Pick at least one option.'", "err.textContent='Escolha pelo menos uma opção.'"),
 ("'Send on WhatsApp <i>→</i>':'Continue <i>→</i>'", "'Enviar no WhatsApp <i>→</i>':'Continuar <i>→</i>'"),
 ("value=Business]", "value=Empresa]"),
 ("err.textContent='Please add your name and a 10-digit phone number.'", "err.textContent='Coloque o seu nome e um telefone com 10 dígitos.'"),
 ("'Hi InfoTen! I would like a free estimate.\\nService: '", "'Olá InfoTen! Gostaria de um orçamento grátis.\\nServiço: '"),
 ("return 'Service: '", "return 'Serviço: '"),
 ("'Hi InfoTen! I would like a free estimate.\\n'+q", "'Olá InfoTen! Gostaria de um orçamento grátis.\\n'+q"),
 ("'\\nProperty: '", "'\\nImóvel: '"), ("?' in '+f.town.value", "?' em '+f.town.value"),
 ("'\\nTimeline: '+(w?w.value:'Not sure')", "'\\nPrazo: '+(w?w.value:'Não sei')"),
 ("'\\nName: '", "'\\nNome: '"), ("'\\nPhone: '", "'\\nTelefone: '"), ("'\\nDetails: '", "'\\nDetalhes: '"),
]
missing = []
for a, b in T:
    if a not in body: missing.append(a[:70])
    body = body.replace(a, b)
if missing:
    raise SystemExit('Not found in index.html (update build_pt_home.py):\n' + '\n'.join(missing))

qs = re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>', body, re.S)
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "pt-BR",
       "mainEntity": [{"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in qs[:4]]}
out = HEAD + biz_ld + '\n<script type="application/ld+json">\n' + json.dumps(faq, ensure_ascii=False) + '\n</script>\n' + body
open(os.path.join(ROOT, 'pt', 'index.html'), 'w', encoding='utf-8').write(out)
print('pt home built')
