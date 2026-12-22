#!/usr/bin/env python3
"""Portuguese inner pages. Called by build.py."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE="https://infotenusa.com"; PHONE,TEL,WA="(475) 206-9136","+14752069136","https://wa.me/14752069136"
e=html.escape
ICON='<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44" fill="none" stroke="#fff" stroke-width="11"/><circle cx="50" cy="50" r="26" fill="#fff"/><circle cx="50" cy="50" r="15" fill="none" stroke="#3d77ba" stroke-width="3.5"/><path d="M50 24v52M24 50h52" stroke="#3d77ba" stroke-width="3.5"/></svg>'
BIZ={"@type":"HomeAndConstructionBusiness","@id":SITE+"/#business","name":"InfoTen Installations","url":SITE+"/","telephone":"+1-475-206-9136",
 "address":{"@type":"PostalAddress","streetAddress":"9 Bristol Path","addressLocality":"Brookfield","addressRegion":"CT","postalCode":"06804","addressCountry":"US"},"image":SITE+"/img/install.jpg","knowsLanguage":["pt","en"]}

def head(title,desc,path,en,ld,img):
    lds="".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>\n' for x in ld)
    return f'''<!DOCTYPE html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="pt" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="icon" href="/favicon.png">
<meta name="theme-color" content="#062542">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/{img}"><meta property="og:url" content="{SITE}{path}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600&family=Montserrat:wght@500;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/inner.css?v=1">
{lds}</head>
<body>
<a class="skip" href="#main">Pular para o conteúdo</a>
<div class="util"><div class="wrap"><span>Orçamento grátis no local · Brookfield, Danbury e oeste de CT · <b>Atendimento em português</b></span><span class="util-r"><a href="tel:{TEL}">{PHONE}</a><a href="{WA}">WhatsApp</a></span></div></div>
<header class="top"><div class="wrap">
<a class="brand" href="/pt/" aria-label="InfoTen Installations, página inicial">{ICON}<span><b>INFO<span>TEN</span></b><small>INSTALLATIONS</small></span></a>
<nav class="nav" aria-label="Principal"><a href="/pt/#solutions">Serviços</a><a href="/pt/#business">Empresas</a><a href="/pt/#work">Trabalhos</a><a class="lang" href="{en}" hreflang="en" lang="en">EN</a><a class="btn btn-primary" href="#contact">Orçamento grátis</a></nav>
</div></header>
<main id="main">
'''

def contact(svc="Câmeras de segurança",town=""):
    opts=["Câmeras de segurança","Wi-Fi / rede","Home theater / som","Casa inteligente / fechadura","Cabeamento / rack","Fibra para empresas","Outro"]
    o="".join(f'<option{" selected" if x==svc else ""}>{x}</option>' for x in opts)
    return f'''<section class="contact" id="contact"><div class="wrap">
<div class="sec-head"><span class="kicker light">Orçamento grátis</span><h2>Conte sobre o seu projeto</h2><p>Conte o que você precisa e marcamos uma visita grátis no local.</p></div>
<div class="grid">
<form class="quote" id="quote" novalidate>
<div class="row"><label>Nome<input name="name" autocomplete="name" required></label><label>Telefone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="row"><label>Cidade<input name="town" autocomplete="address-level2" value="{e(town)}"></label><label>Serviço<select name="service">{o}</select></label></div>
<label>Casa ou empresa?<select name="type"><option>Casa</option><option>Empresa</option></select></label>
<label>Detalhes do projeto<textarea name="msg" placeholder="Exemplo: 4 câmeras externas para um sobrado"></textarea></label>
<button class="btn btn-wa btn-lg" type="submit">Enviar pedido no WhatsApp</button>
<p class="note" id="qnote">Abre o WhatsApp com seu pedido preenchido. Prefere ligar? {PHONE}.</p>
</form>
<div class="contact-info">
<div class="item"><b>Ligue ou mande mensagem</b><a href="tel:{TEL}">{PHONE}</a></div>
<div class="item"><b>WhatsApp</b><a href="{WA}">Fale conosco</a></div>
<div class="item"><b>Endereço</b><span>9 Bristol Path<br>Brookfield, CT 06804</span></div>
<div class="item"><b>Acompanhe</b><a href="https://www.instagram.com/infotenusa/">@infotenusa</a></div>
</div></div></div></section>
'''

def footer(en):
    return f'''</main>
<footer><div class="wrap">
<div class="f-brand"><b>InfoTen Installations</b><br>9 Bristol Path, Brookfield, CT 06804<br><a href="tel:{TEL}">{PHONE}</a></div>
<div><b>Em português</b><br><a href="/pt/">Página inicial</a> · <a href="/pt/instalacao-de-cameras-de-seguranca/">Câmeras de segurança</a> · <a href="/pt/danbury-ct/">Danbury</a></div>
<div><b>In English</b><br><a href="{en}">Esta página em inglês</a> · <a href="/wifi-network-installation/">Wi-Fi</a> · <a href="/home-theater-installation/">Home theater</a></div>
<div><b>Mais</b><br><a href="https://www.instagram.com/infotenusa/">Instagram</a> · <a href="https://www.facebook.com/infoten.usa/">Facebook</a><br><a href="/privacy/">Política de privacidade</a></div>
</div><div class="wrap copy">© <span id="y">2026</span> InfoTen Installations. Todos os direitos reservados.</div></footer>
<div class="mbar" aria-label="Contato rápido"><a href="tel:{TEL}">Ligar</a><a href="{WA}">WhatsApp</a><a class="hl" href="#contact">Orçamento grátis</a></div>
<a class="float-wa" href="{WA}" aria-label="Fale com a InfoTen no WhatsApp">WhatsApp</a>
<script src="/site.js"></script>
</body>
</html>
'''
def faqh(f): return "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in f)
def faql(f): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in f]}
def crumbs(items):
    lis=" / ".join(f'<a href="{u}">{e(n)}</a>' if i<len(items)-1 else f'<span aria-current="page">{e(n)}</span>' for i,(n,u) in enumerate(items))
    ld={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}
    return f'<nav class="crumbs" aria-label="Navegação">{lis}</nav>',ld
def write(path,c):
    f=os.path.join(ROOT,path.strip("/"),"index.html");os.makedirs(os.path.dirname(f),exist_ok=True);open(f,"w").write(c)
STEPS='''<section class="alt"><div class="wrap"><div class="sec-head"><span class="kicker">Como funciona</span><h2>Do primeiro contato à instalação pronta</h2></div>
<div class="steps"><div class="step"><h3>Visita grátis</h3><p>Vamos até o local e entendemos o que você precisa.</p></div><div class="step"><h3>Orçamento detalhado</h3><p>Equipamento, mão de obra e garantia, item por item.</p></div><div class="step"><h3>Instalação limpa</h3><p>Fios escondidos, cabos etiquetados e tudo limpo no final.</p></div><div class="step"><h3>Configuração e suporte</h3><p>App no seu celular antes de sairmos, e a mesma equipe depois.</p></div></div></div></section>
'''

# --- Cameras PT
p="/pt/instalacao-de-cameras-de-seguranca/"; en="/security-camera-installation/"
faq=[("Quanto custa um sistema de câmeras de segurança?","Depende da quantidade de câmeras, do caminho dos cabos e do gravador. Depois da visita grátis você recebe um orçamento com equipamento, mão de obra e garantia separados item por item."),
     ("Câmera com fio ou sem fio?","Para a maioria das casas e para toda empresa recomendamos câmeras PoE com fio: um único cabo leva energia e imagem, então não tem bateria para carregar e a imagem não cai com o Wi-Fi. Câmeras a bateria ainda servem onde não dá para passar cabo."),
     ("Por quanto tempo as gravações ficam guardadas?","Depende do HD do gravador e de quantas câmeras gravam. Um sistema típico guarda algumas semanas de gravação por movimento; dimensionamos o HD conforme a sua necessidade."),
     ("Consigo ver as câmeras pelo celular?","Sim. Instalamos e testamos o aplicativo no seu celular antes de sair."),
     ("Vocês atendem em português?","Sim. Todo o atendimento, do orçamento ao suporte, pode ser em português.")]
cr,crl=crumbs([("Início","/pt/"),("Câmeras de segurança",p)])
svc={"@context":"https://schema.org","@type":"Service","name":"Instalação de câmeras de segurança","serviceType":"Security camera installation","provider":BIZ,"areaServed":[{"@type":"City","name":c+", CT"} for c in ["Brookfield","Danbury","Bethel","Newtown","New Milford","Ridgefield"]],"url":SITE+p,"inLanguage":"pt-BR"}
body=f'''<section class="page-hero"><div class="wrap ph-grid"><div>{cr}<span class="eyebrow">Brookfield · Danbury · oeste de CT</span>
<h1>Instalação de câmeras de segurança em Brookfield, Danbury e região</h1>
<p class="lead">Sistemas de câmeras com fio (PoE) que gravam de verdade, cobrem os pontos certos e que você acompanha pelo celular. Planejado para o seu imóvel, instalado com capricho e configurado no seu celular antes de sairmos. Atendimento em português.</p>
<p class="pt-note"><a href="{en}" hreflang="en" lang="en">Read in English →</a></p>
<div class="ctas"><a class="btn btn-primary btn-lg" href="#contact">Pedir orçamento grátis</a><a class="btn btn-ghost btn-lg" href="tel:{TEL}">Ligar {PHONE}</a></div></div>
<figure class="ph-img"><img src="/img/install.jpg" alt="Instalador da InfoTen fixando uma câmera de segurança externa" loading="eager"></figure></div></section>
<section><div class="wrap two-col">
<div><div class="sec-head"><span class="kicker">O que está incluído</span><h2>O que você recebe</h2></div>
<ul class="checks dark-ink"><li>Plano de cobertura: andamos pelo imóvel e marcamos o ângulo de cada câmera</li><li>Câmeras IP PoE: dome, bullet, turret e PTZ, internas e externas</li><li>Gravador (NVR) dimensionado para semanas de gravação por movimento</li><li>Cabos bem passados, conexões à prova de tempo e fixação caprichada</li><li>Aplicativo configurado no seu celular e de quem você quiser</li><li>Explicação rápida de como ver e exportar gravações</li></ul>
<p class="muted">Equipamentos: Reolink, Ubiquiti UniFi Protect, Ring e outras marcas reconhecidas. O orçamento lista cada item, a mão de obra e a garantia.</p></div>
<div class="stack"><article class="card"><h3>Casas</h3><p>Porta da frente, garagem, quintal e laterais. A maioria das casas precisa de 4 a 8 câmeras. Posicionamos para dar para ver rosto e placa, não só vultos.</p></article>
<article class="card"><h3>Empresas</h3><p>Lojas, restaurantes, lavanderias e escritórios. Cobertura de entradas, caixa e estacionamento, com semanas de gravação e acesso remoto para o dono.</p></article>
<article class="card"><h3>Troca e conserto</h3><p>Sistema analógico antigo, câmera que vive caindo ou gravador que parou de gravar? Vemos o que dá para aproveitar e trocamos só o necessário.</p></article></div>
</div></section>
<section><div class="wrap"><div class="field"><figure><img src="/img/install-sm.jpg" alt="Câmera dome externa em prédio comercial" loading="lazy"></figure><figure class="wide"><img src="/img/drill.jpg" alt="Furação para suporte de câmera externa" loading="lazy"></figure><figure><img src="/img/monitor-sm.jpg" alt="Monitor com várias câmeras ao vivo" loading="lazy"></figure><figure><img src="/img/homecam-sm.jpg" alt="Câmera externa em uma casa" loading="lazy"></figure></div></div></section>
{STEPS}
<section><div class="wrap narrow"><div class="sec-head"><span class="kicker">Dúvidas</span><h2>Perguntas frequentes sobre câmeras</h2></div>{faqh(faq)}</div></section>
<section class="alt"><div class="wrap two-col"><div><h2 class="h3">Cidades que atendemos</h2><ul class="linklist"><li><a href="/pt/danbury-ct/">Danbury</a></li><li><a href="/brookfield-ct/">Brookfield</a></li><li><a href="/bethel-ct/">Bethel</a></li><li><a href="/newtown-ct/">Newtown</a></li><li><a href="/new-milford-ct/">New Milford</a></li><li><a href="/ridgefield-ct/">Ridgefield</a></li></ul></div>
<div><h2 class="h3">Outros serviços</h2><p class="muted">Wi-Fi para a casa toda, home theater, fechaduras inteligentes e cabeamento. Veja na <a href="/pt/#solutions">página inicial em português</a>.</p></div></div></section>
'''
write(p,head("Instalação de câmeras de segurança em Danbury e Brookfield, CT | InfoTen","Câmeras de segurança para casas e empresas em Brookfield, Danbury e região, com gravação e acesso pelo celular. Orçamento grátis no local, atendimento em português.",p,en,[svc,crl,faql(faq)],"img/install.jpg")+body+contact()+footer(en))

# --- Danbury PT
p="/pt/danbury-ct/"; en="/danbury-ct/"
faq=[("Vocês fazem orçamento grátis em Danbury?","Sim. Vamos até a sua casa ou empresa em Danbury, olhamos o espaço e mandamos um orçamento detalhado."),
     ("O que vocês instalam em Danbury?","Câmeras de segurança, Wi-Fi para casa e empresa, home theater e suporte de TV, fechaduras e campainhas inteligentes, cabeamento e racks de rede."),
     ("O atendimento é em português?","Sim. Atendemos em português e em inglês, do orçamento ao suporte depois da instalação.")]
cr,crl=crumbs([("Início","/pt/"),("Danbury, CT",p)])
ld={"@context":"https://schema.org",**BIZ,"areaServed":{"@type":"City","name":"Danbury, CT"}}
cards=[("Câmeras de segurança","/pt/instalacao-de-cameras-de-seguranca/","Sistemas com fio que gravam de verdade e que você acompanha pelo celular."),
       ("Wi-Fi e rede","/wifi-network-installation/","Sinal em todos os cômodos e andares, com mesh ou pontos de acesso com cabo."),
       ("Home theater e som","/home-theater-installation/","Da TV na parede com fios escondidos até uma sala de cinema 5.1."),
       ("Casa inteligente e fechaduras","/smart-home-installation/","Fechaduras, campainhas com vídeo e automações em um só aplicativo."),
       ("Cabeamento e racks","/structured-wiring/","Cabos CAT6, caixas de som e rack central organizado e etiquetado."),
       ("Internet de fibra para empresas","#contact","Ajudamos empresas de Danbury a verificar fibra no endereço e montar a rede.")]
cardh="".join(f'<article class="card"><h3><a href="{u}">{e(n)}</a></h3><p>{e(d)}</p><a class="more-link" href="{u}">Saiba mais →</a></article>' for n,u,d in cards)
body=f'''<section class="page-hero"><div class="wrap ph-grid"><div>{cr}<span class="eyebrow">Danbury, CT · Fairfield County</span>
<h1>Câmeras, Wi-Fi e home theater em Danbury, CT, com atendimento em português</h1>
<p class="lead">Danbury fica ao lado da nossa base em Brookfield. Trabalhamos em casas, condomínios e empresas de Danbury, e atendemos a comunidade brasileira e de língua portuguesa da cidade em português, do orçamento ao suporte.</p>
<p class="pt-note"><a href="{en}" hreflang="en" lang="en">Read in English →</a></p>
<div class="ctas"><a class="btn btn-primary btn-lg" href="#contact">Pedir orçamento grátis</a><a class="btn btn-ghost btn-lg" href="tel:{TEL}">Ligar {PHONE}</a></div></div>
<figure class="ph-img"><img src="/img/drill.jpg" alt="Instalador da InfoTen furando parede para suporte de câmera" loading="eager"></figure></div></section>
<section><div class="wrap"><div class="sec-head"><span class="kicker">Serviços em Danbury</span><h2>O que instalamos para casas e empresas de Danbury</h2><p>Uma equipe local para câmeras, rede e som. Tudo planejado junto, para funcionar junto.</p></div>
<div class="grid g3">{cardh}</div></div></section>
<section class="alt"><div class="wrap two-col">
<div><div class="sec-head"><span class="kicker">Por que a InfoTen</span><h2>Por que clientes de Danbury nos chamam</h2></div>
<ul class="checks dark-ink"><li>Base em Brookfield, pertinho de Danbury</li><li>7 anos de empresa e mais de 500 clientes atendidos</li><li>Orçamento detalhado: equipamento, mão de obra e garantia, item por item</li><li>Instalação limpa, com fios escondidos e etiquetados</li><li>Aplicativos configurados no seu celular antes de sairmos</li><li>Atendimento em português e em inglês</li></ul></div>
<div><h2 class="h3">Também atendemos perto de Danbury</h2><p class="muted">Brookfield, Bethel, New Fairfield, Ridgefield, Newtown e Redding.</p><ul class="linklist"><li><a href="/brookfield-ct/">Brookfield</a></li><li><a href="/bethel-ct/">Bethel</a></li><li><a href="/ridgefield-ct/">Ridgefield</a></li><li><a href="/newtown-ct/">Newtown</a></li></ul></div>
</div></section>
<section><div class="wrap narrow"><div class="sec-head"><span class="kicker">Dúvidas</span><h2>Perguntas de clientes de Danbury</h2></div>{faqh(faq)}</div></section>
'''
write(p,head("Câmeras, Wi-Fi e home theater em Danbury, CT | Atendimento em português | InfoTen","Instalação de câmeras de segurança, Wi-Fi, home theater e casa inteligente em Danbury, CT. Equipe local de Brookfield, orçamento grátis, atendimento em português.",p,en,[ld,crl,faql(faq)],"img/drill.jpg")+body+contact(town="Danbury")+footer(en))
print("pt built")
