"""Builds Option A v2 "Horizonte" (EN + ES) into redesign/a-v2/.

    python3 redesign/tools/build.py

Pages: home, Invest in Bogotá case, Radio a Domicilio case (chapter template), bilingual 404,
and two prototype variants of the work section (projects-a, projects-b).
Everything is self-hosted (images, fonts, Lottie player); nothing depends on Framer
except the three animated Lottie covers, which still load from framerusercontent.com.

Paths inside the markup use tokens that page() resolves for each page's depth:
    @A/  -> the shared assets folder      (e.g. "../assets/")
    @H/  -> the root of the site (a-v2)   (e.g. "../")
    @R/  -> the root of the repository    (files that live outside a-v2: CV, video, banners)
When the site is promoted to the repository root, set REPO_FROM_SITE = ''.
"""
import re, json, hashlib, os, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
PARTS = HERE / 'parts'
OUT = HERE.parent / 'a-v3'   # a-v2 is frozen (see redesign/a-v2 and branch backup/a-v2-2026-11-17)
REPO_FROM_SITE = '../../'
ABS_ROOT = None   # set to '/' once promoted: the 404 is served at any URL, so it needs root-absolute paths
SHOW_MIRROR = False  # MirrorOS is hidden (owner, 25-dic): no card, no links, not in the sitemap. Its pages are still built, unlinked and noindex, to work on them here. True brings it all back.
PUBLISH = os.environ.get('PUBLISH_TO')   # set by tools/publish.py: write the live site there, with real addresses, no notes in the HTML and no hidden pages
LINK_INDEX = True  # prototype previews (raw.githack, file://) cannot open folders: link to .../index.html. False on Netlify.
BASE = 'https://nicolasmb.com/'
if PUBLISH:
    OUT, REPO_FROM_SITE, ABS_ROOT, LINK_INDEX = pathlib.Path(PUBLISH), '', '/', False
ASSET_V = hashlib.sha1((OUT / 'assets' / 'site.css').read_bytes() + (OUT / 'assets' / 'site.js').read_bytes()).hexdigest()[:10]
MANIFEST = {v['name']: v for v in json.loads((PARTS / 'img-manifest.json').read_text()).values()}


def symbol(name, sid):
    inner = re.search(r'<svg[^>]*>(.*)</svg>', (PARTS / 'icons' / f'{name}.svg').read_text(), re.S).group(1)
    return f'<symbol id="{sid}" viewBox="0 0 256 256">{inner}</symbol>'


def ic(sid, cls=''):
    return f'<svg class="icon {cls}" aria-hidden="true" focusable="false"><use href="#{sid}"/></svg>'


def go(kind=''):
    """The arrow inside the sun: on hover its outline is drawn from the horizon, then it fills (go--outline: no fill)."""
    return (f'<span class="go{(" " + kind) if kind else ""}" aria-hidden="true"><svg class="go-ring" viewBox="0 0 40 40" focusable="false">'
            '<circle cx="20" cy="20" r="18.6" pathLength="1"/></svg>' + ic('i-go') + '</span>')


GO = go()   # the dot of the "i" rises behind the arrow on hover


LOGO = (PARTS / 'frag-logo.svg').read_text().strip()
LOGO_SYMBOL = '<symbol id="logo-shape" viewBox="0 0 119.912 22">' + re.search(r'<svg[^>]*>(.*)</svg>', LOGO, re.S).group(1) + '</symbol>'
LOGO_PROSURGE = (PARTS / 'frag-prosurge.svg').read_text().strip()
LOGO_IIB = (PARTS / 'frag-iib.svg').read_text().strip()


def logo_letters():
    """The logotype split into its letters (sub-paths), left to right, each with its order in --i."""
    d = re.search(r' d="([^"]+)"', LOGO).group(1)
    subs = ['M' + x for x in re.split(r'\s*M\s*', d) if x.strip()]
    left = lambda sp: min(map(float, re.findall(r'-?\d+\.?\d*', sp)[0::2]))
    return ''.join(f'<path style="--i: {i}" d="{sp}"/>' for i, sp in enumerate(sorted(subs, key=left)))


END_LOGO = '<svg class="end-logo" viewBox="0 0 119.912 22" focusable="false">' + logo_letters() + '</svg>'
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">' + ''.join([
    symbol('arrow-up-right', 'i-go'), symbol('arrow-left', 'i-back'), symbol('copy', 'i-copy'), symbol('check', 'i-check'),
    symbol('x', 'i-close'), symbol('envelope-simple', 'i-mail'), symbol('linkedin-logo', 'i-linkedin'),
    symbol('behance-logo', 'i-behance'), symbol('download-simple', 'i-download'), symbol('list', 'i-menu'),
]) + LOGO_SYMBOL + '</svg>'
EMAIL = 'nicolasbarbosa.us@gmail.com'
CV = '@R/assets/cv/NMB%202025%20CV%20EN%20v3.pdf'
FIGMA = 'https://www.figma.com/deck/A2FLZyFCZUkYItYyTG2Tgn/Portfolio-indepth-aug-25--Copy-?node-id=1-2107&amp;t=LsYBkuOOnqmHxrCe-1'
LOTTIE = '@A/lottie/{}.json'   # the three cover animations, self-hosted (25-dic): nothing on the site loads from Framer
P = '<!-- PROPUESTA DE TEXTO: {} -->'
ES_DRAFT = '<!-- Español: traducción fiel del inglés (aprobada la terminología del punto D) -->'

# ------------------------------------------------------------------ copy
T = {
 'en': dict(
  title='Nicolás Mogollón Barbosa · Visual and AI Designer',
  work_title='Work', soon='Case study coming soon', did='What I did',
  facts=[('9', 'years of experience'), ('5', 'organizations'), ('2', 'languages')],
  now='Bogotá, Colombia', ai_title='AI in my workflow',
  contact_facts='GMT−5 · English and Spanish · Open to full-time roles and freelance projects',
  desc='Nicolás Mogollón Barbosa, visual and brand designer. Campaigns, identities and digital products for MinTIC, Invest in Bogotá, Radio a Domicilio and more.',
  nav_work='WORK', nav_about='SERVICES', services='Services', nav_exp='EXPERIENCE', cta='Let’s talk', menu='Menu',
  other_lang='es', other_short='ES', other_name='Español',
  hint_text='¿Prefieres ver el sitio en español?', hint_btn='Ver en español', hint_close='Cerrar',
  h1a='I LOVE DESIGN', h1b='and I turn that passion into results',
  intro='I’m Nicolás, a visual and AI designer. For nine years I’ve designed identities, campaigns and websites for public programs, universities and brands, including MinTIC, Invest in Bogotá and ReloQuest.',
  work='WORK', view='See the full deck',
  r_art='Art Director', r_vai='Visual and AI Designer', r_dgd='Digital Graphic Designer', r_vec='Visual Experience Coordinator', r_ad='Art Direction',
  s1='Digital Graphic Design', s1t='Developing design concepts that encompass visual identity, color palettes, typography, and visual guidelines.',
  s2='Web Design', s2t='Navigation structure strategies, visual design, mobile device optimization, and style guides.',
  s3='UI Design', s3t='Enhancing the user experience with intuitive interfaces for web and mobile apps.',
  s4='Brand Identity', s4t='Creating brand strategies, including logo design, color schemes, typography, and guidelines.',
  clients='Organizations that trust my work', career='Career path',
  roles=[
   ('Jan 2026 - Current', 'Graphic Designer, Creative', 'ReloQuest', [
      'Redesigned the interface of ReloQuest’s B2C website.',
      'Produce brand videos and now integrate AI video tools into the production workflow.',
      'Design social media graphics as well as digital and print collateral.',
      'Create print pieces such as backdrops, plus mockups that show each design in context.'], None),
   ('Feb 2025 - Jan 2026', 'Visual and AI Designer', 'Invest in Bogotá', [
      'Designed graphic assets for national and international investment promotion events.',
      'Created visual assets for social media campaigns that inform, promote and attract investment to Bogotá, the capital of Colombia.',
      'Implemented AI tools to support the design workflow across the Design department.'], None),
   ('Jan 2023 - Sept 2024', 'Art Director', 'Ondas y Ecos S.A.S.', [
      'Redesigned the company’s visual identity across digital platforms.',
      'Implemented design strategies for web and social media.',
      'Directed the Radio a Domicilio brand narrative, built on closeness and familiarity.'], None),
   ('Nov 2021 - Nov 2022', 'Visual Experience Coordinator', 'Infinited - Area Andina University', [
      'Led cross-functional collaboration between the marketing, design and development teams to deliver campaigns aligned with the university’s goals.',
      'Created interactive content aligned with the brand identity, helping the brand improve and evolve organically.',
      'Prototyped and deployed interfaces optimized for sales funnels.'], None),
   ('Jun 2017 - Aug 2022', 'Digital Graphic Designer', 'Colombian Ministry of ICT (MINTIC)', [
      'Created a wide range of graphic assets for government campaigns, including presentations (PowerPoint/Keynote), social media content, email campaigns, infographics, print materials, custom signage, branded furnishings and other specialty formats.',
      'Translated complex research and economic data into accessible visual materials, backed by international partnerships.',
      'Contributed to strategic planning sessions of the Digital Transformation and Economy departments.'], None),
  ],
  magic="Let’s make magic!", magic_sub='Working together to achieve greatness', cv='Download CV',
  copy='Copy', copied='Copied', copy_aria='Copy email address', close='Close',
  made='Created with passion, love, and design', rights='© 2026 Nicolás Mogollón Barbosa',
  # case study: Invest in Bogotá
  c_title='Invest in Bogotá - Nicolas MB', c_desc='Invest in Bogotá: visual and AI design for the investment promotion agency of Bogotá.',
  c_summary='The investment promotion agency for Bogotá&nbsp;– Region.',
  c_year='YEAR', c_company='COMPANY', c_role='ROLE', c_ind='INDUSTRY', c_srv='SERVICES', c_year_v='Feb 2025 - Jan 2026', c_ind_v='Investment',
  c_reel='SIGO presentation opener: Una idea que nace en Bogotá',
  c_aim='IBB’s aim is to facilitate relevant international investment and attract world-class meetings and events that contribute to the socioeconomic development, competitiveness and quality of life of Bogotá–Region. My role is to develop impactful collateral that builds a strong brand presence and keeps the brand’s narrative coherent.',
  c_obj='Objectives and challenges',
  c_ch=[('A brand to develop', 'IBB was rebranded in the first quarter of 2025, which made it the perfect moment to develop the brand. Through creative work for print, web and social media, the challenge is to preserve the brand while finding new ways to communicate.'),
        ('Keep the graphics sharp', "The biggest challenge is keeping the brand relevant. By researching current trends and styles every day, I keep the brand cohesive while creating content for web, digital and print media."),
        ('Keep evolving', 'Integrate AI tools into the process to reduce production times and to develop products that demand speed, complexity and quality.')],
  c_social='Social media', c_slides='Slides', c_other='Other work',
  alts=['Four social media pieces about Bogotá procurement rules, in red, blue and violet', 'Semana del Emprendedor poster with a Bogotá skyline photo',
        'Invest in Bogotá website pages for events and business guides', 'Presentation slide: Su mejor aliado estratégico',
        'MICE tourism post: En Bogotá, cada evento es una oportunidad', 'Post: Bogotá se vive con propósito, over the Santamaría bullring at night',
        'Convention Bureau call for unique tourism experiences, yellow isometric map', 'ScaleUpBog presentation slide',
        'Economic data slide comparing Colombia with Latin American markets', 'ABC Works for Taxes guide cover on a red circle',
        'Editorial spread with Bogotá cathedral and red circle device',
        'Panoramic view of Bogotá: Monserrate and the eastern hills behind the downtown towers'],
  # case study: Radio a Domicilio (content from the site's CMS; chapter labels are proposals)
  r_title='Radio a Domicilio - Nicolas MB',
  r_desc='Radio a Domicilio: art direction for a radio brand, its website, campaigns and social media.',
  r_summary='Under the slogan “Radio at Home,” we set out to create an authentic, welcoming experience.',
  r_ind_v='Communications', r_year_v='2023-2024',
  chapters_label='Chapters',
  ch_obj='Objectives', ch_proc='Process', ch_res='Results',
  work_rad='Brand, web and campaigns', work_iib='Campaigns, presentations and web', c_aim_label='About the agency',
  r_company='Ondas y Ecos S.A.S.', new_tab='(opens in a new tab)',
  r_obj=[('Modern essence', 'Achieving a balance between an iconic identity and a modern touch that attracts new audiences.'),
         ('Multichannel consistency', 'Designing a visual identity that is adaptable and coherent across all channels.'),
         ('Visual engagement', 'Creating striking graphics that capture attention and keep users engaged on social media.')],
  r_phases=[('Discovery Phase', [('Market and Style Study', 'Researched audience preferences in depth to create an aesthetic that reinvents the legacy of Radio a Domicilio and attracts new listeners.')]),
            ('Design and Development', [('UI/UX Design', 'Designed a clean, intuitive interface with streamlined navigation and engaging visuals.'),
                                        ('Audience and Style Analysis', 'Analyzed how the audience responded to each visual direction to settle the final aesthetic.')]),
            ('Testing and Iteration', [('User Testing', 'Tested the web interface with a controlled group of users before launch to gather feedback on its use and on future features.'),
                                       ('Web Optimization', 'Optimized the interface to improve navigation on desktop and mobile.')])],
  r_results='“Radio a Domicilio” received positive feedback and an exceptional reception within the company. Metrics such as audience retention and participation exceeded expectations in the first three months, driven by an intuitive design and a content offering that connected with listeners of all ages.',
  r_next_label='Next steps',
  r_next=[('Continuous improvements', 'Planning regular updates based on audience feedback and industry trends, always seeking to enhance functionality and listener satisfaction.'),
          ('Expansion', 'Exploring collaborations with podcasting platforms and other media to expand the presence of “Radio a Domicilio” and enrich the listener experience with exclusive content.')],
  r_web='Web', r_banners='HTML5 banners', r_banner='Animated HTML5 banner',
  r_alts=dict(
    campaign='Campaign banner: La radio en casa, a smiling listener with yellow headphones next to the Radio a Domicilio logo',
    studio='A host in a yellow jacket reads a Radio a Domicilio script in the studio, in front of the branded backdrop',
    web='Radio a Domicilio website on a desktop monitor: La casa de todos',
    social='Two social media posts: ¡Súbele el volumen! and El café y la radio van de la mano',
    brand='Brand applications: website, hoodie, business cards and social media posts in yellow and violet',
    headphones='Headphones on a yellow background crossed by a violet stripe'),
 ),
 'es': dict(
  title='Nicolás Mogollón Barbosa · Diseñador visual y de IA',
  work_title='Proyectos', soon='Caso de estudio en preparación', did='Qué hice',
  facts=[('9', 'años de experiencia'), ('5', 'organizaciones'), ('2', 'idiomas')],
  now='Bogotá, Colombia', ai_title='La IA en mi flujo de trabajo',
  contact_facts='GMT−5 · Español e inglés · Disponible para empleo de tiempo completo y proyectos independientes',
  desc='Nicolás Mogollón Barbosa, diseñador visual y de marca. Campañas, identidades y productos digitales para MinTIC, Invest in Bogotá, Radio a Domicilio y más.',
  nav_work='PROYECTOS', nav_about='SERVICIOS', services='Servicios', nav_exp='EXPERIENCIA', cta='Hablemos', menu='Menú',
  other_lang='en', other_short='EN', other_name='English',
  hint_text='Prefer to read this site in English?', hint_btn='View in English', hint_close='Close',
  h1a='AMO EL DISEÑO', h1b='y convierto esa pasión en resultados',
  intro='Soy Nicolás, diseñador visual y de IA. Llevo nueve años diseñando identidades, campañas y sitios web para programas públicos, universidades y marcas, entre ellos MinTIC, Invest in Bogotá y ReloQuest.',
  work='PROYECTOS', view='Ver la presentación completa',
  r_art='Director de arte', r_vai='Diseñador visual y de IA', r_dgd='Diseñador gráfico digital', r_vec='Coordinador de experiencia visual', r_ad='Dirección de arte',
  s1='Diseño gráfico digital', s1t='Desarrollo de conceptos de diseño que abarcan identidad visual, paletas de color, tipografía y lineamientos visuales.',
  s2='Diseño web', s2t='Estrategias de estructura de navegación, diseño visual, optimización para dispositivos móviles y guías de estilo.',
  s3='Diseño UI', s3t='Mejora de la experiencia de usuario con interfaces intuitivas para aplicaciones web y móviles.',
  s4='Identidad de marca', s4t='Creación de estrategias de marca, que incluyen diseño de logotipo, esquemas de color, tipografía y lineamientos.',
  clients='Organizaciones que confían en mi trabajo', career='Trayectoria',
  roles=[
   ('Ene 2026 - Actual', 'Diseñador gráfico, creativo', 'ReloQuest', [
      'Rediseñé la interfaz del sitio web B2C de ReloQuest.',
      'Produzco videos de marca y ahora integro herramientas de video con IA en el flujo de producción.',
      'Diseño piezas gráficas para redes sociales, así como material publicitario digital e impreso.',
      'Creo piezas impresas como <i>backdrops</i>, además de <i>mockups</i> que muestran cada diseño en contexto.'], None),
   ('Feb 2025 - Ene 2026', 'Diseñador visual y de IA', 'Invest in Bogotá', [
      'Diseñé piezas gráficas para eventos nacionales e internacionales de promoción de inversión.',
      'Creé piezas visuales para campañas en redes sociales que informan, promueven y atraen inversión a Bogotá, la capital de Colombia.',
      'Implementé herramientas de IA para apoyar el flujo de trabajo en todo el departamento de Diseño.'], None),
   ('Ene 2023 - Sept 2024', 'Director de arte', 'Ondas y Ecos S.A.S.', [
      'Rediseñé la identidad visual de la empresa en sus plataformas digitales.',
      'Implementé estrategias de diseño para web y redes sociales.',
      'Dirigí la narrativa de la marca Radio a Domicilio, basada en la cercanía y la familiaridad.'], None),
   ('Nov 2021 - Nov 2022', 'Coordinador de experiencia visual', 'Infinited - Universidad del Área Andina', [
      'Lideré la colaboración interdisciplinaria entre los equipos de mercadeo, diseño y desarrollo para entregar campañas alineadas con los objetivos de la universidad.',
      'Creé contenido interactivo alineado con la identidad de marca, que ayudó a la marca a mejorar y evolucionar de forma orgánica.',
      'Prototipé y desplegué interfaces optimizadas para embudos de ventas.'], None),
   ('Jun 2017 - Ago 2022', 'Diseñador gráfico digital', 'Ministerio TIC de Colombia (MINTIC)', [
      'Creé una amplia gama de piezas gráficas para campañas del gobierno, incluyendo presentaciones (PowerPoint/Keynote), contenido para redes sociales, campañas de email, infografías, material impreso, señalética personalizada, mobiliario de marca y otros formatos especiales.',
      'Traduje investigaciones complejas y datos económicos en materiales visuales accesibles, respaldados por alianzas internacionales.',
      'Contribuí a las sesiones de planeación estratégica de los departamentos de Transformación Digital y Economía.'], None),
  ],
  magic='¡Hagamos magia!', magic_sub='Trabajando juntos para lograr grandes cosas', cv='Descargar CV',
  copy='Copiar', copied='Copiado', copy_aria='Copiar correo', close='Cerrar',
  made='Creado con pasión, amor y diseño', rights='© 2026 Nicolás Mogollón Barbosa',
  c_title='Invest in Bogotá - Nicolas MB', c_desc='Invest in Bogotá: diseño visual y con IA para la agencia de promoción de inversión de Bogotá.',
  c_summary='La agencia de promoción de inversión de Bogotá&nbsp;– Región.',
  c_year='AÑO', c_company='EMPRESA', c_role='ROL', c_ind='INDUSTRIA', c_srv='SERVICIOS', c_year_v='Feb 2025 - Ene 2026', c_ind_v='Inversión',
  c_reel='Apertura de la presentación de SIGO: Una idea que nace en Bogotá',
  c_aim='El objetivo de IBB es facilitar inversiones internacionales relevantes y atraer reuniones y eventos de talla mundial que contribuyan al desarrollo socioeconómico, la competitividad y la calidad de vida de Bogotá–Región. Mi labor es desarrollar piezas de impacto que construyan una presencia de marca sólida y mantengan coherente su narrativa.',
  c_obj='Objetivos y retos',
  c_ch=[('Una marca por desarrollar', 'IBB renovó su marca en el primer trimestre de 2025, lo que hizo de este el momento perfecto para desarrollarla. A través de piezas creativas impresas, web y para redes sociales, el reto es preservar la marca mientras se encuentran nuevas formas de comunicar.'),
        ('Mantener gráficas impecables', 'El mayor reto es mantener la marca vigente. Investigando cada día tendencias y estilos actuales, mantengo la cohesión de la marca mientras creo contenido para medios web, digitales e impresos.'),
        ('Seguir evolucionando', 'Integrar herramientas de IA al proceso para reducir los tiempos de producción y desarrollar productos que exigen velocidad, complejidad y calidad.')],
  c_social='Redes sociales', c_slides='Diapositivas', c_other='Otros proyectos',
  alts=['Cuatro piezas para redes sociales sobre las reglas de contratación de Bogotá, en rojo, azul y violeta', 'Afiche de la Semana del Emprendedor con el skyline de Bogotá',
        'Páginas del sitio web de Invest in Bogotá para eventos y guías de negocios', 'Diapositiva: Su mejor aliado estratégico',
        'Post de turismo MICE: En Bogotá, cada evento es una oportunidad', 'Post: Bogotá se vive con propósito, sobre la plaza de toros La Santamaría de noche',
        'Convocatoria del Convention Bureau para experiencias turísticas únicas, mapa isométrico amarillo', 'Diapositiva de la presentación de ScaleUpBog',
        'Diapositiva con datos económicos que compara a Colombia con mercados latinoamericanos', 'Portada de la guía ABC Obras por Impuestos sobre un círculo rojo',
        'Doble página editorial con la catedral de Bogotá y el círculo rojo',
        'Panorámica de Bogotá: Monserrate y los cerros orientales detrás de las torres del centro'],
  r_title='Radio a Domicilio - Nicolas MB',
  r_desc='Radio a Domicilio: dirección de arte para una marca de radio, su sitio web, campañas y redes sociales.',
  r_summary='Bajo el lema “Radio a Domicilio”, buscamos crear una experiencia auténtica y acogedora.',
  r_ind_v='Comunicaciones', r_year_v='2023-2024',
  chapters_label='Capítulos',
  ch_obj='Objetivos', ch_proc='Proceso', ch_res='Resultados',
  work_rad='Marca, web y campañas', work_iib='Campañas, presentaciones y web', c_aim_label='Sobre la agencia',
  r_company='Ondas y Ecos S.A.S.', new_tab='(se abre en una pestaña nueva)',
  r_obj=[('Esencia moderna', 'Lograr un equilibrio entre una identidad icónica y un toque moderno que atraiga nuevas audiencias.'),
         ('Coherencia multicanal', 'Diseñar una identidad visual adaptable y coherente en todos los canales.'),
         ('Conexión visual', 'Crear gráficas llamativas que capten la atención y retengan a los usuarios en redes sociales.')],
  r_phases=[('Fase de descubrimiento', [('Estudio de mercado y estilo', 'Investigué a fondo las preferencias de la audiencia para crear una estética que reinventara el legado de Radio a Domicilio y atrajera nuevos oyentes.')]),
            ('Diseño y desarrollo', [('Diseño UI/UX', 'Diseñé una interfaz limpia e intuitiva, con navegación simplificada y visuales atractivos.'),
                                     ('Análisis de audiencia y estilo', 'Analicé cómo respondía la audiencia a cada dirección visual para definir la estética final.')]),
            ('Pruebas e iteración', [('Pruebas con usuarios', 'Probé la interfaz web con un grupo controlado de usuarios antes del lanzamiento para recoger comentarios sobre su uso y sobre funciones futuras.'),
                                     ('Optimización web', 'Optimicé la interfaz para mejorar la navegación en computador y celular.')])],
  r_results='“Radio a Domicilio” recibió comentarios positivos y una acogida excepcional en la empresa. Métricas como la retención y la participación de la audiencia superaron las expectativas en los primeros tres meses, impulsadas por un diseño intuitivo y una oferta de contenido que conectó con oyentes de todas las edades.',
  r_next_label='Próximos pasos',
  r_next=[('Mejoras continuas', 'Planear actualizaciones periódicas basadas en los comentarios de la audiencia y las tendencias del sector, buscando siempre mejorar la funcionalidad y la satisfacción de los oyentes.'),
          ('Expansión', 'Explorar colaboraciones con plataformas de pódcast y otros medios para ampliar la presencia de “Radio a Domicilio” y enriquecer la experiencia de los oyentes con contenido exclusivo.')],
  r_web='Web', r_banners='Banners HTML5', r_banner='Banner HTML5 animado',
  r_alts=dict(
    campaign='Banner de campaña: La radio en casa, una oyente sonriente con audífonos amarillos junto al logo de Radio a Domicilio',
    studio='Un locutor con chaqueta amarilla lee un guion de Radio a Domicilio en el estudio, frente al backdrop de la marca',
    web='Sitio web de Radio a Domicilio en un monitor de escritorio: La casa de todos',
    social='Dos piezas para redes sociales: ¡Súbele el volumen! y El café y la radio van de la mano',
    brand='Aplicaciones de marca: sitio web, buzo, tarjetas de presentación y piezas para redes sociales en amarillo y violeta',
    headphones='Audífonos sobre un fondo amarillo atravesado por una franja violeta'),
 ),
}

# The six projects. Colours are sampled from each project's own material; Vende Digital stays neutral
# until its cover can be checked (its only cover is the Lottie animation on Framer).
PROJECTS = [
    dict(slug='radio-a-domicilio', title='Radio a Domicilio', role='r_art', lottie='LzoOJsiAnZTMUyRsHiyCzTp4XY', poster='rad-brand', client='#ffc845', shape='arch'),
    dict(slug='invest-in-bogota', title='Invest in Bogotá', role='r_vai', lottie='xMkFo0SEeC5T5e9mvolD6PBvXW8', poster='iib-social-grid', client='#ef491f', shape='circle'),
    dict(slug='vende-digital', title='Vende Digital', role='r_dgd', lottie='opJXddsePYvkvZBgp7zGeH5vII8', poster='vd-key-visual', client='oklch(0.8 0.035 278)', shape='wide'),
    dict(slug='infinited', title='Infinited', role='r_vec', img='infinited-cover', client='#1fc8c8', shape='square'),
    dict(slug='col40-2018', title='Colombia 4.0 (2018)', role='r_dgd', img='col40-cover', client='#ff6a00', shape='bowl'),
    dict(slug='pro-surge-ja', title='Pro Surge JA', role='r_ad', img='prosurge-cover', client='#4a63ff', shape='band'),
]
PJ = {p['slug']: p for p in PROJECTS}
# Own products live in their own home section ("Product design"), not in the client grid.
PJ['colombia-tech-week'] = dict(slug='colombia-tech-week', title='Colombia Tech Week & AI Summit', role='r_vai', img='ctw-cover', client='#96e631', shape='square')
PJ['deck-randomizer'] = dict(slug='deck-randomizer', title='Deck Text Randomizer', img='dtr-still', client='#e5b100')
PJ['mirror-os'] = dict(slug='mirror-os', title='MirrorOS', img='mir-card-sky', img_small='mir-card-duo', client='#ff7a45')


# ------------------------------------------------------------------ images (self-hosted WebP, responsive)
def pic(name, sizes, alt='', cls='', eager=False):
    m = MANIFEST[name]
    if 'file' in m:   # vector
        return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="@A/img/{m["file"]}" alt="{alt}" loading="lazy" decoding="async">'
    ws = m['sizes']
    w = ws[-1]
    h = round(m['h'] * w / m['w'])
    srcset = ', '.join(f'@A/img/{name}-{s}.webp {s}w' for s in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="@A/img/{name}-{ws[min(1, len(ws) - 1)]}.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load} decoding="async">'


# ------------------------------------------------------------------ partials
def head(lang, title, desc, alternates):
    alt = ''.join(f'\n  <link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in alternates)
    canonical = dict(alternates)[lang]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#f6f7fd">
  <link rel="canonical" href="{canonical}">{alt}
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_CO'}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE}assets/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Nicolás Mogollón Barbosa, Visual and AI Designer">
  <meta name="twitter:image" content="{BASE}assets/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <link rel="icon" href="@A/img/favicon-light.png" media="(prefers-color-scheme: light)">
  <link rel="icon" href="@A/img/favicon-dark.png" media="(prefers-color-scheme: dark)">
  <meta name="color-scheme" content="light">
  <link rel="apple-touch-icon" href="@A/img/apple-touch-icon.png">
  <link rel="preload" as="font" type="font/woff2" crossorigin href="@A/fonts/clash-display-@W.woff2">
  <link rel="preload" as="font" type="font/woff2" crossorigin href="@A/fonts/albert-sans-400.woff2">
  <link rel="stylesheet" href="@A/site.css?v={ASSET_V}">
  <script src="@A/site.js?v={ASSET_V}" defer></script>
  <script type="speculationrules">{{"prerender":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":"/*.pdf"}}}},{{"not":{{"selector_matches":"[target=_blank]"}}}}]}},"eagerness":"moderate"}}]}}</script>
</head>'''


def lang_link(t, href, cls='lang-switch', full=False):
    label = t['other_name'] if full else t['other_short']
    aria = '' if full else f' aria-label="{t["other_name"]}"'
    return f'<a class="{cls}" href="{href}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}"{aria} data-lang-switch>{label}</a>'


def header(t, home, other):
    return f'''
  <header class="site-header" data-header>
    <div class="wrap header-inner">
      <a class="brand" href="{home}" aria-label="Nicolas MB"><svg class="brand-halo" viewBox="0 0 119.912 22" aria-hidden="true" focusable="false"><use href="#logo-shape"/></svg>{LOGO}</a>
      <nav class="nav" aria-label="Primary">
        <ul class="nav-links">
          <li><a href="{home}#work">{t['nav_work']}</a></li>
          <li><a href="{home}#about">{t['nav_about']}</a></li>
          <li><a href="{home}#experience">{t['nav_exp']}</a></li>
        </ul>
        {lang_link(t, other)}
        <a class="btn btn--sun" href="{home}#contact" data-contact>{t['cta']} {GO}</a>
      </nav>
      <div class="header-tools">
        {lang_link(t, other)}
        <button class="menu-toggle" type="button" popovertarget="menu" aria-controls="menu" aria-expanded="false" aria-label="{t['menu']}">{ic('i-menu')}</button>
      </div>
    </div>
  </header>

  <div id="menu" class="menu" popover>
    <ul>
      <li><a href="{home}#work">{t['nav_work']}</a></li>
      <li><a href="{home}#about">{t['nav_about']}</a></li>
      <li><a href="{home}#experience">{t['nav_exp']}</a></li>
    </ul>
    <a class="btn btn--sun btn--lg" href="{home}#contact" data-contact>{t['cta']} {GO}</a>
  </div>'''


def hint(t, other):
    return f'''
  <div class="lang-hint" lang="{t['other_lang']}" data-lang-hint="{t['other_lang']}" role="region" aria-label="{t['other_name']}" hidden>
    <span>{t['hint_text']}</span>
    <a class="btn btn--sun" href="{other}" hreflang="{t['other_lang']}" data-lang-switch>{t['hint_btn']}</a>
    <button class="x" type="button" data-dismiss aria-label="{t['hint_close']}">{ic('i-close')}</button>
  </div>'''


def email_row(t):
    return f'''<div class="email-row">
          <span class="email-address">{EMAIL}</span>
          <button class="btn copy-btn" type="button" data-copy="{EMAIL}" aria-label="{t['copy_aria']}">
            <span class="when-idle">{ic('i-copy')} {t['copy']}</span>
            <span class="when-done">{ic('i-check')} {t['copied']}</span>
          </button>
          <span class="sr-only" role="status" data-copy-status></span>
        </div>'''


def socials(t):
    nt = t['new_tab']   # links that open a new tab say so to screen readers (W3C technique G201)
    return f'''<ul class="socials">
          <li><a href="https://www.linkedin.com/in/nicolasmb" target="_blank" rel="noopener" aria-label="LinkedIn {nt}">{ic('i-linkedin')}</a></li>
          <li><a href="https://www.behance.net/NicolasMB" target="_blank" rel="noopener" aria-label="Behance {nt}">{ic('i-behance')}</a></li>
        </ul>'''


def sheet(t):
    return f'''
  <dialog id="contact-sheet" class="sheet" aria-labelledby="sheet-title">
    <div class="sheet-inner">
      <button class="sheet-close" type="button" data-close aria-label="{t['close']}">{ic('i-close')}</button>
      <div class="sky"><span class="sun" aria-hidden="true"></span><h2 id="sheet-title" class="rise sheet-title">{t['magic']}</h2></div>
      <span class="horizon horizon--night horizon--sun" style="margin-inline:0" aria-hidden="true"></span>
      <p class="contact-sub">{t['magic_sub']}</p>
      {email_row(t)}
      <div class="sheet-actions">
        <a class="btn btn--sun btn--lg" href="mailto:{EMAIL}">{t['cta']} {GO}</a>
        <a class="btn btn--line btn--lg" href="{CV}" target="_blank" rel="noopener">{t['cv']}<span class="sr-only"> {t['new_tab']}</span> {ic('i-download')}</a>
      </div>
      {socials(t)}
    </div>
  </dialog>'''


def footer(t, other):
    return f'''
  <footer id="contact" class="contact is-night">
    <div class="wrap">
      <div class="sky"><h2 class="rise contact-title">{t['magic']}</h2></div>
      <span class="horizon" aria-hidden="true"></span>
      <p class="contact-sub">{t['magic_sub']}</p>
      {P.format('a-v3: zona horaria, idiomas y disponibilidad (sin la ciudad, 2026-11-26; confirmar la disponibilidad)')}
      <p class="contact-facts">{t['contact_facts']}</p>
      {email_row(t)}
      <div class="contact-actions">
        <div class="cta-group">
          <a class="btn btn--sun btn--lg" href="mailto:{EMAIL}">{t['cta']} {GO}</a>
          <a class="btn btn--line btn--lg" href="{CV}" target="_blank" rel="noopener">{t['cv']}<span class="sr-only"> {t['new_tab']}</span> {ic('i-download')}</a>
        </div>
        {socials(t)}
      </div>
      <div class="footer-bar">
        <p>{t['made']} <span class="heart">♥</span></p>
        <div class="footer-end">
          {lang_link(t, other, full=True)}
          <a href="https://www.be.net/nicolasmb">{t['rights']}</a>
        </div>
      </div>
    </div>
    <div class="end-mark" aria-hidden="true" data-reveal>{END_LOGO}</div>
  </footer>'''


def cover(p, sizes):
    """The media of a project: its Lottie cover (with a local poster underneath) or a local image."""
    if p.get('lottie'):
        poster = pic(p['poster'], sizes, cls='poster') if p.get('poster') else ''
        return f' data-lottie="{LOTTIE.format(p["lottie"])}"', poster
    return '', pic(p['img'], sizes)


CARD_SHAPES = {   # projects with a case study (the shapes are kept for reference; cards no longer show them)
    'radio-a-domicilio': ('#ffc845', '<path class="s" d="M96 120a24 24 0 0 1 48 0"/><path class="s" d="M66 120a54 54 0 0 1 108 0"/><path class="s" d="M36 120a84 84 0 0 1 168 0"/>'),
    'invest-in-bogota': ('#ef491f', '<circle cx="120" cy="120" r="84"/>'),
    'vende-digital': ('#ff00bc', '<path class="s s--thin" d="M30 106L120 32L210 106"/><circle cx="30" cy="106" r="13"/><circle cx="120" cy="32" r="18"/><circle cx="210" cy="106" r="13"/>'),
    'infinited': ('#2ccfc7', '<circle class="s" cx="84" cy="74" r="36"/><circle class="s" cx="156" cy="74" r="36"/>'),
    'pro-surge-ja': ('#ff4848', '<path d="M54 120L118 0H158L94 120Z"/><path d="M124 120L188 0H228L164 120Z"/>'),
    'deck-randomizer': ('#e5b100', ''),
    'mirror-os': ('#ff7a45', ''),
    'colombia-tech-week': ('#96e631', ''),
    'col40-2018': ('#ff66f0', '<path d="M36 120A84 84 0 0 1 204 120H168A48 48 0 0 0 72 120Z"/><circle cx="120" cy="104" r="16"/>'),
}


def card_kind(t, slug):
    """One line per card: what the work was and when (instead of the role, which lives in the case study)."""
    lang = 'es' if t['other_lang'] == 'en' else 'en'
    return {'radio-a-domicilio': f"{t['work_rad']} · 2023–2024", 'invest-in-bogota': f"{t['work_iib']} · 2025",
            'vende-digital': f"{VD[lang]['work']} · 2022", 'infinited': f"{INF[lang]['work']} · 2021–2022",
            'pro-surge-ja': f"{PS[lang]['work']} · 2023", 'col40-2018': f"{COL[lang]['work']} · 2018",
            'colombia-tech-week': f"{CTW[lang]['work']} · {CTW[lang]['year']}", 'deck-randomizer': DTR[lang]['card'], 'mirror-os': MIR[lang]['card']}[slug]


def project(t, home, slug, cls='', sizes='(max-width: 760px) 100vw, 58vw', small=False):
    p = PJ[slug]
    if small and p.get('img_small'): p = {**p, 'img': p['img_small']}
    attrs, media = cover(p, sizes)
    shape = ''   # the client's shape no longer rises on hover (owner, 2026-11-26): the arrow is enough
    live = slug in CARD_SHAPES
    open_, close = (f'<a class="project-link" href="{home}{slug}/">', '</a>') if live else ('<div class="project-link project-link--soon">', '</div>')
    arrow = f'<span class="card-go">{go("go--sun")}</span>' if live else ''
    return f'''
          <li class="project {cls}">
            {open_}
              <div class="project-media"{attrs}>{media}{shape}{arrow}</div>
              <div class="project-meta">
                <h3 class="project-title">{p['title']}</h3>
                <p class="project-role">{card_kind(t, slug)}</p>
              </div>
            {close}
          </li>'''


def work_grid(t, home):
    """Seven projects in three rows: 7+5, 5+7 and three thirds (owner, 27-dic)."""
    narrow, third = '(max-width: 760px) 100vw, 42vw', '(max-width: 760px) 100vw, 34vw'
    return '<ul class="grid projects">' + \
        project(t, home, 'radio-a-domicilio') + \
        project(t, home, 'invest-in-bogota', 'project--narrow', narrow) + \
        project(t, home, 'colombia-tech-week', 'project--narrow', '(max-width: 760px) 100vw, 50vw') + \
        project(t, home, 'vende-digital') + \
        project(t, home, 'infinited', 'project--third project--square', third) + \
        project(t, home, 'col40-2018', 'project--third project--square', third) + \
        project(t, home, 'pro-surge-ja', 'project--third', '(max-width: 760px) 100vw, 50vw') + '''
        </ul>'''


def work_plates(t, home):
    """Alternative A: art direction per project. Each project gets its client's colour, a shape from
    the logotype's vocabulary (arch, dot, line) and its own place in an asymmetric composition."""
    sizes = {'arch': '(max-width: 760px) 100vw, 40vw', 'circle': '(max-width: 760px) 100vw, 40vw', 'wide': '(max-width: 760px) 100vw, 90vw',
             'square': '(max-width: 760px) 100vw, 33vw', 'bowl': '(max-width: 760px) 100vw, 40vw', 'band': '100vw'}
    out = []
    for i, p in enumerate(PROJECTS, 1):
        attrs, media = cover(p, sizes[p['shape']])
        out.append(f'''
          <li class="plate plate--{p['shape']}" style="--client: {p['client']}">
            <a class="plate-link" href="{home}{p['slug']}/">
              <div class="plate-media"><div class="project-media"{attrs}>{media}</div></div>
              <div class="plate-text">
                <span class="plate-no" aria-hidden="true">{i:02d}</span>
                <h3 class="plate-title">{p['title']}</h3>
                <p class="project-role">{t[p['role']]}</p>
              </div>
            </a>
          </li>''')
    return '<ol class="plates">' + ''.join(out) + '\n        </ol>'


GREASE = '<svg class="grease" viewBox="0 0 200 140" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path pathLength="1" d="M30 26C62 6 142 4 178 24S204 104 160 124 40 138 14 104 6 44 44 22 92 8 112 10"/></svg>'


def work_sheet(t, home):
    """Alternative B: a contact sheet. The projects are frames on strips of film (continuity with the
    deck and the contact section). Hovering a frame brings it to full colour and circles it in grease pencil."""
    out = []
    for i, p in enumerate(PROJECTS, 1):
        attrs, media = cover(p, '(max-width: 600px) 100vw, (max-width: 1080px) 50vw, 33vw')
        out.append(f'''
          <li class="frame">
            <a class="frame-link" href="{home}{p['slug']}/">
              <div class="frame-strip">
                <div class="project-media frame-media"{attrs}>{media}</div>
                <span class="frame-edge" aria-hidden="true"><span>NMB&ensp;{i:02d}</span><span>&#9656;&ensp;{i}A</span></span>
                {GREASE}
              </div>
              <div class="project-meta">
                <h3 class="project-title">{p['title']}</h3>
                <p class="project-role">{t[p['role']]}</p>
              </div>
            </a>
          </li>''')
    return '<ol class="contact-sheet">' + ''.join(out) + '\n        </ol>'


def work_tiles(t, home):
    """Alternative C, fusion: the current indigo section with B's balanced grid (three equal frames per row,
    less scroll) and B's colour reveal. The hand-drawn circle becomes the brand's geometry: each row sits on
    one continuous horizon; on hover the frame's stretch of it lights up and the sun rises at its end."""
    out = []
    for p in PROJECTS:
        attrs, media = cover(p, '(max-width: 600px) 100vw, (max-width: 1080px) 50vw, 33vw')
        out.append(f'''
          <li class="tile">
            <a class="project-link tile-link" href="{home}{p['slug']}/">
              <div class="project-media tile-media"{attrs}>{media}<span class="card-go">{go('go--sun')}</span></div>
              <span class="tile-line" aria-hidden="true"></span>
              <div class="project-meta tile-meta">
                <h3 class="project-title">{p['title']}</h3>
                <p class="project-role">{t[p['role']]}</p>
              </div>
            </a>
          </li>''')
    return '<ul class="tiles">' + ''.join(out) + '\n        </ul>'


from review import REVIEW, APPLIED
from projects import CTW, VD, INF, PS, COL, VD_DATA, VD_CHART, VD_SOURCE_URL, DTR, DTR_URL, DTR_MODES, DTR_PREVIEW, DTR_TITLES, DTR_BANKS, DTR_LOREM_CLICHES, MIR, SCRIPTS, SCRIPT_KIND


def mark_review(html):
    """Style review: put <!-- PROPUESTA DE TEXTO R<n>: ... --> right before each reviewed text (never inside a tag)."""
    for n, where, en_old, en_new, es_old, es_new, why in REVIEW:
        if n in APPLIED:
            continue
        for old, new in ((en_old, en_new), (es_old, es_new)):
            if not old:
                continue
            start = 1 if old.startswith('>') else 0
            i = html.find(old)
            while i != -1 and html.rfind('<', 0, i + start) > html.rfind('>', 0, i + start):
                i = html.find(old, i + 1)   # inside a tag (e.g. an attribute): look further
            if i != -1:
                i += start
                html = html[:i] + f'<!-- PROPUESTA DE TEXTO R{n}: {new} -->' + html[i:]
    return html


def page(lang, depth, body, title, desc, alternates, body_cls='', robots=None, absolute=False):
    up = ABS_ROOT if (absolute and ABS_ROOT) else '../' * depth
    cls = f' class="{body_cls}"' if body_cls else ''
    html = head(lang, title, desc, alternates) + f'\n<body{cls}>\n  ' + SPRITE + body + \
        '\n  <div class="vt-horizon" aria-hidden="true"></div>\n</body>\n</html>\n'
    if body_cls == 'page-night':
        html = html.replace('<meta name="theme-color" content="#f6f7fd">', '<meta name="theme-color" content="#101025">')
    if robots:
        html = html.replace('  <link rel="canonical"', f'  <meta name="robots" content="{robots}">\n  <link rel="canonical"', 1)
    html = html.replace('clash-display-@W', 'clash-display-600' if 'page-chapters' in body_cls else 'clash-display-700')
    html = html.replace('@A/', up + 'assets/').replace('@R/', up + REPO_FROM_SITE).replace('@H/', up or './')
    html = mark_review(html)
    if LINK_INDEX:
        html = re.sub(r'href="(\.\.?/(?:[^"#:]*/)?)(#[^"]*)?"', lambda m: f'href="{m.group(1)}index.html{m.group(2) or ""}"', html)
    if PUBLISH:   # the notes for the owner stay in the repository
        html = re.sub(r'[ \t]*<!--(?!\[if).*?-->[ \t]*\n?', lambda m: '\n' if m[0].endswith('\n') and not m[0].startswith((' ', '\t')) else '', html, flags=re.S)
    return html


def roles_html(t):
    out = []
    for n, (dates, title, place, points, note) in enumerate(t['roles']):
        pts = ''.join(f'\n                  <li>{p}</li>' for p in points)
        out.append(f'''
          <li class="role">
            <p class="role-dates">{dates}</p>
            <div>
              <h3 class="role-title">{title}</h3>
              <p class="role-place">{place}</p>
              <details class="role-more"{' open' if n == 0 else ''}>
                <summary>{t['did']}<span class="sr-only">: {title}, {place}</span></summary>
                <ul class="points">{pts}
                </ul>
              </details>
            </div>
          </li>''')
    return ''.join(out)


# ------------------------------------------------------------------ HOME
def home(lang, variant='grid'):
    t = T[lang]
    h = '@H/' if lang == 'en' else '@H/es/'
    other = '@H/es/' if lang == 'en' else '@H/'
    note = ES_DRAFT if lang == 'es' else ''
    work_cls, work_list = {
        'grid': ('work is-night', work_grid(t, h)),
        'plates': ('work work--plates is-night', work_plates(t, h)),
        'sheet': ('work work--sheet is-night', work_sheet(t, h)),
        'tiles': ('work work--tiles is-night', work_tiles(t, h)),
    }[variant]
    proto = '' if variant == 'grid' else '\n  <!-- PROTOTIPO: alternativa ' + {'plates': 'A, dirección de arte por proyecto', 'sheet': 'B, hoja de contactos', 'tiles': 'C, fusión (grilla de B + marca)'}[variant] + '. Solo cambia la sección de proyectos. -->'
    body = proto + hint(t, other) + header(t, h, other) + sheet(t) + f'''

  <main>{note}
    <section class="hero">
      <div class="wrap">
        <h1 class="hero-title">
          <span class="sky"><span class="sun" aria-hidden="true"></span><span class="rise"><span class="hero-a display-1">{t['h1a']}</span> <span class="hero-b lede">{t['h1b']}</span></span></span>
          <span class="horizon horizon--sun" aria-hidden="true"></span>
        </h1>
        <div class="hero-below">
          {P.format('a-v3: texto de apoyo nuevo (sin la ciudad, 2026-11-26). Las tres cifras pasaron a Experiencia (27-nov). Ver redesign/a-v3/CAMBIOS.md')}
          <div class="hero-lead">
            <p class="hero-intro body-lg">{t['intro']}</p>
          </div>
        </div>
      </div>
    </section>

    <section id="work" class="{work_cls}" aria-labelledby="work-title">
      <div class="wrap">
        <div class="titled">
          {P.format('a-v3: título "Work" sin mayúsculas sostenidas; cada tarjeta dice el tipo de trabajo y el año; "See the full deck" reemplaza "View portfolio"')}
          <div class="sky"><h2 id="work-title" class="rise display-2">{t['work_title']}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
        </div>
        {work_list}

        <a class="view-all" href="{FIGMA}">
          <span>{t['view']}</span>
          {go('go--sun')}
        </a>
      </div>
    </section>

    {products_section(lang, t, h)}

    <section id="about" class="about">
      <div class="wrap">
        <div class="titled">
          <div class="sky"><h2 class="rise display-2">{t['services']}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
        </div>
        <ul class="svc">''' + ''.join(f'''
          <li class="svc-item">
            <h3 class="svc-title">{t[k]}</h3>
            <p class="svc-text">{t[k + 't']}</p>
          </li>''' for k in ('s1', 's2', 's3', 's4')) + f'''
        </ul>
      </div>
      {P.format('27-nov: el dueño quitó el bloque "AI in my workflow" / "La IA en mi flujo de trabajo" del inicio')}
      <div class="clients is-night">
        <div class="wrap">
          <h2 class="clients-title">{t['clients']}</h2>
          <ul class="client-list">
            <li><img class="client-logo client-logo--tall" src="@A/img/logo-mintic.svg" width="512" height="110" alt="MinTIC" loading="lazy" decoding="async"></li>
            <li><img class="client-logo" src="@A/img/logo-areandina.svg" width="137" height="32" alt="Areandina" loading="lazy" decoding="async"></li>
            <li><img class="client-logo client-logo--tall" src="@A/img/logo-ean.svg" width="138" height="32" alt="EAN" loading="lazy" decoding="async"></li>
            <li>{LOGO_PROSURGE}</li>
            <li>{LOGO_IIB}</li>
          </ul>
        </div>
      </div>
    </section>

    <section id="experience" class="experience" aria-labelledby="exp-title">
      <div class="wrap grid">
        <div class="exp-head titled">
          <div class="sky"><h2 id="exp-title" class="rise display-2" style="padding-bottom:.16em">{t['career']}</h2></div>
          <span class="horizon" style="margin-inline:0" aria-hidden="true"></span>
          {P.format('Las tres cifras (9 años, 5 organizaciones, 2 idiomas) vienen del hero: se muestran cuando el visitante ya vio el trabajo y quiere saber de él (dueño, 27-nov)')}
          <dl class="me-facts">{''.join(f'<div><dt>{lab}</dt><dd>{num}</dd></div>' for num, lab in t['facts'])}</dl>
        </div>
        {P.format('a-v3: rótulo nuevo "What I did" / "Qué hice" para abrir las viñetas de cada cargo')}
        <ol class="roles">{roles_html(t)}
        </ol>
      </div>
    </section>
  </main>
''' + footer(t, other)
    alts = [('en', BASE), ('es', BASE + 'es/'), ('x-default', BASE)]
    if variant != 'grid':
        return page(lang, 1, body, t['title'], t['desc'], alts, robots='noindex')
    person = json.dumps({'@context': 'https://schema.org', '@type': 'Person', 'name': 'Nicolás Mogollón Barbosa', 'url': BASE,
                         'jobTitle': T[lang]['r_vai'], 'email': 'mailto:' + EMAIL, 'knowsLanguage': ['es', 'en'],
                         'worksFor': {'@type': 'Organization', 'name': 'ReloQuest'},
                         'sameAs': ['https://www.linkedin.com/in/nicolasmb', 'https://www.behance.net/NicolasMB']}, ensure_ascii=False)
    html = page(lang, 0 if lang == 'en' else 1, body, t['title'], t['desc'], alts)
    return html.replace('</head>', f'  <script type="application/ld+json">{person}</script>\n</head>', 1)


# ------------------------------------------------------------------ CASE STUDIES
# Each project has its own structure (each project is different), but they share a family:
# the same cover (title on the horizon + short description + Year / Company / Role), type, horizon and frames.
BANNERS = [('300x600', 300, 600), ('160x600', 160, 600), ('300x250', 300, 250), ('320x50', 320, 50), ('930x180', 930, 180)]
BEHANCE = {'radio-a-domicilio': 'https://www.behance.net/gallery/190745145/Radio-a-Domicilio',
           'invest-in-bogota': 'https://www.behance.net/gallery/230400817/Invest-in-Bogota'}


def jrow(items, cls=''):
    """A justified row: every image keeps its own proportions and all share one height (no cropping).
    Each figure grows in proportion to its aspect ratio. On phones the row wraps into two columns."""
    total = sum(MANIFEST[n]['w'] / MANIFEST[n]['h'] for n, _ in items)
    figs = ''.join(f'''<figure style="--ar: {MANIFEST[n]['w'] / MANIFEST[n]['h']:.4f}">{pic(n, f"(max-width: 760px) 50vw, {round(100 * MANIFEST[n]['w'] / MANIFEST[n]['h'] / total)}vw", alt)}</figure>''' for n, alt in items)
    if not cls and len(items) >= 3: cls = 'jrow--posts'   # rows of three or more pieces: two columns on phones
    return f'<div class="jrow{(" " + cls) if cls else ""}">{figs}</div>'


def fig(name, cls, sizes, alt):
    c = f' class="{cls}"' if cls else ''
    return f'<figure{c}>{pic(name, sizes, alt)}</figure>'


def behance_link(t, slug):
    return f'<a class="behance-link" href="{BEHANCE[slug]}" target="_blank" rel="noopener">{ic("i-behance")} Behance<span class="sr-only"> {t["new_tab"]}</span> {go("go--outline")}</a>'


def objectives_html(items):
    return '<ol class="objectives">' + ''.join(f'''
            <li class="objective"><h3>{hd}</h3><p>{p}</p></li>''' for hd, p in items) + '\n          </ol>'


def case_cover(t, h, title, shape, desc, facts, media, sun=False, stage=''):
    """The cover every project shares: back link, title rising from the horizon beside the client's shape,
    a short description, Year / Company / Role, and the opening image."""
    note = ''
    return f'''
    <section class="case-hero chapter-cover{' chapter-cover--sun' if sun else ''} is-night tone-night">
      <div class="wrap">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1 class="title-lg">
          <span class="sky">{shape}<span class="rise">{title}</span></span>
        </h1>
        <span class="horizon horizon--sun" aria-hidden="true"></span>
        <p class="case-desc">{desc}</p>
        {note}
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{facts[0]}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{facts[1]}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{facts[2]}</dd></div>
        </dl>
      </div>
    </section>
    <div class="cover-stage{(" cover-stage--" + stage) if stage else ""} is-night tone-night"><div class="wrap cover-wrap">{media}</div></div>'''


# "Other work" links to the next two projects in this order, so every project appears exactly twice.
WORK_ORDER = ['radio-a-domicilio', 'invest-in-bogota', 'colombia-tech-week', 'vende-digital', 'infinited', 'col40-2018', 'pro-surge-ja', 'deck-randomizer'] + (['mirror-os'] if SHOW_MIRROR else [])


def other_work(t, h, slug):
    i = WORK_ORDER.index(slug) if slug in WORK_ORDER else -1
    nxt = [WORK_ORDER[(i + k) % len(WORK_ORDER)] for k in (1, 2)]
    others = ''.join(project(t, h, s, 'project--square' if s in ('infinited', 'col40-2018') else '', '(max-width: 760px) 100vw, 50vw', small=True) for s in nxt)
    return f'''
    <section class="other-work is-night" aria-labelledby="other-title">
      <div class="wrap">
        <div class="titled">
          <div class="sky"><h2 id="other-title" class="rise display-2" style="padding-bottom:.16em">{t['c_other']}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
        </div>
        <ul class="grid projects">{others}
        </ul>
      </div>
    </section>'''


def case_shell(lang, slug, meta, client, client_ink, main_html, own=None, robots=None):
    """`own`: name of the stylesheet and script that only this case loads (assets/<own>.css and .js)."""
    t = dict(T[lang], _lang=lang)
    depth = 1 if lang == 'en' else 2
    h = '@H/' if lang == 'en' else '@H/es/'
    other = f'@H/es/{slug}/' if lang == 'en' else f'@H/{slug}/'
    note = ES_DRAFT if lang == 'es' else ''
    body = hint(t, other) + header(t, h, other) + sheet(t) + f'''

  <main style="--client: {client}; --client-ink: {client_ink}">{note}{main_html(t, h)}
  </main>
''' + footer(t, other)
    alts = [('en', BASE + f'{slug}/'), ('es', BASE + f'es/{slug}/'), ('x-default', BASE + f'{slug}/')]
    url = dict(alts)[lang]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CreativeWork', 'name': PJ[slug]['title'], 'description': meta(t)[1], 'url': url, 'inLanguage': lang,
         'author': {'@type': 'Person', 'name': 'Nicolás Mogollón Barbosa', 'url': BASE}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['work_title'], 'item': BASE + ('' if lang == 'en' else 'es/')},
            {'@type': 'ListItem', 'position': 2, 'name': PJ[slug]['title'], 'item': url}]}]}, ensure_ascii=False)
    html = page(lang, depth, body, meta(t)[0], meta(t)[1], alts, 'page-chapters', robots=robots)
    if own:
        up = '../' * depth + 'assets/'
        v = lambda f: hashlib.sha1((OUT / 'assets' / f).read_bytes()).hexdigest()[:10]
        html = html.replace('</head>', f'''  <link rel="preload" as="font" type="font/woff2" crossorigin href="{up}fonts/clash-display-700.woff2">
  <link rel="stylesheet" href="{up}{own}.css?v={v(own + '.css')}">
  <script src="{up}{own}.js?v={v(own + '.js')}" defer></script>
</head>''', 1)
    return html.replace('</head>', f'  <script type="application/ld+json">{ld}</script>\n</head>', 1)


# ---------- Radio a Domicilio: a story told in numbered chapters (objectives, process, pieces, results)
def chapter_head(n, label, hid):
    return f'''<header class="chapter-head">
          <div class="sky"><span class="rise chapter-no" aria-hidden="true">{n:02d}</span><h2 id="{hid}" class="rise chapter-title"><span class="sr-only">{n:02d}. </span>{label}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
        </header>'''


RAD = json.loads((PARTS / 'rad-shapes.json').read_text())   # the brand's own vectors: lettering, logo, microphone and its rings


def rad_main(t, h):
    """Own structure (owner, 2026-12-25): inside the banner, back to the brand board, three numbered chapters, and one closing frame with the results."""
    ra = t['r_alts']
    phases = '<ol class="phases">' + ''.join(f'''
            <li class="phase">
              <span class="phase-dot" aria-hidden="true"></span>
              <h3 class="phase-title">{ph}</h3>''' + ''.join(f'''
              <h4>{ih}</h4>
              <p>{ip}</p>''' for ih, ip in items) + '''
            </li>''' for ph, items in t['r_phases']) + '\n          </ol>'
    banners = ''.join(f'''
              <figure class="banner banner--{k}" style="--bw: {w}; --bh: {hh}">
                <iframe src="@R/ads/rad/{k}/index.html" width="{w}" height="{hh}" title="{t['r_banner']} {w}×{hh}" loading="lazy" sandbox="allow-scripts" scrolling="no"></iframe>
                <figcaption>{w} × {hh}</figcaption>
              </figure>''' for k, w, hh in BANNERS)
    work = f'''<div class="gallery">
            {jrow([('rad-web', ra['web']), ('rad-studio', ra['studio'])])}
            {fig('rad-campaign', '', '(max-width: 760px) 100vw, 1320px', ra['campaign'])}
            <div class="gallery-label"><h3>{t['c_social']}</h3></div>
            {jrow([('rad-social', ra['social']), ('rad-headphones', ra['headphones'])])}
            <div class="gallery-label">{P.format('“HTML5 banners” es un rótulo nuevo')}<h3>{t['r_banners']}</h3></div>
            <div class="banners">{banners}
            </div>
          </div>'''
    nxt = ''.join(f'''
                <li><h4>{hd}</h4><p>{p}</p></li>''' for hd, p in t['r_next'])
    # The banner is drawn live in its own pixels (1406 x 790) and sits on the brand board (3146 x 1835), turned 12 degrees. rad.js moves the camera.
    rings = ''.join(f'<path class="rd-ring" style="--o:{o};--i:{i}" d="{d}"/>' for i, (d, o) in enumerate(RAD['rings']))
    shell = lambda n: f'<path d="{RAD["shell"]}"/>' * n
    opening = f'''
    <section class="rd rd--open"><div class="rd-pin">
      <div class="rd-stage">
        {pic('rad-board', '(max-aspect-ratio: 9/10) 138vh, 115vw', ra['brand'], 'rd-board', eager=True)}
        <div class="rd-live" aria-hidden="true"><div class="rd-field"></div>
          <svg class="rd-rings" viewBox="0 0 613.95 1009.39" focusable="false">{rings}<path class="rd-cap" d="{RAD['cap']}"/></svg>
          <svg class="rd-word" viewBox="0 0 1255.06 166.71" focusable="false">{RAD['word']}</svg><div class="rd-band"></div>
          <svg class="rd-logo" viewBox="0 0 115.11 88.22" focusable="false">{RAD['logo']}</svg>
          {pic('rad-voice', '1023px', '', 'rd-voice', eager=True)}</div>
      </div>
      <span class="rd-shade" aria-hidden="true"></span>
      <div class="rd-copy wrap">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1><span>Radio a</span> <span>Domicilio</span></h1>
        <p class="case-desc">{t['r_summary']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{t['r_year_v']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{t['r_company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_art']}</dd></div>
        </dl>
      </div>
    </div></section>'''
    closing = f'''

    <section class="rd rd--end" aria-label="{t['ch_res']}"><div class="rd-pin">
      <svg class="rd-sig" aria-hidden="true" focusable="false"><g class="rd-out">{shell(3)}</g><path class="rd-fill" d="{RAD['shell']}"/><g class="rd-in">{shell(4)}</g><path class="rd-mic" d="{RAD['glyph']}"/></svg>
      <div class="rd-say wrap"><p class="results lede">{t['r_results']}</p></div>
    </div></section>
    <section class="rd-next" aria-label="{t['r_next_label']}"><div class="wrap">
      <div class="next">
        <h3>{t['r_next_label']}</h3>
        <ul>{nxt}
        </ul>
        {behance_link(t, 'radio-a-domicilio')}
      </div>
    </div></section>'''
    chs = [('objectives', t['ch_obj'], objectives_html(t['r_obj']), ''), ('process', t['ch_proc'], phases, ''), ('work', t['work_rad'], work, 'rd-before ')]
    sections = ''.join(f'''

      <section id="ch-{k}" class="{cls}chapter{' is-night tone-night' if cls else ''}" aria-labelledby="ch-{k}-t">
        <div class="wrap">
          {chapter_head(n, lab, f'ch-{k}-t')}
          {html}
        </div>
      </section>''' for n, (k, lab, html, cls) in enumerate(chs, 1))
    return opening + sections + closing + other_work(t, h, 'radio-a-domicilio')


# ---------- Invest in Bogotá: a brand-system showcase, marked by the agency's own red dot (no numbers)
def dot_head(label, hid):
    return f'''<header class="dot-head">
          <div class="sky"><span class="dot-mark" aria-hidden="true"></span><h2 id="{hid}" class="rise chapter-title">{label}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
        </header>'''


# Circle inside each piece: centre and radius, in the pixels of its layout box (width, height). iib.js lines them all up with the dot.
# MICE and Bureau are drawn cut by an edge, so a smaller whole circle inside each is used.
IIB_PIECES = [('iib-abc-guide', 9, 799.6, 602, 550, 1600, 1200), ('iib-editorial-spread', 10, 1027, 526, 190, 1600, 1148),
              ('iib-mice', 4, 539.8, 215, 205, 1080, 1440), ('iib-convention-bureau', 6, 865.3, 1091.9, 178, 1081, 1401)]


def iib_main(t, h):
    """Own structure (owner, 2026-12-25): the red dot splits into four pieces, objectives, gallery, and one closing frame (dot, Bogotá, the agency)."""
    a = t['alts']
    pieces = ''.join(f'''
        <div class="ib-l" data-c="{x},{y},{r},{w},{ht}" style="--w:{w}px">{pic(n, '(max-width: 760px) 120vw, 62vw', a[i]).replace(' loading="lazy"', '')}<i class="ib-tint" aria-hidden="true"></i></div>''' for n, i, x, y, r, w, ht in IIB_PIECES)
    opening = f'''
    <section class="ib ib--open"><div class="ib-pin">
      <div class="ib-copy wrap">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1><span>Invest in</span> <span>Bogotá</span></h1>
        <span class="ib-line" aria-hidden="true"></span>
        <p class="case-desc">{t['c_summary']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{t['c_year_v']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>Invest in Bogotá</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_vai']}</dd></div>
        </dl>
      </div>
      <div class="ib-red" aria-hidden="true"><i class="ib-lit"></i></div>
      <div class="ib-pieces">{pieces}
      </div>
    </div></section>'''
    reel = f'''<figure><div class="cover-shot cover-shot--reel" style="--reel-bg: rgb(235 62 27)">
              <video src="@R/case-studies/invest-in-bogota/presentations/sigo.webm" poster="@A/sigo-poster-wide.jpg" autoplay muted loop playsinline preload="metadata" width="1024" height="576" aria-label="{t['c_reel']}"></video>
            </div></figure>'''
    work = f'''<div class="gallery">
            {fig('iib-web', 'settle', '(max-width: 760px) 100vw, 1320px', a[2])}
            <div class="gallery-label"><h3>{t['c_social']}</h3></div>
            {jrow([('iib-semana-emprendedor', a[1]), ('iib-bogota-proposito', a[5]), ('iib-social-grid', a[0])])}
            <div class="gallery-label"><h3>{t['c_slides']}</h3></div>
            {reel}
            {fig('iib-slide-aliado', '', '(max-width: 760px) 100vw, 1320px', a[3])}
            {jrow([('iib-scaleup', a[7]), ('iib-data-slide', a[8])])}
            <div class="gallery-label"><h3 class="sr-only">Behance</h3>{behance_link(t, 'invest-in-bogota')}</div>
          </div>'''
    closing = f'''
    <section class="ib ib--end" aria-label="{t['c_aim_label']}"><div class="ib-pin">
      <div class="ib-sky">{pic('iib-bogota-cerros', '(max-aspect-ratio: 9/10) 70vh, 105vw', a[11])}</div><span class="ib-shade" aria-hidden="true"></span><span class="ib-dot" aria-hidden="true"></span>
      <div class="ib-say wrap"><p class="statement-text"><span class="dot-mark dot-mark--inline" aria-hidden="true"></span>{t['c_aim']}</p></div>
    </div></section>'''
    return P.format('Invest in Bogotá: texto alternativo nuevo de la foto de Bogotá (Unsplash t-vlEanyMaE)') + opening + f'''

    <section class="case-section" aria-labelledby="iib-challenges">
      <div class="wrap">
        {dot_head(t['c_obj'], 'iib-challenges')}
        {objectives_html(t['c_ch'])}
      </div>
    </section>

    <section class="ib-before case-section is-night tone-night" aria-labelledby="iib-work">
      <div class="wrap">
        {dot_head(t['work_iib'], 'iib-work')}
        {work}
      </div>
    </section>''' + closing + other_work(t, h, 'invest-in-bogota')


def case_rad(lang):
    return case_shell(lang, 'radio-a-domicilio', lambda t: (t['r_title'], t['r_desc']), '#ffc845', '#4a3fc8', rad_main, own='rad')


def case_iib(lang):
    return case_shell(lang, 'invest-in-bogota', lambda t: (t['c_title'], t['c_desc']), '#ef491f', '#c8361a', iib_main, own='iib')


# ---------- Shapes for the other covers (geometric, from the logo's vocabulary: dot, line, stem)
MARK_VD = '<svg class="mark mark--links" viewBox="0 0 40 24" aria-hidden="true" focusable="false"><path d="M6 20L20 6L34 20"/><circle cx="6" cy="20" r="4"/><circle cx="20" cy="6" r="5"/><circle cx="34" cy="20" r="4"/></svg>'
MARK_INF = '<svg class="mark mark--rings" viewBox="0 0 40 24" aria-hidden="true" focusable="false"><circle cx="13" cy="14" r="7"/><circle cx="27" cy="14" r="7"/></svg>'
MARK_COL = '<svg class="mark mark--gate" viewBox="0 0 40 24" aria-hidden="true" focusable="false"><path d="M4 24A16 16 0 0 1 36 24H29A9 9 0 0 0 11 24Z"/><circle cx="20" cy="21" r="3.2"/></svg>'
MARK_PS = '<svg class="mark mark--bars" viewBox="0 0 40 24" aria-hidden="true" focusable="false"><path d="M6 24L17 0H24L13 24Z"/><path d="M19 24L30 0H37L26 24Z"/></svg>'


def mark_head(label, hid, mark):
    # The client's shape lives on the cover only (owner, 2026-11-26: repeating it on every heading was overuse);
    # section titles are marked by the horizon line alone. `mark` is kept in the signature for the callers.
    return f'''<header class="dot-head">
          <div class="sky"><h2 id="{hid}" class="rise chapter-title">{label}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
        </header>'''


def section(cls, hid, head, inner):
    return f'''

    <section class="case-section{(" " + cls) if cls else ""}" aria-labelledby="{hid}">
      <div class="wrap">
        {head}
        {inner}
      </div>
    </section>'''


def vd_chart(t):
    """Not used since 2026-11-26 (the owner chose to show his work, not the program's data); kept as the pattern
    for future data views. G3: the program in numbers. Each view is a real <table> (read by screen readers and shown without JS);
    the bars are drawn on it with CSS and grow from the horizon. Tabs switch views (ARIA tabs pattern)."""
    lang = t['_lang']; c = VD_CHART[lang]; d = VD_DATA
    num = lambda n: f'{n:,}'.replace(',', '.' if lang == 'es' else ',')
    def bars(rows, cap, col, mx):
        trs = ''.join(f'''
                <tr style="--v: {v / mx:.4f}"><th scope="row">{lab}</th><td><span class="bar" aria-hidden="true"></span><span class="bar-n">{num(v)}</span></td></tr>''' for lab, v in rows)
        return f'''<table class="bars"><caption class="sr-only">{cap}</caption>
              <thead class="sr-only"><tr><th scope="col">{col}</th><th scope="col">{c['col_n']}</th></tr></thead>
              <tbody>{trs}
              </tbody></table>'''
    sectors = [(c['sectors'][k], v) for k, v in d['sectors']]
    pct = round(100 * d['women'] / d['total'])
    dots = ''.join(f'<i class="{"w" if i < round(d["women"] / 60) else "m"}" style="--i: {i}"></i>' for i in range(d['total'] // 60))
    panels = [
        ('s', bars(sectors, c['caption_s'], c['col_sector'], d['sectors'][0][1]) + f'<p class="chart-note">{c["note"]}</p>'),
        ('c', bars(d['cities'], c['caption_c'], c['col_city'], d['cities'][0][1])),
        ('w', f'''<p class="chart-big"><strong>{pct} %</strong> {c['women_lead'].format(w=num(d['women']), total=num(d['total']), pct=pct)}</p>
              <div class="dots" aria-hidden="true">{dots}</div>
              <p class="chart-note"><span class="key key--w"></span>{c['women']} {num(d['women'])} · <span class="key key--m"></span>{c['men']} {num(d['men'])} · {c['each_dot']}</p>
              <table class="sr-only"><caption>{c['caption_w']}</caption><tbody><tr><th scope="row">{c['women']}</th><td>{num(d['women'])}</td></tr><tr><th scope="row">{c['men']}</th><td>{num(d['men'])}</td></tr></tbody></table>'''),
    ]
    tabs = ''.join(f'<button type="button" role="tab" id="vdt-{k}" aria-controls="vdp-{k}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=\"-1\""}>{lab}</button>' for i, (k, lab) in enumerate(zip('scw', c['tabs'])))
    body = ''.join(f'''
            <div class="chart-panel" role="tabpanel" id="vdp-{k}" aria-labelledby="vdt-{k}" tabindex="0">
              {html}
            </div>''' for k, html in panels)
    return f'''{P.format('G3: sección nueva con datos públicos del programa (textos nuevos por aprobar)')}
          <div class="chart" data-chart>
            <p class="chart-lead">{c['lead'].format(total=num(d['total']), mun=num(d['municipalities']), dep=d['departments'])}</p>
            <div class="chart-tabs" role="tablist" aria-label="{c['title']}">{tabs}</div>{body}
            <p class="chart-source">{c['source']} <a href="{VD_SOURCE_URL}" target="_blank" rel="noopener">{c['source_link']}<span class="sr-only"> {t['new_tab']}</span></a></p>
          </div>'''


# ---------- Vende Digital: a campaign, "Facts that connect": its points are joined by a line
def editions(st):
    """The same main banner in each system, side by side, each in its own context (owner, 2026-11-26:
    the pink background and topographic lines are part of the story)."""
    (y1, l1, a1), (y2, l2, a2) = st['editions']
    return f'''
          <div class="editions">
            <figure class="edition">{pic('vd-banner-2020', '(max-width: 760px) 100vw, 640px', a1)}<figcaption><b>{y1}</b> {l1}</figcaption></figure>
            <figure class="edition">{pic('vd-banner-2022', '(max-width: 760px) 100vw, 640px', a2)}<figcaption><b>{y2}</b> {l2}</figcaption></figure>
          </div>'''


def svg_icon(name):
    """A Phosphor icon inlined (used only where one page needs it, so the global sprite stays small)."""
    inner = re.search(r'<svg[^>]*>(.*)</svg>', (PARTS / 'icons' / f'{name}.svg').read_text(), re.S).group(1)
    return f'<svg viewBox="0 0 256 256" aria-hidden="true" focusable="false">{inner}</svg>'


def story_player(ig):
    """The three stories as they were seen: Instagram's story screen (status bar, progress, account, reply bar)
    on the phone of a hand mockup (Craftwork, cut out by tools/vd_story.py), over the system's topographic lines.
    Tap left/right, hold or hover to pause, swipe, arrows and space; the circles jump to a story. site.js [data-story].
    Without JavaScript: the first story, still. Reduced motion: starts paused."""
    stories = ''.join(pic(f'vd-story-{k}', '(max-width: 760px) 50vw, 220px', ig['alts'][k - 1]).replace('<img', '<img hidden', k > 1)
                      for k in (1, 2, 3))
    circles = ''.join(f'''<button type="button" class="story-circle" data-go="{k - 1}" aria-label="{ig['go'].format(n=k)}"><svg class="story-ring" viewBox="0 0 72 72" aria-hidden="true" focusable="false"><circle cx="36" cy="36" r="34"/><circle cx="36" cy="36" r="34" pathLength="100"/></svg>{pic(f'vd-story-circle-{k}', '64px')}</button>''' for k in (1, 2, 3))
    return f'''{P.format('V16: interfaz de Instagram del reproductor de historias (cuenta, tiempo, respuesta, controles y textos alternativos)')}
            <div class="story-stage" data-story data-l-pause="{ig['pause']}" data-l-play="{ig['play']}" data-l-live="{ig['live']}" role="region" aria-label="{ig['label']}">
              <figure class="story-hand">
                {pic('vd-hand', '(max-width: 760px) 100vw, 480px', '')}
                <div class="ig">
                  <div class="ig-status" aria-hidden="true"><span class="ig-time">9:41</span><span></span><span class="ig-sys"><i class="ig-signal"><b></b><b></b><b></b><b></b></i>{svg_icon('wifi-high')}<i class="ig-batt"></i></span></div>
                  <div class="ig-media">
                    {stories}
                    <div class="ig-top">
                      <div class="ig-bars" aria-hidden="true"><i><b></b></i><i><b></b></i><i><b></b></i></div>
                      <div class="ig-head">
                        {pic('vd-ig-avatar', '32px', '', 'ig-avatar')}<span class="ig-user">{ig['user']}</span><span class="ig-ago">{ig['ago']}</span>
                        <span class="ig-actions">
                          <button type="button" class="ig-btn ig-pause" aria-pressed="false" aria-label="{ig['pause']}" hidden><span class="i-pause">{svg_icon('pause-fill')}</span><span class="i-play">{svg_icon('play-fill')}</span></button>
                          <span class="ig-btn" aria-hidden="true">{svg_icon('dots-three')}</span><span class="ig-btn ig-x" aria-hidden="true">{svg_icon('x')}</span>
                        </span>
                      </div>
                    </div>
                    <button type="button" class="ig-tap ig-prev" data-step="-1" aria-label="{ig['prev']}" hidden></button>
                    <button type="button" class="ig-tap ig-next" data-step="1" aria-label="{ig['next']}" hidden></button>
                  </div>
                  <div class="ig-foot" aria-hidden="true"><span class="ig-reply">{ig['reply']}</span>{svg_icon('heart')}{svg_icon('paper-plane-tilt')}</div>
                  <span class="ig-home" aria-hidden="true"></span>
                </div>
              </figure>
              <div class="story-circles" role="group" aria-label="{ig['tray']}" hidden>{circles}</div>
              <p class="sr-only" aria-live="polite" data-live></p>
            </div>'''


VD_LOGO = json.loads((PARTS / 'vd-shapes.json').read_text())   # the logo as vectors, from the owner's home animation


def vd_main(t, h):
    """Own structure (owner, 2026-12-25): in through the phone and out among the stories; the change, what was kept, the campaign; and one closing frame (logo, billboard on the street, results)."""
    c = VD[t['_lang']]; a = c['alts']; st = c['story']
    work = f'''<div class="gallery">
            {jrow([('vd-key-visual', a['key']), ('vd-event', a['event'])])}
            {story_player(st['ig'])}
            <div class="gallery-label"><h3>{t['c_social']}</h3></div>
            {jrow([('vd-post-catalogo', a['catalogo']), ('vd-post-tiendas', a['tiendas']), ('vd-post-ventas', a['ventas']), ('vd-post-empresas', a['empresas']), ('vd-post-vitrina', a['vitrina'])], 'jrow--posts')}
          </div>'''
    r = c['reflect']
    reflect = f'''{P.format('Reflexión nueva: lo que aporté y lo que me llevo (textos por aprobar)')}
          <div class="chapter-body grid">
            <p class="reflect-lede">{r['lede']}</p>
            <ul class="reflect-list">''' + ''.join(f'''
              <li><h3>{hd}</h3><p>{tx}</p></li>''' for hd, tx in r['items']) + '''
            </ul>
          </div>'''
    story = lambda k, cls='': pic(f'vd-story-{k}', '(max-aspect-ratio: 9/10) 80vw, 40vw', '', cls, eager=k == 2).replace(' fetchpriority="high"', '')
    # vd.js lays the sharp story over the screen in the photo (same place, four corners) and takes the camera in.
    opening = f'''
    <section class="vp vp--open"><div class="vp-pin">
      {pic('vd-in-hand', '(max-aspect-ratio: 9/10) 130vh, 130vw', a['mockup'], 'vp-photo', eager=True)}<span class="vp-dim" aria-hidden="true"></span>
      <div class="vp-screen" aria-hidden="true">{story(1, 'vp-side')}<div class="ig">
        <div class="ig-status"><span class="ig-time">9:41</span><span></span><span class="ig-sys"><i class="ig-signal"><b></b><b></b><b></b><b></b></i>{svg_icon('wifi-high')}<i class="ig-batt"></i></span></div>
        <div class="ig-media">{story(2)}<div class="ig-top"><div class="ig-bars"><i><b></b></i><i><b></b></i><i><b></b></i></div></div></div>
        <div class="ig-foot"><span class="ig-reply">{st['ig']['reply']}</span>{svg_icon('heart')}{svg_icon('paper-plane-tilt')}</div><span class="ig-home"></span>
      </div>{story(3, 'vp-side vp-side--r')}</div>
      <div class="vp-copy wrap">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1><span>Vende</span> <span>Digital</span></h1>
        <p class="case-desc">{c['desc']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{c['year']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{c['company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_dgd']}</dd></div>
        </dl>
      </div>
    </div></section>'''
    logo = ''.join(f'<path d="{g["d"]}"' + (' class="f"' if g['c'] == '#ff00bd' else '') + '/>' for g in VD_LOGO['letters']) + \
        f'<path d="{VD_LOGO["cart"]}"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="9.4"/>' for x, y in VD_LOGO['wheels'])
    closing = f'''
    <section class="vp vp--end" aria-label="{t['ch_res']}"><div class="vp-pin">
      {pic('vd-billboard', '(max-aspect-ratio: 9/10) 130vw, 100vw', a['billboard'], 'vp-photo')}<span class="vp-pink" aria-hidden="true"></span>
      <svg class="vp-logo" viewBox="0 0 489 231" aria-hidden="true" focusable="false"><use class="o" href="#vd-logo"/><path class="in" d="M285.5 97H345.2L351.6 57.6L276.6 57.5ZM285 126H348V144H285ZM243 110H263V129H243ZM225 153H239V175H225Z"/><g id="vd-logo">{logo}</g></svg>
      <span class="vp-shade" aria-hidden="true"></span><div class="vp-say wrap"><p class="results lede">{c['results']}</p></div>
    </div></section>'''
    change = f'''{P.format('Vende Digital en cuatro actos (2026-11-26): textos nuevos de El cambio, Qué conservé y qué cambié, y el comparador')}
          <p class="statement-text">{st['change']}</p>'''
    update = editions(st) + '<ol class="objectives">' + ''.join(f'''
            <li class="objective"><h3>{hd}</h3><p>{tx}</p></li>''' for hd, tx in st['update']) + '\n          </ol>'
    return opening + \
        section('', 'vd-change', mark_head(st['change_title'], 'vd-change', MARK_VD), change) + \
        section('', 'vd-update', mark_head(st['update_title'], 'vd-update', MARK_VD), update) + \
        section('vp-before is-night tone-night', 'vd-work', mark_head(c['work'], 'vd-work', MARK_VD), work) + \
        closing + \
        section('case-section--last', 'vd-ref', mark_head(r['title'], 'vd-ref', MARK_VD), reflect) + \
        other_work(t, h, 'vende-digital')


# ---------- Infinited: a wall of pieces that never ends
# Every piece once, in three rows that repeat (light and dark take turns). inf.js lays them on one plane.
INF_ROWS = [['post-4', 'post-7', 'key-visual', 'post-5', 'computer'], ['escalo', 'post-6', 'post-crecer', 'logo', 'post-3'], ['post-1', 'post-2', 'post-legal', 'post-growth', 'post-8']]


def inf_main(t, h):
    """Own structure (owner, 2026-12-25): the wall straightens into a grid; process, gallery; and one closing frame (the wall goes dark, one piece stays lit next to the results)."""
    c = INF[t['_lang']]; a = c['alts']
    steps = '<ol class="steps">' + ''.join(f'''
            <li class="step">
              <span class="step-stem" aria-hidden="true"></span>
              <h3 class="phase-title">{ph}</h3>''' + ''.join(f'''
              <h4>{ih}</h4>
              <p>{ip}</p>''' for ih, ip in items) + '''
            </li>''' for ph, items in c['phases']) + '\n          </ol>'
    small = '(max-width: 760px) 33vw, (max-width: 1000px) 25vw, 16vw'
    posts = fig('inf-post-crecer', '', '(max-width: 760px) 66vw, (max-width: 1000px) 50vw, 33vw', a['crecer']) + ''.join(fig(f'inf-post-{i}', '', small, alt) for i, alt in enumerate(a['posts'], 1))
    work = f'''<div class="gallery">
            {jrow([('inf-key-visual', a['key']), ('inf-logo', a['logo'])])}
            {fig('inf-escalo', '', '(max-width: 760px) 100vw, 1320px', a['escalo'])}
            <div class="gallery-label"><h3>{t['c_social']}</h3></div>
            <div class="posts-grid">{posts}</div>
            {jrow([('inf-post-growth', a['growth']), ('inf-post-legal', a['legal']), ('inf-computer', a['computer'])])}
          </div>'''

    def tile(n, eager):
        m = MANIFEST['inf-' + n]; ar = m['w'] / m['h']
        return pic('inf-' + n, f'(max-aspect-ratio: 9/10) {23 * ar:.0f}vh, {31 * ar:.0f}vh', eager=eager).replace(' fetchpriority="high"', '').replace('<img', f'<img style="--ar:{ar:.4f}"', 1)
    wall = lambda eager: '<div class="wl-wall" aria-hidden="true">' + ''.join('\n        <div class="wl-row">' + ''.join(tile(n, eager) for n in r) + '</div>' for r in INF_ROWS) + '</div>'
    opening = f'''
    <section class="wl wl--open"><div class="wl-pin">
      {wall(True)}<span class="wl-fog" aria-hidden="true"></span>
      <div class="wl-copy wrap"><div class="wl-in">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1>Infinited</h1>
        <div class="wl-under"><p class="case-desc">{c['desc']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{c['year']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{c['company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_vec']}</dd></div>
        </dl></div>
      </div></div>
    </div></section>'''
    closing = f'''
    <section class="wl wl--end" aria-label="{t['ch_res']}"><div class="wl-pin">
      {wall(False)}<span class="wl-shade" aria-hidden="true"></span>
      <div class="wl-last wrap"><div class="wl-spot">{pic('inf-escalo', '(max-aspect-ratio: 9/10) 100vw, 47vw')}</div><div class="wl-say"><p class="results lede">{c['results']}</p></div></div>
    </div></section>'''
    return opening + \
        section('', 'inf-proc', mark_head(t['ch_proc'], 'inf-proc', MARK_INF), steps) + \
        section('wl-before is-night tone-night', 'inf-work', mark_head(c['work'], 'inf-work', MARK_INF), work) + \
        closing + \
        other_work(t, h, 'infinited')


# ---------- Pro Surge JA: an identity built like its packaging: spec labels, the approach, the reveal, the verdict
# The outline of the logo's S, tip to tip, in the logo's own units: upper left side and lower right side. It is the bolt of this case.
PS_UP = 'L 62.773 0 C 59.74 0 57.158 2.207 56.694 5.193 L 55.992 9.607 C 55.781 10.968 55.953 12.369 56.602 13.584 C 57.668 15.598 59.762 16.858 62.045 16.861 L 68.07 16.861 C 68.441 16.861 68.666 17.06 68.772 17.179 C 68.878 17.297 69.05 17.549 68.997 17.905 L 68.348 23.099 C 68.295 23.561 67.898 23.918 67.421 23.918 L 54.099 23.918 C 53.344 23.918 52.589 23.997 51.834 24.143 L 21.772 29.138'
PS_LOW = 'L 67.408 29.138 C 70.52 29.138 73.142 26.825 73.526 23.746 L 74.149 18.672 C 74.268 17.668 74.189 16.637 73.831 15.685 C 72.935 13.268 70.627 11.661 68.044 11.655 L 62.018 11.655 C 61.743 11.655 61.482 11.535 61.304 11.327 C 61.125 11.118 61.048 10.842 61.091 10.571 L 61.806 6.013 C 61.872 5.563 62.27 5.233 62.733 5.233 L 73.288 5.233 C 74.122 5.233 74.97 5.154 75.791 4.969 L 98.477 0'
PS_S = f'M 98.477 0 {PS_UP} {PS_LOW} Z'


def ps_main(t, h):
    """Own structure (owner, 2026-12-25): the two boxes on the tail of the S, back to the brand board, objectives, approach, gallery, and one closing frame (bolt, storm, results)."""
    c = PS[t['_lang']]; a = c['alts']
    specs = '<ol class="specs">' + ''.join(f'''
            <li class="spec"><h3>{hd}</h3><p>{p}</p></li>''' for hd, p in c['obj']) + '\n          </ol>'
    approach = '<div class="approach">' + ''.join(f'''
            <div class="approach-row">
              <h3 class="phase-title">{ph}</h3>
              <ul>''' + ''.join(f'''
                <li><h4>{ih}</h4><p>{ip}</p></li>''' for ih, ip in items) + '''
              </ul>
            </div>''' for ph, items in c['phases']) + '\n          </div>'
    work = f'''<div class="gallery">
            {jrow([('ps-logo-red', a['logo_red']), ('ps-logo-navy', a['logo_navy'])])}
            {jrow([('ps-box-surge', a['box_surge']), ('ps-box-fridge', a['box_fridge'])])}
            {fig('ps-billboard', '', '(max-width: 760px) 100vw, 1320px', a['billboard'])}
            <div class="gallery-label"><h3>{t['c_social']}</h3></div>
            {jrow([('ps-post-surge', a['post_surge']), ('ps-post-fridge', a['post_fridge']), ('ps-post-monitor', a['post_monitor'])])}
          </div>'''
    box = lambda n: f'<span class="sg-box sg-box--{n}" aria-hidden="true">{pic("ps-stand-" + n, "(max-aspect-ratio: 9/10) 36vw, 20vw", "", eager=True)}</span>'
    # The two halves of the page meet along the bolt; ps.js parts them, lays the shelf and lights the storm.
    opening = f'''
    <section class="sg sg--open"><div class="sg-pin">
      {pic('ps-board', '(max-aspect-ratio: 9/10) 138vh, 115vw', a['overview'], 'sg-board', eager=True)}
      <svg class="sg-art" aria-hidden="true" focusable="false">
        <g class="sg-navy"><path d="M -900 29.138 L 21.772 29.138 {PS_LOW} L 900 0 L 900 900 L -900 900 Z"/></g><g class="sg-red"><path d="M 900 0 L 98.477 0 {PS_UP} L -900 29.138 L -900 -900 L 900 -900 Z"/></g><g class="sg-bolt"><g><path d="{PS_S}"/><path class="sg-shelf" d=""/></g></g></svg>
      {box('blue')}{box('red')}
      <div class="sg-copy wrap">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1><span>Pro Surge</span> <span>JA</span></h1>
        <div class="sg-under"><p class="case-desc">{c['desc']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{c['year']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{c['company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_ad']}</dd></div>
        </dl></div>
      </div>
    </div></section>'''
    nxt = ''.join(f'''
            <li><h4>{hd}</h4><p>{p}</p></li>''' for hd, p in c['next'])
    closing = f'''
    <section class="sg sg--end" aria-label="{t['ch_res']}"><div class="sg-pin">
      <div class="sg-storm">{pic('ps-storm', '(max-aspect-ratio: 9/10) 134vh, 100vw', a['billboard'])}</div>
      <span class="sg-dark" aria-hidden="true"></span><span class="sg-shade" aria-hidden="true"></span><svg class="sg-hit" aria-hidden="true" focusable="false"><path d="{PS_S}"/></svg>
      <div class="sg-say wrap"><p class="results lede">{c['results']}</p></div>
    </div></section>
    <section class="sg-next is-night tone-night" aria-label="{t['r_next_label']}"><div class="wrap">
      <div class="next">
        <h3>{t['r_next_label']}</h3>
        <ul>{nxt}
        </ul>
      </div>
      <div class="next sg-last"><h3>{c['conclusions_label']}</h3><p class="statement-text">{c['conclusions']}</p></div>
    </div></section>'''
    return opening + \
        section('', 'ps-obj', mark_head(t['c_obj'], 'ps-obj', MARK_PS), specs) + \
        section('', 'ps-app', mark_head(c['approach'], 'ps-app', MARK_PS), approach) + \
        section('sg-before is-night tone-night', 'ps-work', mark_head(c['work'], 'ps-work', MARK_PS), work) + \
        closing + other_work(t, h, 'pro-surge-ja')


# ---------- Colombia 4.0: the event as a gate where the creative industry meets technology; the arch
# of the logo (and of Corferias, where it happened) frames it. Objectives, approach, the pieces, the crowd.
COL_PK, COL_WH = '#ff6eff', '#ffffff'
COL_LAYERS = [  # the "Video juegos" post in layers: image, box in the 1240 px original, height above the ground, sheet colour
    ('logo', 45, 85, 431, 284, .05, ''), ('tag', 815, 60, 336, 53, .05, ''), ('gov', 620, 1104, 561, 71, .05, ''), ('url', 360, 1144, 193, 47, .05, ''),
    ('left', 77, 481, 551, 341, .17, ''), ('s', 550, 194, 680, 347, .26, COL_PK), ('s', 531, 169, 675, 353, .38, COL_WH), ('vj', 498, 157, 680, 345, .50, ''),
    ('s', 649, 581, 527, 137, .23, COL_PK), ('luis', 666, 570, 521, 132, .33, ''), ('s', 645, 749, 450, 107, .30, COL_PK), ('mario', 559, 725, 519, 114, .42, ''),
    ('s', 585, 955, 495, 99, .24, COL_PK), ('johnny', 603, 870, 524, 169, .36, ''), ('date', 275, 905, 188, 140, .16, ''), ('reg', 65, 1040, 491, 102, .26, ''), ('tile', 89, 980, 93, 88, .38, '')]
COL_GUIDES = ((7, 499, 158), (7, 1176, 158), (7, 499, 500), (7, 1176, 500), (4, 78, 482), (4, 78, 820), (13, 604, 1037), (13, 1125, 1037))   # layer, x, y


def col_poster(alt):
    """The real post, rebuilt from its layers. col40.js pulls them apart and assembles them with the scroll; without it the post is whole."""
    layers = ''.join(f'<span class="cx-l{" cx-sheet" if c else ""}" data-z="{z}" style="--x:{x};--y:{y};--w:{w};--h:{ht}{";--c:" + c if c else ""}">'
                     + ('' if c else f'<img src="@A/img/col40-l-{n}.webp" alt="" decoding="async">') + '</span>' for n, x, y, w, ht, z, c in COL_LAYERS)
    guides = ''.join(f'<span class="cx-g" data-l="{l}" style="--x:{x};--y:{y}"></span>' for l, x, y in COL_GUIDES)
    return f'<div class="cx-poster" role="img" aria-label="{alt}">{layers}{guides}</div>'


def col_main(t, h):
    """Own structure (owner, 2026-12-25): opening with the work, objectives, approach, gallery, and one closing frame with the figure and the results."""
    c = COL[t['_lang']]; a = c['alts']
    approach = '<div class="approach">' + ''.join(f'''
            <div class="approach-row">
              <h3 class="phase-title">{ph}</h3>
              <ul>''' + ''.join(f'''
                <li><h4>{ih}</h4><p>{ip}</p></li>''' for ih, ip in items) + '''
              </ul>
            </div>''' for ph, items in c['phases']) + '\n          </div>'
    post = lambda n, alt: pic(n, '(max-width: 760px) 90vw, 46vw', alt, 'cx-post').replace(' loading="lazy"', '')
    opening = f'''
    <section class="cx cx--open"><div class="cx-pin">
      <div class="cx-field"></div>
      <div class="cx-copy wrap">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1><span>Colombia</span> <span>4.0</span></h1>
        <span class="cx-line" aria-hidden="true"></span>
        <p class="case-desc">{c['desc']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{c['year']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{c['company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_dgd']}</dd></div>
        </dl>
      </div>
      <div class="cx-posts">{post('col40-post-regions', a['regions'])}{post('col40-post-security', a['security'])}</div>
      <div class="cx-space">{col_poster(a['videogames'])}</div>
    </div></section>'''
    work = f'''<div class="gallery">
            {fig('col40-phones', '', '(max-width: 760px) 100vw, 1320px', a['phones'])}
            {jrow([('col40-badge', a['badge']), ('col40-stage', a['stage'])])}
            {jrow([('col40-talk', a['talk']), ('col40-venue', a['venue'])])}
          </div>'''
    n = '62.000' if t['_lang'] == 'es' else '62,000'
    closing = f'''
    <section class="cx cx--end"><div class="cx-pin">
      <div class="cx-shot"><div class="cx-box">{pic('col40-night-arch', '(max-width: 760px) 160vh, 110vw', a['arch'])}<span class="cx-black" aria-hidden="true"></span><p class="cx-n">+{n}</p><img class="cx-front" src="@A/img/col40-night-front.webp" alt="" loading="lazy" decoding="async"><p class="cx-n-l">{c['attendees']}</p></div></div>
      <div class="cx-res"><p class="results lede results--wide">{c['results']}</p></div>
    </div></section>'''
    return f"{P.format('Colombia 4.0: textos en inglés tal como están publicados en Framer; español traducido; títulos de sección y textos alternativos nuevos')}" + \
        opening + \
        section('', 'col-obj', mark_head(t['c_obj'], 'col-obj', MARK_COL), objectives_html(c['obj'])) + \
        section('', 'col-app', mark_head(c['approach'], 'col-app', MARK_COL), approach) + \
        section('cx-before is-night tone-night', 'col-work', mark_head(c['work'], 'col-work', MARK_COL), work) + \
        closing + other_work(t, h, 'col40-2018')


def case_col(lang):
    return case_shell(lang, 'col40-2018', lambda t: (COL[lang]['title'], COL[lang]['meta']), '#ff6a00', '#b34400', col_main, own='col40')


def case_vd(lang):
    return case_shell(lang, 'vende-digital', lambda t: (VD[lang]['title'], VD[lang]['meta']), '#ff00bc', '#2836d9', vd_main, own='vd')


def case_inf(lang):
    return case_shell(lang, 'infinited', lambda t: (INF[lang]['title'], INF[lang]['meta']), '#2ccfc7', '#0b6f7a', inf_main, own='inf')


def case_ps(lang):
    return case_shell(lang, 'pro-surge-ja', lambda t: (PS[lang]['title'], PS[lang]['meta']), '#ff4848', '#b3121b', ps_main, own='ps')


# ---------- Deck Text Randomizer: own product. Problem, how it works (live demo), design path, shipping.
def dtr_icon(name):
    """One of the app's own mode icons (exported from Illustrator, recoloured to currentColor)."""
    src = (PARTS / 'icons' / f'{name}.svg').read_text()
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
    return f'<svg viewBox="{vb}" fill="currentColor" aria-hidden="true" focusable="false">{inner}</svg>'


# The app icon's idea, drawn in the site's line: an A turning inside its arrows; the first arrow is the client's yellow.
DTR_SHAPE = '<svg class="cover-shape dtr-shape" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><path class="arc arc--sun" d="M15.6 50.1A46 46 0 0 1 71.9 17.6M63.4 6.8L71.9 17.6L59.1 22.7"/><path class="arc" d="M92.5 29.5A46 46 0 0 1 97.7 88.4M110.7 84.1L97.7 88.4L97.2 74.6"/><path class="arc" d="M71.9 106.4A46 46 0 0 1 15.6 73.9M10.4 86.7L15.6 73.9L26.4 82.4"/><text class="a" x="60" y="80" text-anchor="middle" font-size="54">A</text></svg>'


AI_DTR = {'en': 'Designed a macOS app for designers and directed AI to write most of its code, from the first script to the store.',
          'es': 'Diseñé una app para macOS para diseñadores y dirigí a la IA para que escribiera la mayor parte del código, desde el primer script hasta la tienda.'}


PRODUCTS_TITLE = {'en': 'Product design', 'es': 'Diseño de producto'}
PRODUCTS_LEDE = {'en': 'My own products, each one born from a real problem. I design and build them.',
                 'es': 'Productos propios que nacen de un problema real. Los diseño y los construyo.'}


def script_cards(lang, t):
    """Small products without a case study: a card that opens their Gumroad page."""
    return ''.join(f'''
          <li class="project project--script">
            <a class="project-link" href="{s['url']}" target="_blank" rel="noopener">
              <div class="project-media">{pic(s['img'], '(max-width: 760px) 100vw, 50vw')}<span class="card-go">{go("go--sun")}</span></div>
              <div class="project-meta">
                <h3 class="project-title">{s['title']}</h3>
                <p class="project-role">{SCRIPT_KIND[lang]}<span class="sr-only"> {t['new_tab']}</span></p>
              </div>
            </a>
            <p class="product-desc">{s[lang]}</p>
          </li>''' for s in SCRIPTS)


def products_section(lang, t, h):
    c = DTR[lang]
    mirror = f'''        {P.format('MirrorOS (V18): tarjeta nueva en "Product design" con su frase')}
        <div class="product-feature product-feature--flip grid">
          <ul class="grid projects">{project(t, h, 'mirror-os', 'project--feature', '(max-width: 760px) 100vw, 58vw')}
          </ul>
          <div class="product-side">
            <p class="product-desc">{MIR[lang]['side']}</p>
          </div>
        </div>
''' if SHOW_MIRROR else ''
    icons = ''.join(f'<li title="{title}">{dtr_icon(icon)}<span class="sr-only">{title}</span></li>' for _, icon, title, _, _ in DTR_MODES)
    return f'''<section id="products" class="products" aria-labelledby="products-title">
      <div class="wrap">
        {P.format('a-v3: sección nueva "Product design" / "Diseño de producto" y la tarjeta de Deck Text Randomizer (V17); la frase de la sección quedó aprobada el 24-dic')}
        <div class="titled">
          <div class="sky"><h2 id="products-title" class="rise display-2">{PRODUCTS_TITLE[lang]}</h2></div>
          <span class="horizon" aria-hidden="true"></span>
          <p class="product-lede">{PRODUCTS_LEDE[lang]}</p>
        </div>
        <div class="product-feature grid">
          <ul class="grid projects">{project(t, h, 'deck-randomizer', 'project--feature', '(max-width: 760px) 100vw, 58vw')}
          </ul>
          <div class="product-side">
            <p class="product-desc">{c['desc']}</p>
            <ul class="dtr-icons" aria-label="{c['demo_mode']}">{icons}</ul>
          </div>
        </div>
{mirror}        <ul class="grid projects scripts">{script_cards(lang, t)}
        </ul>
      </div>
    </section>'''


# The app icon in vectors (traced from app_icon.png), and the A, B and C that take turns inside its arrows.
DTR_ICON = json.loads((PARTS / 'dtr-icon.json').read_text())
DTR_ARROWS = ''.join(f'<path class="ar {cls}" stroke-width="{a["w"]}" d="{a["arc"]}"/><path class="ar {cls}" stroke-width="{a["hw"]}" d="{a["head"]}"/>' for cls, a in (('y', DTR_ICON['y']), ('w', DTR_ICON['w'][0]), ('w', DTR_ICON['w'][1])))


def dtr_letter(ch):
    x0, y0, x1, y1 = DTR_ICON['Abox']
    if ch == 'A':
        gx0, gy0, gx1, gy1 = 0, .33, 36, 35.2
        return f'<path class="l l--A" d="{DTR_ICON["A"]}" transform="translate({x0:.1f} {y0 - gy0 * (y1 - y0) / (gy1 - gy0):.1f}) scale({(x1 - x0) / 36:.4f} {(y1 - y0) / (gy1 - gy0):.4f})"/>'
    bx0, by0, bx1, by1 = DTR_ICON[ch + 'box']
    k = (y1 - y0) / (by1 - by0)
    return f'<path class="l l--{ch}" d="{DTR_ICON[ch]}" transform="translate({(x0 + x1) / 2 - (bx0 + bx1) / 2 * k:.1f} {y1 + by0 * k:.1f}) scale({k:.4f} {-k:.4f})"/>'


def dtr_demo(c):
    s = c['slide']
    modes = ''.join(f'''
                <button type="button" class="dtr-mode" role="radio" aria-checked="{'true' if i == 0 else 'false'}" tabindex="{0 if i == 0 else -1}" data-mode="{k}" data-title="{title}" data-blurb="{blurb}" data-btn="{btn}" title="{title}">{dtr_icon(icon)}<span class="sr-only">{title}</span></button>''' for i, (k, icon, title, blurb, btn) in enumerate(DTR_MODES))
    first = DTR_MODES[0]
    opts = ''.join(f'''
                <button type="button" class="dtr-opt dtr-opt--{k}" data-opt="{k}" aria-pressed="{'true' if k == 'single' else 'false'}"{' data-lorem-only' if k == 'cliche' else ''}>{f"<span class=\"dtr-opt-glyph\" aria-hidden=\"true\">{glyph}</span>" if glyph else ""}<span class="dtr-opt-label">{label}</span>{f'<span class="dtr-opt-note">{c["demo_only"]}</span>' if k == 'cliche' else ''}</button>''' for k, glyph, label in c['opts'])
    banks = json.dumps(dict(DTR_BANKS, cliches=' '.join(DTR_LOREM_CLICHES)), ensure_ascii=False)
    pts = ''.join(f'<li data-p>{pt}</li>' for pt in s['points'])
    # The chart's figures change too (owner, 27-nov); only the number in each label is text the engine
    # touches, and the bar heights follow the new figures (site.js).
    top = max(v for _, v, _ in s['chart'])
    def val(lab):
        m = re.match(r'^(\D*)([\d.,]+)(.*)$', lab)
        return f'{m[1]}<span data-p data-num>{m[2]}</span>{m[3]}'
    bars = ''.join(f'<li style="--v: {v / top:.3f}"><span class="dtr-bar-val">{val(lab)}</span><i></i><span class="dtr-bar-cat">{cat}</span></li>' for cat, v, lab in s['chart'])
    return f'''<div class="dtr-demo" data-dtr>
            <script type="application/json" data-dtr-banks>{banks}</script>
            <figure class="dtr-slide" data-l-orig="{c['demo_orig']}" data-l-rand="{c['demo_rand']}">
              <figcaption class="dtr-slide-cap"><span class="dtr-chip" data-dtr-state>{c['demo_orig']}</span><span class="dtr-hint" data-dtr-hint hidden>{c['demo_hint']}</span></figcaption>
              <div class="dtr-slide-page">
                <p class="dtr-slide-kicker" data-p>{s['kicker']}</p>
                <p class="dtr-slide-title" data-p>{s['title']}</p>
                <div class="dtr-slide-body">
                  <div class="dtr-slide-text">
                    <p class="dtr-slide-para" data-p>{s['para']}</p>
                    <ul class="dtr-slide-points">{pts}</ul>
                  </div>
                  <div class="dtr-slide-chart">
                    <p class="dtr-chart-title" data-p>{s['chart_title']}</p>
                    <ol class="dtr-bars" aria-hidden="true">{bars}</ol>
                    <p class="dtr-chart-note">{s['chart_note']}</p>
                  </div>
                </div>
                <p class="dtr-slide-foot" data-p>{s['foot']}</p>
              </div>
            </figure>
            <div class="dtr-app" data-dtr-controls hidden>
              <p class="dtr-label" id="dtr-mode-label">{c['demo_mode']}</p>
              <div class="dtr-modes" role="radiogroup" aria-labelledby="dtr-mode-label">{modes}
              </div>
              <div class="dtr-mode-info">
                <p class="dtr-mode-title" data-dtr-title>{first[2]}</p>
                <p class="dtr-mode-blurb" data-dtr-blurb>{first[3]}</p>
              </div>
              <p class="dtr-label">{c['demo_opts']}</p>
              <div class="dtr-opts">{opts}
              </div>
              <div class="dtr-actions">
                <button type="button" class="dtr-go" data-dtr-go>{first[4]}</button>
                <button type="button" class="dtr-reset" data-dtr-reset>{c['demo_reset']}</button>
              </div>
              <p class="dtr-note">{c['demo_note']}</p>
              <p class="sr-only" aria-live="polite" data-dtr-live></p>
            </div>
          </div>'''


DTR_FILE_SVG = '<svg viewBox="0 0 44 50" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M3 14V5a2 2 0 0 1 2-2h9M3 24v8M3 42v3a2 2 0 0 0 2 2h7M20 47h8M36 47h3a2 2 0 0 0 2-2v-6M41 31v-8M41 16 28 3h-6"/><path d="M28 3v11a2 2 0 0 0 2 2h11"/></svg>'


def dtr_app():
    """The app rebuilt in HTML at its real size (402 x 902)."""
    modes = ''.join(f'<span{" class=on" if k == "bacon" else ""}>{dtr_icon(icon)}</span>' for k, icon, *_ in DTR_MODES)
    return f'''<div class="film-app" aria-hidden="true">
              <div class="fl fl-body" data-l="body"></div>
              <div class="fl fl-bar" data-l="bar"><i></i><i></i><i></i>Deck Text Randomizer</div>
              <div class="fl fl-drop" data-l="drop"><b>LOADED</b><span>Northwind-Q3.pptx</span>{DTR_FILE_SVG}</div>
              <div class="fl fl-modes" data-l="modes">{modes}</div>
              <div class="fl fl-preview" data-l="preview"><p>Bacon ipsum dolor amet pork belly flank ribeye salami ham hock sausage beef brisket meatloaf sirloin strip steak t-bone short ribs. 2732, 6285.</p><p>1. item one &nbsp; 2. item two &nbsp; 3. item three</p><b>BACON IPSUM</b><em>A sizzle of ‘meat-filled’ text, definitely not for vegetarians.</em></div>
              <div class="fl fl-tiles" data-l="tiles"><span><strong>a → A</strong>Force capitalize<br>first letter</span><span class="on"><strong>3 → 8</strong>Randomize<br>numbers</span><span class="on"><strong>1 - 1</strong>Preserve single<br>digits</span></div>
              <div class="fl fl-chart" data-l="chart">Randomize charts number (this will likely break your charts)<i></i></div>
              <div class="fl fl-run" data-l="run">BACONIZE</div>
            </div>'''


def dtr_film(c):
    """The app rebuilt in HTML at its real size (402 x 902) and filmed part by part: on scroll the camera
    moves close to one part at a time and the rest falls into focus blur. Without JavaScript, or with
    reduced motion, it is one still picture of the app with the five steps listed beside it."""
    app = dtr_app()
    steps = ''.join(f'''
            <li data-shot="{n}"><b>{hd}</b><span>{tx}</span></li>''' for n, (hd, tx) in enumerate(c['film'][1:], 1))
    # Frame and steps side by side (owner, 27-nov): the steps are always readable; with JS each one becomes
    # a button that moves the camera, and the one on screen is marked while the tour runs.
    return f'''
    <section class="case-section dtr-film" data-film aria-label="{c['film_label']}">
      <div class="wrap film-grid">
        <figure class="film-frame">
          <span class="film-grain" aria-hidden="true"></span>
          <div class="film-view"><div class="film-cam">{app}</div></div>
        </figure>
        <div class="film-side">
          <p class="film-intro">{c['film'][0][1]}</p>
          <ol class="film-steps" data-film-steps>{steps}
          </ol>
        </div>
      </div>
    </section>'''


def dtr_main(t, h):
    c = DTR[t['_lang']]
    names = ['dtr-step-wire', 'dtr-step-bw', 'dtr-step-lime', 'dtr-step-loaded', 'dtr-step-final']
    steps = f'<ol class="dtr-steps" tabindex="0" aria-label="{c["path_title"]}">' + ''.join(f'''
            <li>
              <figure>{pic(n, '(max-width: 760px) 62vw, 240px', alt)}</figure>
              <h3><span class="dtr-step-no" aria-hidden="true">{i:02d}</span> {hd}</h3>
              <p>{tx}</p>
            </li>''' for i, (n, (hd, tx), alt) in enumerate(zip(names, c['steps'], c['step_alts']), 1)) + '\n          </ol>'
    icons = [('dtr-icon-study-1', c['icon_alts'][0]), ('dtr-icon-study-2', c['icon_alts'][1]), ('dtr-icon-study-3', c['icon_alts'][2]), ('dtr-app-icon', c['icon_alts'][3])]
    icon_row = '<ul class="dtr-icon-row">' + ''.join(f'''
            <li{' class="is-final"' if n == 'dtr-app-icon' else ''}>{pic(n, '(max-width: 760px) 40vw, 220px', alt)}</li>''' for n, alt in icons) + '\n          </ul>'
    path = f'''<p class="statement-text">{c['path_lede']}</p>
          {steps}
          <div class="dtr-icon-block">
            <div class="dtr-icon-text"><h3>{c['icon_title']}</h3><p>{c['icon_lede']}</p></div>
            {icon_row}
          </div>'''
    problem = f'''{P.format('Deck Text Randomizer (V17): caso nuevo, todos los textos por aprobar. Hechos tomados del README de la app, la página de Gumroad, el código y el archivo de Figma "Randomizer"')}
          <p class="statement-text">{c['problem']}</p>
          {objectives_html(c['problem_items'])}'''
    why = f'''<p class="statement-text">{c['why']}</p>
          {objectives_html(c['why_items'])}'''
    how = f'''<p class="statement-text">{c['how_lede']}</p>
          {dtr_demo(c)}
          {objectives_html(c['rules'])}'''
    reflect = f'''<div class="chapter-body grid">
            <p class="reflect-lede">{c['reflect_lede']}</p>
            <ul class="reflect-list">''' + ''.join(f'''
              <li><h3>{hd}</h3><p>{tx}</p></li>''' for hd, tx in c['reflect']) + '''
            </ul>
          </div>'''
    # The page is a slide: dtr.js pulls the camera back while the app changes every word on it, and no box moves.
    scene = json.dumps(dict(title=DTR_TITLES, app=[dict(k=k, title=title, blurb=blurb, btn=btn.upper(), preview=DTR_PREVIEW[k]) for k, _, title, blurb, btn in DTR_MODES if k in DTR_PREVIEW]), ensure_ascii=False)
    opening = f'''
    <section class="dk dk--open"><script type="application/json" data-dk>{scene}</script><div class="dk-pin">
      <div class="dk-slide">
        <svg class="dk-mark" viewBox="186.5 176.5 650 650" aria-hidden="true" focusable="false"><g class="dk-turn">{DTR_ARROWS}</g>{dtr_letter('A')}</svg>
        <div class="dk-copy wrap">
          <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
          <h1><span>Deck Text</span> <span>Randomizer</span></h1>
        </div>
      </div>
      <div class="dk-under wrap"><p class="case-desc">{c['desc']}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{c['year']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{c['company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{c['role']}</dd></div>
        </dl></div>
      <div class="dk-app" aria-hidden="true">{dtr_app()}</div>
    </div></section>'''
    closing = f'''
    <section class="dk dk--end" aria-labelledby="dtr-ship"><div class="dk-pin">
      <svg class="dk-icon" data-hub="{' '.join(map(str, DTR_ICON['hub']))}" viewBox="0 0 1024 1024" aria-hidden="true" focusable="false"><g class="dk-cam"><path class="sq" d="{DTR_ICON['sq']}"/><g class="dk-turn">{DTR_ARROWS}</g>{dtr_letter('A')}{dtr_letter('B')}{dtr_letter('C')}</g></svg>
      <div class="dk-last wrap"><div class="dk-spot"></div><div class="dk-say">
        <h2 id="dtr-ship">{c['ship_title']}</h2>
        <p class="results lede">{c['ship']}</p>
        <a class="btn btn--lg dk-buy" href="{DTR_URL}" target="_blank" rel="noopener">{c['buy']}<span class="sr-only"> {t['new_tab']}</span> {go()}</a>
      </div></div>
    </div></section>'''
    details = f'''

    <section class="case-section">
      <div class="wrap">
        {objectives_html(c['ship_items'])}
      </div>
    </section>'''
    return opening + \
        section('', 'dtr-problem', mark_head(c['problem_title'], 'dtr-problem', ''), problem) + \
        section('', 'dtr-why', mark_head(c['why_title'], 'dtr-why', ''), why) + \
        dtr_film(c) + \
        section('', 'dtr-how', mark_head(c['how_title'], 'dtr-how', ''), how) + \
        section('dk-before is-night tone-night', 'dtr-path', mark_head(c['path_title'], 'dtr-path', ''), path) + \
        closing + details + \
        section('case-section--last', 'dtr-ref', mark_head(c['reflect_title'], 'dtr-ref', ''), reflect) + \
        other_work(t, h, 'deck-randomizer')


def case_dtr(lang):
    return case_shell(lang, 'deck-randomizer', lambda t: (DTR[lang]['title'], DTR[lang]['meta']), '#e5b100', '#7a5a00', dtr_main, own='dtr')


# ---------- MirrorOS: own project told as a story in numbered chapters (getting in, first versions, features,
# interface, testing, today), each chapter a run of beats: a short text beside the pictures that prove it.
MIR_SHAPE = '<svg class="cover-shape mir-shape" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle class="r1" cx="60" cy="60" r="50" pathLength="1"/><circle class="r2" cx="60" cy="60" r="38" pathLength="1"/><circle class="dot" cx="60" cy="10" r="6"/></svg>'
MIR_WORDS = {'en': dict(before='Before', after='Now', stats='Measured on the mirror', strip='Spellcast, version by version'),
             'es': dict(before='Antes', after='Ahora', stats='Medido en el espejo', strip='Spellcast, versión por versión')}


def ar(n):
    return MANIFEST[n]['w'] / MANIFEST[n]['h']


def solo_screen(b):
    """A beat with a single tall screen: on its own it would leave most of the row empty."""
    return b[0] == 'beat' and len(b[3]) == 1 and ar(b[3][0][0]) < 0.7


def mir_row(items, cap=520):
    """A justified row capped in height: tall mirror and phone screens never grow past `cap` px.
    On phones: two tall screens side by side, three in one row, five as two and three; no empty slots."""
    ars = [ar(n) for n, _ in items]
    tall = all(x < 0.7 for x in ars)
    cls = {2: 'jrow--posts' if tall or all(x < 1 for x in ars) else '', 3: 'jrow--posts ' + ('jrow--tall3' if tall else 'jrow--mix3'), 5: 'jrow--posts jrow--five'}.get(len(items), '')
    solo = ' mir-row--solo' if len(items) == 1 and tall else ''
    return f'<div class="mir-row{solo}" style="--tar: {sum(ars):.4f}; --cap: {cap}px">{jrow(items, cls)}</div>'


def mir_duo(b, nxt):
    """One tall screen, with its own text and the text-only beat that follows, stacked beside it."""
    texts = [f'<div class="mir-beat-text"><h3>{x[1]}</h3><p>{x[2]}</p></div>' for x in (b, nxt)]
    return f'''
          <div class="mir-duo grid">
            {texts[0]}
            <div class="mir-beat-media">{mir_row(b[3])}</div>
            {texts[1]}
          </div>'''


def mir_halves(pair):
    """Two beats with one tall screen each share a row."""
    return '\n          <div class="mir-halves">' + ''.join(f'''
            <div class="mir-half"><div class="mir-beat-text"><h3>{b[1]}</h3><p>{b[2]}</p></div><div class="mir-beat-media">{mir_row(b[3])}</div></div>''' for b in pair) + '\n          </div>'


def mir_block(b, i, w):
    kind = b[0]
    if kind == 'beat':
        _, hd, tx, imgs = b
        if not imgs:
            return f'''
          <div class="mir-beat mir-beat--text grid"><div class="mir-beat-text"><h3>{hd}</h3><p>{tx}</p></div></div>'''
        return f'''
          <div class="mir-beat grid{' mir-beat--flip' if i % 2 else ''}">
            <div class="mir-beat-text"><h3>{hd}</h3><p>{tx}</p></div>
            <div class="mir-beat-media">{mir_row(imgs)}</div>
          </div>'''
    if kind == 'strip':
        items = ''.join(f'''
            <li><figure>{pic(n, '(max-width: 760px) 44vw, 200px', alt)}</figure><h4>{lab}</h4><p>{cap}</p></li>''' for n, lab, cap, alt in b[1])
        return f'''
          <ol class="mir-strip" tabindex="0" aria-label="{w['strip']}">{items}
          </ol>'''
    if kind == 'stats':
        rows = ''.join(f'''
            <div><dt>{what}</dt><dd class="mir-before"><span class="sr-only">{w['before']}: </span>{bef}</dd><dd class="mir-after"><span class="sr-only">{w['after']}: </span>{aft}</dd></div>''' for what, bef, aft in b[1])
        return f'''
          <div class="mir-stats-wrap"><h3 class="mir-stats-title">{w['stats']}</h3><dl class="mir-stats">{rows}
          </dl></div>'''
    if kind == 'wide':
        return '\n          <div class="mir-wide">' + ''.join(fig(n, '', '(max-width: 760px) 100vw, 1320px', alt) for n, alt in b[1]) + '</div>'
    if kind == 'gallery':
        return '\n          <div class="mir-gallery">' + ''.join(mir_row(row, 640) for row in b[1]) + '</div>'
    raise ValueError(kind)


def mir_main(t, h):
    c = MIR[t['_lang']]; w = MIR_WORDS[t['_lang']]
    cover = f'<div class="mir-cover">{mir_row(list(zip(["mir-room", "mir-dual-ring", "mir-ring-light", "mir-live-sunrise"], c["cover_alts"])), 620)}</div>'
    idea = f'''{P.format('MirrorOS (V18): caso nuevo, todos los textos por aprobar. Hechos tomados de story_archive/PORTFOLIO_STORY.md del proyecto. Sin fechas ni días: no se publica la velocidad personal (RUMBO)')}
          <p class="statement-text">{c['prologue']}</p>
          {objectives_html(c['rules'])}'''
    chs = []
    for k, lab, lede, blocks in c['chapters']:
        beats = 0
        body = ''
        skip = False
        for b, nxt in zip(blocks, blocks[1:] + [None]):
            if skip:
                skip = False
                continue
            if solo_screen(b) and nxt and nxt[0] == 'beat' and (not nxt[3] or solo_screen(nxt)):
                body += mir_halves((b, nxt)) if nxt[3] else mir_duo(b, nxt)
                beats += 2 if nxt[3] else 1
                skip = True
                continue
            body += mir_block(b, beats, w)
            if b[0] == 'beat' and b[3]:
                beats += 1
        chs.append((k, lab, f'<p class="statement-text mir-lede">{lede}</p>{body}', k == 'today'))
    rail = ''.join(f'\n          <li><a href="#ch-{k}"><span class="cn-no">{n:02d}</span> <span class="cn-label">{lab}</span></a></li>' for n, (k, lab, _, _) in enumerate(chs, 1))
    sections = ''.join(f'''

      <section id="ch-{k}" class="chapter mir-chapter{' is-night tone-night' if night else ''}" aria-labelledby="ch-{k}-t">
        <div class="wrap">
          {chapter_head(n, lab, f'ch-{k}-t')}
          {html}
        </div>
      </section>''' for n, (k, lab, html, night) in enumerate(chs, 1))
    refl = ''.join(f'''
              <li><h3>{hd}</h3><p>{tx}</p></li>''' for hd, tx in c['reflect'])
    reflect = f'''<div class="chapter-body grid">
            <p class="reflect-lede">{c['reflect_lede']}</p>
            <ul class="reflect-list">{refl}
            </ul>
          </div>'''
    chapters = f'''

    <div class="chapters">
      <nav class="chapter-nav" aria-label="{t['chapters_label']}">
        <ol class="wrap">{rail}
        </ol>
      </nav>{sections}
    </div>'''
    return case_cover(t, h, 'MirrorOS', MIR_SHAPE, c['desc'], (c['year'], c['company'], c['role']), cover, stage='mir') + \
        section('', 'mir-idea', mark_head(c['prologue_title'], 'mir-idea', ''), idea) + chapters + \
        section('case-section--last', 'mir-ref', mark_head(c['reflect_title'], 'mir-ref', ''), reflect) + \
        other_work(t, h, 'mirror-os')


def case_mir(lang):
    return case_shell(lang, 'mirror-os', lambda t: (MIR[lang]['title'], MIR[lang]['meta']), '#ff7a45', '#b23f14', mir_main, robots=None if SHOW_MIRROR else 'noindex')


# ---------- Colombia Tech Week & AI Summit: both brands are built from one pixel square
# The brand's strip, square by square, as in its pattern file and the owner's posts: a rhombus with a cross, two chevrons and an X. It repeats every 24 squares.
CTW_BAND = """....#.###.###...#.......
...###.###.###...#.....#
..#####.###.###...#...#.
.###.###.###.###...#.#..
###...###.###.###...#...
.###.###.###.###...#.#..
..#####.###.###...#...#.
...###.###.###...#.....#
....#.###.###...#.......""".split()
CTW_PIECES = [[('ais-revenue-1', '00'), ('wrapped-10', '20'), ('ais-basics-3', '01'), ('job-2', '12'), ('ais-post-3', '00')], [('wrapped-6', '11'), ('ais-one-pager-1', '00'), ('wrapped-2', '00'), ('ais-post-7', '20'), ('job-1', '01')],
              [('ais-post-1', '00'), ('one-pager-1', '02'), ('ais-basics-1', '20'), ('wrapped-1', '00'), ('ais-post-4', '10')], [('wrapped-4', '00'), ('ais-mail-2', '10'), ('jersey-close', '01'), ('ais-revenue-2', '00'), ('wrapped-5', '22')],
              [('ais-basics-5', '20'), ('job-3', '02'), ('ais-profiles-2', '00'), ('wrapped-3', '11'), ('ais-post-6', '00')], [('wrapped-11', '02'), ('ais-basics-7', '00'), ('agenda', '10'), ('ais-revenue-6', '01'), ('wrapped-9', '00')]]
CTW_DIGITS = {'0': '111111 111111 110011 110011 110011 110011 110011 110011 111111 111111', '2': '111111 111111 000011 000011 111111 111111 110000 110000 111111 111111',
              '4': '110011 110011 110011 110011 111111 111111 000011 000011 000011 000011', '6': '111111 111111 110000 110000 111111 111111 110011 110011 111111 111111',
              '.': '00 00 00 00 00 00 00 00 11 11', ',': '00 00 00 00 00 00 00 00 11 11 01'}


def ctw_number(n):
    """The figure on the pattern's grid, one square per cell. Returns the cells, the columns and the rows."""
    cells, x = [], 0
    for i, ch in enumerate(n):
        rows = CTW_DIGITS[ch].split()
        cells += [(x + c, r) for r, row in enumerate(rows) for c, v in enumerate(row) if v == '1']
        x += len(rows[0]) + (1 if ch in '.,' or n[i + 1:i + 2] in ('.', ',') else 2)
    return cells, x - 2, 11


def ctw_main(t, h):
    """Own structure (owner, 27-dic): the pieces of both events on a tilted surface, some of them raised, that turns straight; approach; one section per event; and the first figure of the Wrapped, woven too."""
    c = CTW[t['_lang']]; a = c['alts']
    steps = '<ol class="steps">' + ''.join(f'''
            <li class="step">
              <span class="step-stem" aria-hidden="true"></span>
              <h3 class="phase-title">{ph}</h3>
              <h4>{ih}</h4>
              <p>{ip}</p>
            </li>''' for ph, ih, ip in c['phases']) + '\n          </ol>'

    def strip(pre, label, alts, vw):
        slides = ''.join(f'<li>{pic(f"{pre}-{i}", f"(max-width: 760px) 74vw, {vw}vw", alt)}</li>' for i, alt in enumerate(alts, 1))
        return f'''<div class="tw-block" data-strip>
              <div class="tw-head"><h3>{label}</h3><span class="tw-arrows" hidden><button type="button" data-go="-1" aria-label="{c['prev']}: {label}">{ic('i-back')}</button><button type="button" data-go="1" aria-label="{c['next']}: {label}">{ic('i-back')}</button></span></div>
              <ul class="tw-slides" tabindex="0" aria-label="{label}">{slides}</ul>
            </div>'''

    def block(label, inner, cls=''):
        return f'''<div class="tw-block{(" " + cls) if cls else ""}">
              <div class="tw-head"><h3>{label}</h3></div>
              {inner}
            </div>'''
    wrapped = ''.join(f'<li>{pic(f"ctw-wrapped-{i}", "(max-width: 760px) 74vw, 29vw" if i == 1 else "(max-width: 760px) 74vw, 15vw", alt)}</li>' for i, alt in enumerate(a['wrapped'], 1))
    week = f'''<div class="tw-stack">
            <div class="tw-row tw-row--week">
              {block(c['onepager'], fig('ctw-one-pager-1', '', '(max-width: 760px) 100vw, 22vw', a['one'][0]))}
              {strip('ctw-job', c['job'], a['job'], 23)}
            </div>
            <div class="tw-block">
              <div class="tw-head tw-head--text"><h3>{c['wrapped']}</h3><p>{c['wrapped_text']}</p></div>
              <ul class="tw-wrapped" tabindex="0" aria-label="{c['wrapped']}">{wrapped}</ul>
            </div>
            {block(c['merch'], jrow(list(zip(('ctw-jersey-close', 'ctw-jersey-back', 'ctw-agenda', 'ctw-tote'), a['merch']))))}
          </div>'''
    deck = ''.join(f'<li>{pic(f"ctw-ais-deck-{i}", "(max-width: 760px) 50vw, 32vw", alt)}</li>' for i, alt in enumerate(a['deck'], 1))
    summit = f'''<div class="tw-stack">
            {block(c['deck'], f'<ul class="tw-deck">{deck}</ul>')}
            <div class="tw-row tw-row--mail">
              {block(c['mail'], '<div class="tw-mails">' + ''.join(fig(f'ctw-ais-mail-{i}', '', '(max-width: 760px) 50vw, 20vw', alt) for i, alt in enumerate(a['mail'], 1)) + '</div>')}
              <div class="tw-pair">{strip('ctw-ais-post', c['ais'][0], a['ais'], 28)}{strip('ctw-ais-basics', c['ais'][1], a['basics'], 28)}</div>
            </div>
            <div class="tw-row tw-row--posts">
              {block(c['onepager'], fig('ctw-ais-one-pager-1', '', '(max-width: 760px) 100vw, 18vw', a['one'][1]))}
              {strip('ctw-ais-revenue', c['ais'][2], a['revenue'], 20)}
              {strip('ctw-ais-profiles', c['ais'][3], a['profiles'], 20)}
            </div>
          </div>'''
    # the opening's pieces, by column; the second number is how far a piece rises off the surface (0, 1 or 2) in each of its two turns
    def raised(n, up):
        img = pic(f'ctw-{n}', '(max-aspect-ratio: 9/10) 17vh, 17vw').replace('loading="lazy"', 'fetchpriority="low"')
        return f'<span class="tw-pc" data-up="{up}"><i></i>{img}</span>'
    cols = ''.join('<span class="tw-col">' + ''.join(raised(n, up) for n, up in col) + '</span>' for col in CTW_PIECES)
    opening = f'''
    <section class="tw tw--open"><div class="tw-pin">
      <div class="tw-plane" aria-hidden="true">{cols}</div><span class="tw-veil" aria-hidden="true"></span>
      <div class="tw-copy wrap"><div class="tw-in">
        <a class="back-link" href="{h}#work">{ic('i-back')} {t['work']}</a>
        <h1>{' '.join(f'<span>{w}</span>' for w in c['h1'])}</h1>
        <p class="case-desc">{c['desc'].replace('one-pagers', '<span class="tw-nb">one-pagers</span>')}</p>
        <dl class="facts">
          <div><dt>{t['c_year']}</dt><dd>{c['year']}</dd></div>
          <div><dt>{t['c_company']}</dt><dd>{c['company']}</dd></div>
          <div><dt>{t['c_role']}</dt><dd>{t['r_vai']}</dd></div>
        </dl>
      </div></div>
    </div></section>'''
    cells, cols, rows = ctw_number(c['number'])
    d = ''.join(f'M{x} {y}h1v1h-1z' for x, y in cells)
    closing = f'''
    <section class="tw tw--end" aria-label="{t['ch_res']}" data-band="{'/'.join(CTW_BAND)}" data-cells="{' '.join(f'{x},{y}' for x, y in cells)}" data-cols="{cols}"><div class="tw-pin">
      <canvas class="tw-canvas" aria-hidden="true"></canvas>
      <div class="tw-last wrap">
        <svg class="tw-number" viewBox="0 0 {cols} {rows}" shape-rendering="crispEdges" aria-hidden="true" focusable="false"><path d="{d}"/></svg>
        <div class="tw-say"><p class="tw-count"><span class="sr-only">{c['number']} </span>{c['attendees']}</p><p class="results lede">{c['results']}</p></div>
      </div>
    </div></section>'''
    return P.format('V19: textos de Colombia Tech Week y AI Summit, tomados de las diapositivas 35 a 42 del deck') + opening + \
        section('', 'tw-approach', mark_head(c['approach'], 'tw-approach', ''), steps) + \
        section('tw-week is-night tone-night', 'tw-week', mark_head('Colombia Tech Week', 'tw-week', ''), week) + \
        section('tw-summit', 'tw-summit', mark_head('AI Summit', 'tw-summit', ''), summit) + \
        closing + \
        other_work(t, h, 'colombia-tech-week')


def case_ctw(lang):
    return case_shell(lang, 'colombia-tech-week', lambda t: (CTW[lang]['title'], CTW[lang]['meta']), '#96e631', '#00702f', ctw_main, own='ctw')


# ------------------------------------------------------------------ 404 (one file, both languages)
def lost():
    en = T['en']
    body = header(en, '@H/', '@H/es/') + sheet(en) + f'''

  <main class="lost">
    <div class="wrap">
      <h1 class="sr-only">404</h1>
      <!-- GIF aleatorio de gatos dentro del sol: clave GIPHY del dueño del sitio, cambia en cada recarga -->
      <div class="sky" aria-hidden="true" data-giphy-key="DPRlJyFbg3L9PxY5AEqfssUoabElSV2k" data-giphy-tag="cat"><span class="sun"></span><span class="rise lost-code">404</span></div>
      <span class="horizon horizon--sun" aria-hidden="true"></span>
      <div class="lost-body" data-lang-block="en">
        <p>The page you’re looking for doesn’t exist or has moved. Head back to the home page.</p>
        <a class="btn btn--sun btn--lg" href="@H/">{ic('i-back')} Back to home</a>
        <a class="giphy-credit" href="https://giphy.com" target="_blank" rel="noopener" data-giphy-credit hidden>Powered by GIPHY</a>
      </div>
      <div class="lost-body" data-lang-block="es" lang="es" hidden>
        {ES_DRAFT}
        <p>La página que buscas no existe o cambió de lugar. Vuelve al inicio.</p>
        <a class="btn btn--sun btn--lg" href="@H/es/">{ic('i-back')} Volver al inicio</a>
      </div>
    </div>
  </main>
  <script>
    /* One 404 for both languages: show Spanish when the browser prefers it. Same URL, no redirect. */
    (function () {{
      var prefs = (navigator.languages || [navigator.language || ""]).map(function (l) {{ return String(l).slice(0, 2).toLowerCase(); }});
      var saved = null; try {{ saved = localStorage.getItem("nmb-lang"); }} catch (e) {{}}
      if ((saved || prefs[0]) === "es") {{
        document.documentElement.lang = "es";
        document.querySelector('[data-lang-block="en"]').hidden = true;
        document.querySelector('[data-lang-block="es"]').hidden = false;
      }}
    }})();
  </script>
'''
    alts = [('en', BASE + '404.html'), ('x-default', BASE + '404.html')]
    return page('en', 0, body, 'Nicolas MB - Designer', en['desc'], alts, robots='noindex', absolute=True)


# ------------------------------------------------------------------ write
def write(rel, html):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html)


write('index.html', home('en'))
write('es/index.html', home('es'))
write('invest-in-bogota/index.html', case_iib('en'))
write('es/invest-in-bogota/index.html', case_iib('es'))
write('radio-a-domicilio/index.html', case_rad('en'))
write('es/radio-a-domicilio/index.html', case_rad('es'))
for slug, fn in (('vende-digital', case_vd), ('infinited', case_inf), ('pro-surge-ja', case_ps), ('col40-2018', case_col), ('deck-randomizer', case_dtr), ('mirror-os', case_mir), ('colombia-tech-week', case_ctw)):
    if PUBLISH and slug == 'mirror-os' and not SHOW_MIRROR: continue
    write(f'{slug}/index.html', fn('en'))
    write(f'es/{slug}/index.html', fn('es'))
write('404.html', lost())
print('built', ASSET_V, sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*.html')))

SLUGS = ['', 'invest-in-bogota/', 'radio-a-domicilio/', 'vende-digital/', 'infinited/', 'pro-surge-ja/', 'col40-2018/', 'colombia-tech-week/', 'deck-randomizer/'] + (['mirror-os/'] if SHOW_MIRROR else [])
urls = ''.join(f'''
  <url><loc>{BASE}{sl}</loc><xhtml:link rel="alternate" hreflang="en" href="{BASE}{sl}"/><xhtml:link rel="alternate" hreflang="es" href="{BASE}es/{sl}"/></url>
  <url><loc>{BASE}es/{sl}</loc><xhtml:link rel="alternate" hreflang="en" href="{BASE}{sl}"/><xhtml:link rel="alternate" hreflang="es" href="{BASE}es/{sl}"/></url>''' for sl in SLUGS)
write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}\n</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
write('_headers', '''# Netlify headers. These never change under the same URL: an image, font or animation that changes must get a new file name.
# The .css and .js files are left out (Netlify's default: always checked), and so is the CV, which keeps its name.
/assets/img/*
  Cache-Control: public, max-age=31536000, immutable
/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/assets/vendor/*
  Cache-Control: public, max-age=31536000, immutable
/assets/lottie/*
  Cache-Control: public, max-age=31536000, immutable

/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  Strict-Transport-Security: max-age=31536000
  # Report-only until it is checked on the live site (it cannot be tested before publishing):
  Content-Security-Policy-Report-Only: default-src 'self'; script-src 'self' 'unsafe-inline' 'inline-speculation-rules'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https://*.giphy.com; media-src 'self' https://*.giphy.com; connect-src 'self' https://api.giphy.com; frame-src 'self'; base-uri 'self'; form-action 'none'
''')
