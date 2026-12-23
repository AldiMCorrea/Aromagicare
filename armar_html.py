# Genera index.html. Uso: python3 armar_html.py
import math,random,hashlib
V=hashlib.md5(open('estilos.css','rb').read()+open('sitio.js','rb').read()).hexdigest()[:8]  # evita estilos viejos en caché
random.seed(4)
IMG={'pino':(408,1100),'rosa-verde':(1000,1011),'concha':(685,1100),'gota':(545,1100),'sandia-frutilla':(651,867),'cereza':(710,847),'rosa-crema':(773,772),'torso':(691,1078),'cuenco-flores':(1000,838),'cubo':(528,535),'margaritas':(866,1029),'frasco-flor':(839,869),'cereza-rosa':(923,879)}
def img(n,alt='',st='',lazy=True,cls=''):
    w,h=IMG[n]; return f'<img src="img/{n}.webp" width="{w}" height="{h}" alt="{alt}"'+(f' class="{cls}"' if cls else '')+(f' style="{st}"' if st else '')+(' loading="lazy"' if lazy else '')+'>'
pl=''.join(f'<path pathLength="1" style="--i:{i}" d="M500 620L{500+math.cos(math.radians(a))*480:.0f} {620-math.sin(math.radians(a))*600:.0f}"/>' for i,a in enumerate(range(6,175,7)))
vir=''.join(f'<path d="M{x:.0f} {random.randint(34,58)}q{random.randint(-30,30)} {random.randint(-52,-18)} {random.randint(16,44)} {random.randint(-14,8)}t{random.randint(10,40)} {random.randint(-6,16)}"/>' for x in [i*8.2-8 for i in range(76)])
VIR=f'<svg class="viruta" viewBox="0 0 600 70" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" aria-hidden="true">{vir}</svg>'
LAZO='<svg viewBox="0 0 100 60" fill="currentColor" aria-hidden="true"><path d="M50 50C30 10 4 2 4 22s26 30 46 28C70 52 96 42 96 22S70 10 50 50Z"/><path d="M44 42h12v18H44z" fill="#171310" opacity=".22"/></svg>'
def caja(vs,id='',tag='button'):
    v=''.join(img(n,'',f'--i:{i};left:{l}%;height:{h}%') for i,(n,l,h) in enumerate(vs))
    a='type="button" aria-label="Volver a abrir la caja"' if tag=='button' else ''
    return f'<{tag} class="caja" {a} {id}><span class="fondo"></span><span class="velas">{v}</span>{VIR}<span class="frente"><img src="img/logo-lino.webp" width="897" height="236" alt=""></span><span class="tapa">{LAZO}</span></{tag}>'
def pieza(n,t,f,h,c='cacao',alta=False,alt=''):
    return f'<button type="button" class="pieza{" alta" if alta else ""}" data-pedido="la vela {t}" style="--f:var(--{f});--c:var(--{c});--h:{h}%"><h3>{t}</h3>{img(n,alt)}<span class="ver">Consultar</span></button>'
esc=''.join([pieza('pino','Pino','hoja',76,'lino',True,'Vela verde con forma de pino y hojas en relieve'),pieza('rosa-crema','Rosa crema','brote',58,alt='Vela color crema con forma de rosa abierta'),pieza('concha','Concha','crema',66,alt='Vela verde claro con pliegues de concha'),pieza('torso','Torso','rosa',66,alt='Vela crema con forma de torso y láminas doradas'),pieza('cubo','Cubo','crema',48,alt='Vela crema de ocho esferas en cubo'),pieza('gota','Gota','cacao',66,'lino',alt='Vela verde claro plisada con forma de gota'),pieza('rosa-verde','Rosa verde','brote',58,alt='Vela verde con forma de rosa abierta')])
fra=''.join([pieza('sandia-frutilla','Sandía y frutilla','lino',62,alt='Vela encendida en vaso de vidrio con flores secas'),pieza('cereza','Cereza','brote',58,alt='Vela en vaso de vidrio con tapa de madera'),pieza('margaritas','Margaritas','lino',62,alt='Vela en vaso de vidrio con flores de cera'),pieza('cereza-rosa','Cereza en frasco rosa','rosa',52,alt='Vela rosada en frasco con tapa dorada'),pieza('cuenco-flores','Cuenco con flores','hoja',50,'lino',alt='Vela en cuenco de vidrio con flores de cera rosas y blancas'),pieza('frasco-flor','Frasco con flor','lino',54,alt='Vela en frasco hexagonal con flor de cera rosa')])
tir=''.join(f'<button type="button" class="tira" aria-expanded="{"true" if i==0 else "false"}" style="--f:var(--{f});--c:var(--{c})"><strong>{t}</strong><span>{d}</span></button>' for i,(t,f,c,d) in enumerate([('Verbena','hoja','lino','Cítrico y herbal, con un fondo de hojas frescas. Para la cocina o el escritorio.'),('Cereza','rosa','cacao','Frutal y dulce. Viene en vaso con tapa de madera o en frasco rosa.'),('Sandía y frutilla','clavel','lino','Fresco y dulce, a fruta de verano. Lleva flores secas en la superficie.'),('Maderas','cacao','lino','Cálido y seco. Para el living o una noche fría.'),('Orquídeas','crema','cacao','Floral. Un aroma para el dormitorio o para regalar.')]))
op=''.join(f'<button type="button" class="opcion" aria-pressed="false" data-vela="{n}" data-w="{IMG[n][0]}" data-h="{IMG[n][1]}" data-nombre="{t}">{img(n)}{t}</button>' for n,t in [('pino','Pino'),('concha','Concha'),('gota','Gota'),('rosa-crema','Rosa crema'),('cubo','Cubo'),('sandia-frutilla','Sandía y frutilla'),('cereza','Cereza'),('margaritas','Margaritas')])
gu=''.join(f'<circle style="--i:{i}" cx="{x}" cy="{16+44*(1-((x%200-100)/100)**2):.0f}" r="6"/>' for i,x in enumerate(range(25,600,50)))
GU=f'<svg class="guirnalda" viewBox="0 0 600 76" fill="none" aria-hidden="true"><path d="M0 8Q100 96 200 8T200 8Q300 96 400 8Q500 96 600 8" stroke="#f3f0eb" stroke-opacity=".5"/>{gu}</svg>'
h1=' '.join(f'<span style="--i:{i}">{p}</span>' for i,p in enumerate('Velas de soja hechas a mano en Córdoba'.split()))
PRECIOS={"navidad": 44000, "anio": 35000, "fiestas-negro": 64000, "fiestas-claro": 50500, "botanico": 41000, "bano": 25500, "spa": 43000, "cafe": 66000, "brindis": 51500, "escritorio": 48500, "empresarial": 48000, "energia": 49500, "renovacion": 47000, "hogar": 48500}
pesos=lambda n:'$ '+f'{PRECIOS[n]:,}'.replace(',','.')
BOXES=[('fiestas-negro','Fiestas en caja negra','El más completo: cinco velas para repartir por toda la casa.','Vela Pino|Vela Rosa verde|Vela Verbena|Vela Sandía y frutilla|Vela en vaso de vidrio'),
('fiestas-claro','Fiestas en caja clara','Cuatro velas, dos esculturales y dos aromáticas, en caja color crema.','Vela Pino|Vela Rosa verde|Vela Verbena|Vela Sandía y frutilla'),
('botanico','Ritual botánico','Dos velas y un plato de cerámica para apoyarlas en la mesa de luz.','Vela Rosa verde|Vela Verbena|Plato de cerámica|Fósforos en frasco'),
('bano','Baño aromático','Para un baño largo, con sales, flores secas y una vela escultural.','Vela Rosa verde|Sales de baño con flores|Cuchara de madera|Bolsita de tela y eucalipto'),
('spa','Spa nocturno','Lo que hace falta para apagar la pantalla y cerrar el día.','Vela Verbena|Antifaz de lino|Lufa y ramito de eucalipto|Fósforos en pote de cerámica'),
('cafe','Café y fiestas','Un desayuno especial para quien arranca el día con café.','Vela Verbena|Café de especialidad|Taza de cerámica|Trufas artesanales|Fósforos en frasco'),
('brindis','Brindis y mesa','Para agradecer una invitación o vestir la mesa de las fiestas.','Vela Verbena|Infusión en hebras e infusor|Dos platitos de cerámica|Servilleta de tela'),
('escritorio','Escritorio festivo','Para escribir cartas y sellarlas a mano, como antes.','Vela Pino|Papel artesanal|Lapicera dorada|Sello, lacre y cuchara'),
('empresarial','Regalo empresarial','Para clientes y equipos. Consultanos por cantidad y tarjeta con tu marca.','Vela Pino|Vela Verbena|Apagavelas dorado|Chocolate artesanal|Base de pizarra'),
('energia','Energía personal','Velas, piedras y aromas para armar tu propio ritual de fin de año.','Vela Rosa verde|Vela Verbena|Cuarzo y selenita|Óleo aromático roll-on|Atado de salvia y palo santo'),
('renovacion','Renovación Año Nuevo','Para despedir el año y anotar lo que viene en la tarjeta de intenciones.','Vela Pino|Vela Rosa verde|Sales con flores|Palo santo y ramito seco|Campana de metal'),
('hogar','Limpieza del hogar','Sahumos y velas para abrir las ventanas y empezar el año en casa.','Vela Pino|Vela Verbena|Atado de salvia|Palo santo|Portasahumerio de cerámica')]
bx=''.join(f'<li class="bx"><img src="img/boxes/{k}.webp" width="864" height="838" alt="Box {t}, imagen ilustrativa" loading="lazy"><div><h4>{t}</h4><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in c.split("|"))}</ul><p class="precio">{pesos(k)}</p><button type="button" class="boton" data-pedido="el Box {t} ({pesos(k)})" aria-label="Pedir el Box {t}">Pedir este box</button></div></li>' for k,t,d,c in BOXES)
D='Velas aromáticas y esculturales de cera de soja 100 % natural, hechas a mano en Córdoba. Boxes de regalo para Navidad y Año Nuevo.'
open('index.html','w').write(f'''<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Aromagicare | Velas de soja hechas a mano en Córdoba</title>
<meta name="description" content="{D}"><meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#f3f0eb">
<meta property="og:title" content="Aromagicare | Velas de soja hechas a mano"><meta property="og:description" content="{D}"><meta property="og:type" content="website"><meta property="og:url" content="https://www.shinecba.com/aromagicare/"><meta property="og:image" content="https://www.shinecba.com/aromagicare/img/compartir.jpg">
<link rel="canonical" href="https://www.shinecba.com/aromagicare/"><link rel="icon" href="img/icono.png">
<link rel="preload" href="img/concha.webp" as="image"><link rel="stylesheet" href="estilos.css?v={V}">
<script>document.documentElement.classList.add('js')</script><script src="sitio.js?v={V}" defer></script>
</head>
<body>
<a class="salto" href="#velas">Ir a las velas</a>
<header class="cab"><a class="logo" href="#inicio"><img src="img/logo-tinta.webp" width="897" height="236" alt="Aromagicare Candles"></a>
<nav id="nav" aria-label="Principal"><a href="#fiestas" data-fiestas>Fiestas</a><a href="#velas">Esculturales</a><a href="#frascos">En frasco</a><a href="#aromas">Aromas</a><a href="#armar">Armá tu box</a></nav>
<button type="button" class="boton" data-pedido="">Hacer un pedido</button><button type="button" class="menu" aria-expanded="false" aria-controls="nav">Menú</button></header>
<main>
<section class="portada" id="inicio"><div class="texto"><h1>{h1}</h1><p class="bajada">Aromáticas y esculturales, con cera de soja 100 % natural. Enviamos a todo el país.</p><div class="acciones"><a class="boton" href="#velas">Ver las velas</a><button type="button" class="boton linea" id="encender">Encender la vela</button></div></div>
<div class="escena"><svg class="pliegues" viewBox="0 0 1000 620" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">{pl}</svg><div class="vela"><div class="halo"></div>{img('concha','Vela escultural Concha, verde claro','',False,'base')}{img('concha','','',False,'tibia')}<canvas class="llama" aria-hidden="true"></canvas></div></div></section>

<section class="fiestas" id="fiestas" data-fiestas><div class="encab"><h2>Boxes para regalar en las fiestas</h2><p>Tres velas en caja negra con cinta, sobre viruta de madera y con tarjeta. Consultanos qué llegamos a preparar para tu fecha.</p></div>
<div class="pares">
<article class="fiesta navidad" id="navidad">{GU}{caja([('cereza',20.5,29),('pino',44.5,47),('sandia-frutilla',59.5,30)])}<div class="info"><h3>Box Navidad</h3><p>El pino para la mesa y dos aromas frutales para la sobremesa.</p><ul><li>Vela escultural Pino</li><li>Vela Cereza con tapa de madera</li><li>Vela Sandía y frutilla</li></ul><p class="precio">{pesos("navidad")}</p><button type="button" class="boton claro" data-pedido="el Box Navidad ({pesos("navidad")})">Pedir el Box Navidad</button></div></article>
<article class="fiesta anio" id="anio"><canvas class="chispas" aria-hidden="true"></canvas>{caja([('margaritas',20,28),('gota',42,43),('rosa-crema',58.5,23.5)])}<div class="info"><h3>Box Año Nuevo</h3><p>Tonos claros y flores de cera para la última noche del año.</p><ul><li>Vela escultural Gota</li><li>Vela Margaritas en vaso de vidrio</li><li>Vela escultural Rosa crema</li></ul><p class="precio">{pesos("anio")}</p><button type="button" class="boton claro" data-pedido="el Box Año Nuevo ({pesos("anio")})">Pedir el Box Año Nuevo</button></div></article>
</div><div class="masboxes"><h3>Boxes con algo más</h3><p>Velas acompañadas de café, cerámica, sales o sahumos. Las imágenes son ilustrativas: cada box trae lo que dice su lista.</p></div><ul class="boxes" tabindex="0" aria-label="Boxes de regalo">{bx}</ul><p class="bajo">Los precios son estimados y se confirman con el pedido, igual que el stock. El envío se cobra aparte.</p></section>

<section class="seccion" id="velas" style="padding-top:0"><div class="encab"><h2>Velas esculturales</h2><p>Las desmoldamos una por una, por eso cada pieza tiene pequeñas diferencias.</p></div><div class="grilla">{esc}</div></section>
<section class="seccion frascos" id="frascos"><div class="encab"><h2>Velas en frasco</h2><p>En vidrio que después podés volver a usar.</p></div><div class="grilla">{fra}</div><p class="bajo">Los precios de las velas sueltas y la disponibilidad se consultan por mensaje.</p></section>
<section id="aromas" aria-labelledby="ta"><div class="seccion" style="padding-bottom:40px"><h2 id="ta">Elegí por aroma</h2></div><div class="tiras">{tir}</div></section>
<section class="armar" id="armar"><div class="escenario">{caja([],'id="micaja"','div')}</div><div><h2>Armá tu box</h2><p style="margin-top:16px">Elegí tres velas y mandanos la combinación.</p><div class="opciones">{op}</div><p class="estado" id="estado" aria-live="polite">Todavía no elegiste ninguna vela.</p><button type="button" class="boton" id="pedirbox">Pedir este box</button></div></section>
<section class="seccion cuidado" id="cuidado"><figure><img src="img/proceso-pabilos.webp" width="962" height="1500" alt="Velas recién vertidas, con los pabilos sostenidos por varillas de madera" loading="lazy"></figure><div><h2>Para que tu vela dure más</h2><dl><div><dt>Cortá el pabilo</dt><dd>Dejalo de unos 5 mm antes de cada encendido. Así la llama queda pareja y hace menos humo.</dd></div><div><dt>La primera vez, sin apuro</dt><dd>Esperá a que se derrita toda la superficie antes de apagarla. Evita que se forme un pozo en el centro.</dd></div><div><dt>Reutilizá el frasco</dt><dd>Cuando se termine, sacá la cera que quede y lavalo con agua tibia y detergente.</dd></div></dl></div></section>
</main>
<footer class="pie"><div class="arriba"><div><h2>¿Tenés una vela en mente?</h2><button type="button" class="boton claro" data-pedido="">Escribinos</button></div><div class="datos"><a href="https://wa.me/5493517892061" rel="noopener">WhatsApp 351 789-2061</a><a href="https://www.instagram.com/aromagicare.cba/" rel="noopener">@aromagicare.cba</a><span>Córdoba, Argentina</span><span>Envíos a todo el país</span></div></div><img class="logo" src="img/logo-lino.webp" width="897" height="236" alt="Aromagicare Candles" loading="lazy"></footer>
<dialog id="pedido" aria-labelledby="tp"><h2 id="tp">Tu pedido</h2><p>Podés cambiar el mensaje antes de enviarlo.</p><label for="msj" style="font-weight:600">Mensaje</label><textarea id="msj"></textarea><div class="acciones"><a class="boton" id="wsp" target="_blank" rel="noopener">Enviar por WhatsApp</a><a class="boton linea" id="ig" target="_blank" rel="noopener">Copiar y abrir Instagram</a></div><p id="copiado" role="status"></p><button type="button" class="cerrar">Cerrar</button></dialog>
</body></html>
''')
