# Versión a futuro (a-v3)

Construida el 17 de noviembre de 2026 a partir de la auditoría (`redesign/a-v2/AUDITORIA.md`). No está publicada.

## Dónde está cada versión

| Versión | Dónde | Estado |
|---|---|---|
| Actual (a-v2) | Carpeta `redesign/a-v2/` y rama `backup/a-v2-2026-11-17` | Guardada, no se toca |
| A futuro (a-v3) | Carpeta `redesign/a-v3/`, rama `redesign` | En trabajo; el generador (`redesign/tools/build.py`) ahora escribe aquí |
| Sitio en vivo | Rama `main` | Sin cambios |

Vista previa:
- Actual: https://raw.githack.com/NicolasMB83/portfolio/redesign/redesign/a-v2/index.html
- A futuro: https://raw.githack.com/NicolasMB83/portfolio/redesign/redesign/a-v3/index.html

## Qué cambió frente a la versión actual

### Vender el perfil
- **Hero:** el titular no cambia. Debajo, el texto de apoyo ahora dice cargo, ciudad, años y clientes. A la derecha hay tres cifras: 9 años de experiencia, 5 organizaciones y 2 idiomas.
- **Hora de Bogotá:** una línea con la hora local en vivo y la zona horaria (GMT−5).
- **Tarjetas de proyecto:** dicen el tipo de trabajo y el año ("Campaigns, presentations and web · 2025") en lugar del cargo.
- **Bloque "AI in my workflow":** tres frases sobre tu uso de la IA, tomadas de textos que ya tenías aprobados (ReloQuest e Invest in Bogotá).
- **Contacto:** una línea con ciudad, idiomas y disponibilidad.
- **"View portfolio"** pasa a "See the full deck", porque el enlace lleva al deck de Figma.

### Ser único
- **El día en Bogotá:** después del amanecer del hero, un sol pequeño recorre el borde derecho con el scroll. Sube rápido, se queda arriba sobre los proyectos y se pone al llegar al contacto. Se apaga con "reducir movimiento" y en navegadores sin soporte.
- **La forma de cada cliente en su tarjeta:** al pasar el cursor, suben desde el borde las ondas de Radio a Domicilio, el punto de Invest in Bogotá, los puntos de Vende Digital, los trazos de Infinited o las franjas de Pro Surge.

### Pulido
- **Jerarquía:** los títulos de sección bajan de 70 a 52 px, para que mande el titular.
- **Trayectoria plegable:** cargo, empresa y fechas siempre visibles; las viñetas se abren con "What I did". El primer cargo viene abierto. La sección pasa de unos 1875 a unos 1450 px (medido a 1440 px de ancho).
- **Celular:** se quitó la doble línea bajo "Career path".
- **Colombia 4.0:** su tarjeta ya no es un enlace roto; dice "Case study coming soon".

### Fuera del sitio
- **Imagen para compartir** (1200 × 630 px, 65 KB) en LinkedIn y WhatsApp: `assets/og.png`.
- **Título de la página:** "Nicolás Mogollón Barbosa · Visual and AI Designer".
- **Datos de persona para Google:** nombre, cargo, ciudad, idiomas y redes.

## Textos nuevos que necesitan tu sí

Están marcados en el HTML con `PROPUESTA DE TEXTO`.

| # | Dónde | Inglés | Español |
|---|---|---|---|
| V1 | Texto de apoyo del hero (revisado con `VOZ.md` el 26-nov) 27-nov (dueño): las tres cifras salieron del hero y van bajo el título de Experiencia, cuando el visitante ya vio el trabajo. | I’m Nicolás, a visual and AI designer. For nine years I’ve designed identities, campaigns and websites for public programs, universities and brands, including MinTIC, Invest in Bogotá and ReloQuest. | Soy Nicolás, diseñador visual y de IA. Llevo nueve años diseñando identidades, campañas y sitios web para programas públicos, universidades y marcas, entre ellos MinTIC, Invest in Bogotá y ReloQuest. |
| V2 | Cifras del hero | 9 years of experience · 5 organizations · 2 languages | 9 años de experiencia · 5 organizaciones · 2 idiomas |
| V3 | Línea de ubicación | ~~Bogotá, Colombia · (hora) (GMT−5)~~: retirada el 2026-11-26 (público internacional) | — |
| V4 | Título de proyectos | Work | Proyectos |
| V5 | Línea de cada tarjeta | Tipo de trabajo · año (por ejemplo "Brand, web and campaigns · 2023–2024") | Igual, traducido |
| V6 | Tarjeta de Colombia 4.0 | ~~Case study coming soon~~: ya no aplica, el caso existe (V13) | — |
| V7 | Enlace al deck | SEE THE FULL DECK | VER LA PRESENTACIÓN COMPLETA |
| V8 | Título del bloque de IA | AI in my workflow | La IA en mi flujo de trabajo |
| V9 | Rótulo de la trayectoria | What I did | Qué hice |
| V10 | Línea del contacto | GMT−5 · English and Spanish · Open to full-time roles and freelance projects | GMT−5 · Español e inglés · Disponible para empleo de tiempo completo y proyectos independientes |
| V11 | Título de la página | Nicolás Mogollón Barbosa · Visual and AI Designer | Nicolás Mogollón Barbosa · Diseñador visual y de IA |
| V12 | Vende Digital, sección nueva "Reflection" al final del caso | I’m grateful to have helped launch a program that gives small and mid-sized businesses the tools to thrive in a growing, competitive economy. · **What I contributed** (revisado con `VOZ.md` el 26-nov): I updated the logo so the program could join the ministry’s new system and people would still recognize it. Then I applied it to the whole campaign: billboards, social media and events. · **What I take away:** Putting my creativity at the service of the community made me feel part of a bigger purpose. It also showed me that design can make communication clearer, and clear communication is what ultimately helps people build new capabilities. | Agradezco haber ayudado a lanzar un programa que les da a las pequeñas y medianas empresas herramientas para prosperar en una economía creciente y competitiva. · **Lo que aporté:** Actualicé el logo para que el programa entrara al nuevo sistema del ministerio sin perder lo que la gente reconocía, y lo llevé a toda la campaña, de las vallas a las redes sociales y los eventos. · **Lo que me llevo:** Poner mi creatividad al servicio de la comunidad me hizo sentir parte de un propósito más grande. También me mostró que el diseño puede hacer más clara la comunicación, y una comunicación clara es lo que, al final, ayuda a las personas a desarrollar nuevas capacidades. |
| V13 | Caso nuevo Colombia 4.0 (`col40-2018/`) | Textos en inglés tal como están publicados en Framer, sin la duración ("8 weeks"). Nuevos: títulos "Social media, speakers and the event" y "Objectives and challenges", la cifra "+62,000 attendees" y los textos alternativos de las imágenes. Errores del texto publicado para que decidas si se corrigen: "COl40’s" → "Col40’s"; "additional material were required" → "additional materials were required"; "along the whole Ministry of ICT design team" → "alongside the whole…" | Traducción fiel; "Redes sociales, conferencistas y el evento", "+62.000 asistentes" |
| V14 | Vende Digital en cuatro actos | **The change:** In 2022, with new leadership, the Ministry of ICT brought all its programs under one visual system, “Hechos que conectan” (Facts that Connect): fuchsia, flat colors and topographic lines. Vende Digital already existed, and I had designed its 2021 pieces. Now it had to join the new system without losing what people already recognized. · **What I kept, what I changed:** Kept: The name, the shopping cart inside the “d”, and the blue and pink. · Removed: The gradients and the detailed cart illustration, which clashed with the new flat system. · Redrew: The cart as a single line, so it lives with the system’s topographic lines. · Comparador: “Drag the line, or use the arrow keys, to compare the 2020 launch logo with my 2022 update.” (el logo anterior es del lanzamiento, diciembre de 2020) Salen los objetivos publicados y el gráfico del programa. | **El cambio:** En 2022, con una nueva dirección, el Ministerio TIC unificó todos sus programas bajo un mismo sistema visual, “Hechos que conectan”: fucsia, colores planos y líneas topográficas. Vende Digital ya existía, y yo había diseñado sus piezas de 2021. Ahora tenía que entrar al nuevo sistema sin perder lo que la gente ya reconocía. · **Qué conservé y qué cambié:** Conservé / Quité / Redibujé (traducción fiel). · Comparador: “Arrastra la línea, o usa las flechas del teclado, para comparar el logo de lanzamiento de 2020 con mi actualización de 2022.” |
| V15 | Vende Digital: rótulos de las dos versiones y texto alternativo | “2020 · Launch banner”, “2022 · The same banner in the new system”. Salen el comparador y su instrucción. | “2020 · Banner de lanzamiento”, “2022 · El mismo banner en el nuevo sistema” |
| V16 | Vende Digital: reproductor de historias con la interfaz de Instagram (cuenta @ministeriotic) | Interfaz: “ministeriotic”, “2h”, “Send message”. Textos alternativos: “Story 1 of 3: why to join Vende Digital”, “Story 2 of 3: the launch”, “Story 3 of 3: a call to merchants”. Controles (solo lectores de pantalla): “Pause stories” / “Play stories”, “Previous story”, “Next story”, “View story 1 of 3”, “Story 1 of 3”, región “Vende Digital stories on Instagram”. El avatar sale del bloque MinTIC de la misma historia; sin insignia de verificada. | “ministeriotic”, “2 h”, “Enviar mensaje”; “Historia 1 de 3: por qué inscribirse en Vende Digital”, “Historia 2 de 3: el lanzamiento”, “Historia 3 de 3: una invitación a los comerciantes”; “Pausar historias” / “Reproducir historias”, “Historia anterior”, “Historia siguiente”, “Ver historia 1 de 3”, “Historia 1 de 3”, “Historias de Vende Digital en Instagram” |
| V17 | Caso nuevo: Deck Text Randomizer (producto propio, `deck-randomizer/`) y sección nueva del inicio “Product design” Ajuste del 27-nov (pedido del dueño): en “Shipping it” se quitó “and protected code” / “y el código protegido”; la protección del código no se cuenta en el caso. Diapositiva de la demostración más compleja (27-nov, pedido del dueño): párrafo, viñetas y un gráfico de barras; el gráfico no cambia (en la app los gráficos están apagados por defecto) pero su título sí, porque es una caja de texto. Textos de la diapositiva ficticios (Northwind) por aprobar: EN título “Online sales grew faster than any other channel”, párrafo sobre pedidos móviles (+24 %), tres viñetas y “Online revenue by quarter”; ES equivalente. Ajuste 27-nov: las cifras del gráfico también cambian y las barras siguen a las cifras nuevas (pedido del dueño); el texto largo ya no se monta sobre la fuente (la diapositiva crece). | Todos los textos son nuevos y están en `DTR` (`redesign/tools/projects.py`): descripción, “The problem”, “How it works”, la diapositiva de ejemplo (empresa ficticia “Northwind”, cifras inventadas para la demostración), “From a form to a product” con los cinco pasos de Figma, “The icon”, “Shipping it”, “Reflection”, textos alternativos y la frase del inicio (ver la segunda reescritura más abajo) Los hechos vienen del README de la app, la página de Gumroad, el código y el archivo de Figma “Randomizer”. Los nombres de los modos, sus frases y los botones (“Latinize”, “Shuffle it”…) son los de la app y quedan en inglés en los dos idiomas. Sección nueva (pedida por el dueño el 26-nov): “Why not a website, or an AI?” con “Not a website”, “Not an AI chat” y “An offline app”; en “Shipping it”, “Private by design” pasó a “Drag and drop” para no repetir. Ajustes del 26-nov con las respuestas del dueño: el problema empieza con su portafolio y suma que una IA también cambia fuentes, márgenes y elementos; “hours of work now take seconds”; el paso 3 explica los bancos de palabras temáticos; “Honest limits” cuenta por qué los gráficos fueron lo más difícil (datos en una hoja de Excel incrustada); la demostración arranca en “Original text” y cambia a “Randomized · <modo>”. Cuadro nuevo “The app, part by part” (opción B elegida por el dueño, en versión contenida): la app reconstruida en HTML, cámara y desenfoque; botones “Drop”, “Choose”, “Preview”, “Tune”, “Run” y una línea que cambia con cada uno (frase de entrada: “One job: rewrite every word and leave everything else where it was.”). Reescritura del 26-nov con la voz del dueño (`VOZ.md`): sin revelaciones con dos puntos, sin “no es X, es Y”, sin aforismos ni títulos de eslogan; se quitó “that is what makes them share it” porque aún no hay compradores. Títulos que cambiaron: “What it keeps”, “What it protects”, “About the same length”, “Capitals and punctuation”, “Numbers”, “From the first draft to the final app”, “Your original stays safe”, “What it doesn’t do”. Segunda reescritura del 26-nov, con la skill `humanizer` y la guía `VOZ.md` hecha a partir de 929 mensajes del dueño: el español se escribió primero, desde sus propias palabras en el chat (“Todo empezó armando mi portafolio”, “la hice por necesidad, para mí”, “no me daban tranquilidad”), y el inglés es una traducción cercana. Títulos que cambiaron: “What it had to respect”, “What it had to protect”, “From the first sketch to the final app”. Frase del inicio: “Tools I design and build myself, usually because I needed them first in my own work.” Tercera versión del 26-nov (regla del dueño: la voz del chat es interna; el sitio es voz pública): el protagonista es el usuario y el producto, “yo” solo en el origen y en la reflexión, y al usuario se le habla de tú/you. Frase del inicio: “Tools for designers, designed and built from a problem in real work.” / “Herramientas para diseñadores, diseñadas y programadas a partir de un problema del trabajo real.” Crédito a la IA (pedido del dueño, 26-nov): el código lo escribió mayormente la IA, en muchas iteraciones; él definió el problema, prototipó en Figma, diseñó la interfaz y dirigió cada versión. Rol: “Product design and direction, AI-assisted code” / “Diseño y dirección del producto, código con IA”; tarjeta del inicio: “Product design with AI · macOS app · 2026”; cambian “Shipping it” y la reflexión. Por confirmar: año 2026, rol “Product designer and developer”, empresa “Own product”. | Traducción fiel en `DTR['es']`: “Diseño de producto”, “El problema”, “¿Por qué no una página web, o una IA?” (“No una página web”, “No un chat de IA”, “Una app sin conexión”), “Arrastrar y soltar”, cuadro “La app, parte por parte” (botones “Soltar”, “Elegir”, “Ver”, “Ajustar”, “Ejecutar”), “Cómo funciona”, “De un formulario a un producto”, “El ícono”, “Lanzarlo”, “Reflexión”; rol “Diseñador y desarrollador del producto”, empresa “Producto propio”. |
| V18 | Bloque "AI in my workflow" del inicio: fila nueva con Deck Text Randomizer y su tarjeta a la mitad del ancho de una tarjeta de proyecto (26-nov). Imagen de la tarjeta (27-nov): ya no es la portada de Gumroad (vieja y ilegible en pequeño); es un fotograma de cine de la app real: cámara inclinada y cerca de la barra de modos, foco corto, luz cálida y grano, como el film del caso (`tools/dtr_card.py` → `dtr-still`; el dueño descartó antes un titular con su versión aleatoria). La portada del caso también usa ahora este fotograma (27-nov, pedido del dueño), con texto alternativo nuevo por aprobar: EN “Close-up of the Deck Text Randomizer app: the mode bar in focus, with Bacon ipsum selected” · ES “Primer plano de la app Deck Text Randomizer: la barra de modos en foco, con Bacon ipsum elegido”. La portada de Gumroad (`dtr-cover`) ya no se usa en el sitio; sus archivos siguen en `assets/img`. Film del caso (27-nov): fondo oscuro y cálido como el fotograma, y el cuadro va al lado de la lista de los cinco pasos (7 + 4 columnas) en vez de los botones en fila; cada paso es un botón que mueve la cámara y el texto de todos queda visible. Sin texto nuevo. Rótulo de la demostración (“Randomized · Corpo Ipsum”) al tamaño de los títulos de las reglas. | Rótulo “Deck Text Randomizer”. Texto: “Designed a macOS app for designers and directed AI to write most of its code, from the first script to the store.” | “Diseñé una app para macOS para diseñadores y dirigí a la IA para que escribiera la mayor parte del código, desde el primer script hasta la tienda.” |

Tres datos que debes confirmar:
- **V1 y V2, "nueve años":** los conté desde junio de 2017, tu primer cargo en la trayectoria.
- **V2, "5 organizaciones":** son las cinco de tu trayectoria (ReloQuest, Invest in Bogotá, Ondas y Ecos, Areandina y MinTIC).
- **V10, disponibilidad:** puse empleo y proyectos independientes porque al inicio dijiste que el sitio era para reclutadores y clientes por igual.

## Lo que recomendé y no está, y por qué

| Recomendación | Por qué no está |
|---|---|
| Cifras de resultados (alcance, campañas, tiempo ahorrado) | No las tengo y no las invento. Las tres del hero son hechos que salen de tu trayectoria. |
| Ejemplo real de IA (encargo → resultado de la IA → pieza final) | Necesito el material. |
| "Sobre mí" y testimonios | Necesito tus frases y las citas. |
| El sol como ventana al trabajo | Compite con el sol suave que pediste; lo dejé como alternativa. |
| Redibujar las ilustraciones de servicios y atenuar animaciones | Son decisiones tuyas. |
| Analítica | Requiere abrir una cuenta (Plausible o Umami). |

## Base técnica (17 de noviembre de 2026)

Nada de esto cambia cómo se ve el sitio: las capturas de las 8 páginas, en escritorio y celular, son idénticas píxel a píxel antes y después.

| Qué | Antes | Ahora |
|---|---|---|
| Pintado del texto principal del inicio (LCP, en local) | 1880 ms | 344 ms |
| Saltos de diseño al cargar (CLS) | 0 | 0 |
| CSS | 84 KB, con estilos de prototipos descartados | 76 KB, sin reglas que ninguna página use |

- **Pintado más rápido:** el texto de apoyo del hero esperaba detrás de una animación de aparición; ya no. Cada página precarga el peso de fuente que pinta primero (700 en el inicio, 600 en los casos).
- **Navegación instantánea:** al posar el cursor o tocar un enlace interno, Chrome y Edge preparan la página siguiente. Los demás navegadores lo ignoran sin efecto.
- **Buscadores:** `sitemap.xml` con las 12 páginas y sus dos idiomas, `robots.txt`, y datos estructurados en cada caso (la obra, su autor y su lugar en el sitio).
- **Servidor (Netlify):** archivo `_headers` con caché de un año para `assets/` y cabeceras de seguridad. La política de contenido (CSP) va en modo "solo informar" hasta verificarla en el sitio publicado, porque no se puede probar antes.
- **Robustez:** estilos para modo de alto contraste y para imprimir; ícono para la pantalla de inicio del celular.
- **Pruebas dentro del repositorio** (`redesign/tools/qa/`): antes vivían en una carpeta temporal que se puede borrar.
  - `qa.js`: accesibilidad, anchos de 320 a 2560 px, sin JavaScript y movimiento reducido.
  - `measure.js`: peso, peticiones, LCP y CLS por página.
  - `snap.js` y `diff.py`: capturas de referencia y comparación píxel a píxel, para refactorizar sin miedo.
  - `prune_css.py` (en `redesign/tools/`): quita el CSS que ninguna página usa.

Regla nueva: una imagen o fuente que cambie debe cambiar de nombre, porque el navegador la guarda un año.

Fuentes: [umbrales de Core Web Vitals 2026](https://corewebvitals.io/core-web-vitals) (LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1), [Chrome: prerender con reglas de especulación](https://developer.chrome.com/docs/web-platform/prerender-pages), [caché en Netlify](https://netli.fyi/blog/netlify-headers-and-caching). Una fuente no oficial dice que Netlify puede duplicar `Cache-Control`; hay que comprobarlo al publicar.

## Fuentes de esta ronda

- Imagen para compartir: [guía 2026 de tamaños](https://dev.to/grabbit/open-graph-image-sizes-and-dimensions-the-complete-2026-guide-1k16) y [env.dev](https://env.dev/guides/opengraph-image-sizes). 1200 × 630 px sirve en todas las plataformas. Las fuentes no coinciden en el límite de WhatsApp (300 o 600 KB); la imagen pesa 65 KB.
- Trayectoria plegable: [MDN](https://developer.mozilla.org/docs/Web/HTML/Element/summary), [Scott O’Hara](https://www.scottohara.me/blog/2022/09/12/details-summary.html) y la [guía de accesibilidad del gobierno de Nueva Zelanda](https://govtnz.github.io/web-a11y-guidance/wct/disclosures-and-accordions). Un título dentro del botón que pliega pierde su papel de título en algunos lectores de pantalla; por eso el cargo queda fuera y solo se pliegan las viñetas.
- Sol ligado al scroll: [web.dev, octubre de 2026](https://web.dev/blog/web-platform-10-2026) y [Chrome for Developers](https://developer.chrome.com/docs/css-ui/scroll-driven-animations). Firefox 159 lo activó en octubre de 2026; en versiones anteriores el sol simplemente no aparece.

Nota 27-nov (dueño): se retiró el sol del día que bajaba por el borde derecho (`.day-sun`) y los enlaces a proyectos bajo cada servicio. Servicios: primero se probaron dibujos con arcos, astas y puntos (el dueño los rechazó); quedó un amanecer con el sol del sitio, un poco más alto en cada columna, en vez de las ilustraciones orgánicas; los textos de los servicios no cambiaron (siguen genéricos: candidatos a la pasada de voz).

Nota 27-nov (dueño): se quitó del inicio el bloque “AI in my workflow” / “La IA en mi flujo de trabajo” (con la fila y la tarjeta de Deck Text Randomizer de V18). Deck Text Randomizer sigue en el inicio en la sección de productos.

Nota 24-dic (dueño): los servicios quedan solo con título y descripción, sin soles, dibujos ni imágenes. El dueño eligió la lista: título grande a la izquierda, descripción a la derecha y una línea fina entre servicios. Las otras pruebas de solo texto están en `proto-mockups/svc-text.html`. Los textos no cambiaron.

Nota 24-dic (dueño): auditoría del inicio. El dueño comparó diez cambios en `proto-mockups/compare.html` y se quedó con los ocho primeros:

1. Espacio entre palabras de Clash Display (`--ws-display: 0.09em`), en todo el sitio.
2. Sin el punto suelto en el aro de las flechas (`.go-ring`).
3. Frase nueva de "Product design", debajo del título. EN: "My own products, each one born from a real problem. I design and build them." ES: "Productos propios que nacen de un problema real. Los diseño y los construyo." Aprobada.
4. Título visible "Services" / "Servicios", nombres de servicio un tamaño más pequeños y "SERVICES" / "SERVICIOS" en el menú, en vez de "ABOUT" / "SOBRE MÍ". Aprobado.
5. Portadas con trabajo real: Invest in Bogotá (`iib-abc-guide`, ya sin animación), Colombia 4.0 (`col40-badge`) y Pro Surge JA (`ps-overview`). **Revertido el 25-dic (dueño):** prefiere las portadas anteriores; vuelven la animación de Invest in Bogotá, `col40-cover` y `prosurge-cover`.
6. "See the full deck" / "Ver la presentación completa" sin mayúsculas sostenidas, los dos botones de contacto con la misma fuente y una sola línea continua en Trayectoria.
7. El texto de cada producto empieza a la altura de la imagen.
8. Sin el ícono de correo en las redes: el correo ya está escrito arriba.

No eligió las dos ideas con el logo: 9 (letras como ventanas) y 10 (el sol como ventana).

Nota 25-dic (dueño): auditoría de los casos. El dueño comparó seis arreglos en `proto-mockups/cases.html` y se quedó con los seis. Ningún texto cambió:

1. Invest in Bogotá: el video de SIGO es 16:9 y se mostraba en 5:4; ahora llena el panel completo (póster nuevo `sigo-poster-wide.jpg`).
2. MirrorOS: una pantalla vertical sola salía a la mitad de su tamaño. Ahora va a tamaño completo con su texto y el siguiente al lado (`mir_duo`), o dos comparten fila (`mir_halves`).
3. MirrorOS: los siete capítulos caben en la barra desde 1280 px.
4. Celular: sin huecos en los grupos impares; la última pieza toma todo el ancho y tres pantallas verticales van en una fila.
5. Infinited: los tres pasos suben lo mismo, y en celular la portada muestra completo el logo de Areandina.
6. "Otros trabajos": cada caso enlaza a los dos siguientes (`WORK_ORDER`), así cada proyecto aparece dos veces. Tarjeta nueva de MirrorOS: `mir-card-duo` (recorte de `mir-card-sky`).

Por decidir (contenido, lo da el dueño): cifras de Radio a Domicilio, resultados de Invest in Bogotá, la tienda en línea de Pro Surge JA y su nombre, y "COl40’s" en Colombia 4.0 (V13).

Nota 25-dic (dueño): en Colombia 4.0 (EN) se corrigieron "additional materials were required" y "alongside the whole Ministry of ICT design team". "COl40’s" se deja como está: el dueño no pidió cambiarlo.

Aprobado y en las páginas reales (25-dic, EN y ES): Colombia 4.0 abre con el trabajo y cierra en un solo cuadro. Generador: `col_main()` y `col_poster()` en `tools/build.py`; estilos y script propios en `assets/col40.css` y `assets/col40.js`, que solo carga este caso (`own=` en `case_shell`). La maqueta `proto-mockups/col40.html` queda como registro.

- El post real de "Video juegos" se abre en sus capas en 3D y se arma con el scroll; detrás salen los otros dos posts y quedan en fila.
- Orden pedido por el dueño (25-dic): apertura hasta los tres posts → Objetivos y retos → Mi enfoque → Redes, conferencistas y evento → cierre.
- Las fotos del evento (tarima, charla, entrada) van quietas en la galería. Solo se anima la foto de noche: "+62,000" sube detrás del arco con "attendees" debajo, la foto se va a negro y el párrafo de Resultados aparece en el mismo cuadro. Sale el título "Results" (pedido del dueño). Los demás textos son los publicados.
- Las capas (`assets/img/col40-l-*.webp`) y el recorte del arco (`assets/img/col40-night-front.webp`) salen de las piezas y fotos originales. Con "reducir movimiento" la página queda quieta y completa.

Aprobado y en las páginas reales (25-dic, EN y ES): Invest in Bogotá con el punto rojo como hilo. Generador: `iib_main()` e `IIB_PIECES` en `tools/build.py`; estilos y script propios en `assets/iib.css` y `assets/iib.js`, que solo carga este caso (`own='iib'`). La maqueta `proto-mockups/iib.html` queda como registro; no volver a correr `iib_build.py`, porque recorta la página anterior.

- El punto rojo se divide en cuatro: cada pieza (guía ABC, revista, MICE, Convention Bureau) sale de él en su propio círculo, viaja a su lugar y se abre en el camino. El dueño encontró lenta la versión anterior (pantalla roja con "Una idea · que nace · en Bogotá" y la guía sola); se quitó. Ese texto sigue en el video de "Slides". `iib-letters.json` ya no se usa.
- Regla del dueño (25-dic): intros balanceadas, demasiado scroll perjudica la UX. La apertura pasó de 3,5 pantallas de scroll a 1,3 y luego a 0,6 (las cuatro piezas listas a las 0,5); el cierre, de 2,1 a 1,4 y luego a 0,6. La de Colombia 4.0 mide 2,2 y el dueño la aprobó así (25-dic).
- Orden: apertura → Objetivos → Campañas, presentaciones y web (quieto, con el video original en "Slides") → cierre.
- Cierre (25-dic): punto → Bogotá → información. El punto se abre en una panorámica de día, con los cerros orientales, y el párrafo publicado de la agencia queda abajo, en el mismo cuadro. Mide 0,6 pantallas de scroll. Antes usaba la plaza La Santamaría; el dueño pidió cambiarla por una panorámica de Unsplash.
- La teselación de carga no va sobre el video de "Slides" (regla en `iib.css`).
- Foto (elegida por el dueño, 25-dic): panorámica de Victor Rosario (Bogotá, 22 de julio de 2023), Unsplash License (gratis, uso comercial permitido, crédito no obligatorio): https://unsplash.com/photos/t-vlEanyMaE. En `assets/img/iib-bogota-cerros-*.webp`, sin retoques. Se ven Monserrate, la torre Colpatria, BD Bacatá y Atrio. Descartada por el dueño: la nocturna de Faber Leonardo (nPKUs6r9tZA). Alternativas vistas: atardecer (PqeVI2i61RY) y blanco y negro (_5GUMq5TgXw).
- <!-- PROPUESTA DE TEXTO --> Alternativo nuevo: "Panoramic view of Bogotá: Monserrate and the eastern hills behind the downtown towers" / "Panorámica de Bogotá: Monserrate y los cerros orientales detrás de las torres del centro".

Aprobado y en las páginas reales (25-dic, EN y ES): Radio a Domicilio, dentro del banner y hacia el tablero de marca. Generador: `rad_main()` en `tools/build.py`, vectores en `tools/parts/rad-shapes.json`; estilos y script propios en `assets/rad.css` y `assets/rad.js` (`own='rad'`); imágenes `rad-board-*` y `rad-voice-1023`. La maqueta `proto-mockups/rad.html` queda como registro; no volver a correr `rad_build.py`, porque recorta la página anterior. Se retiraron de `site.css` el telón (`.cover-stage--curtain`) y las ondas (`.waves`), que solo usaba esta página.

- Apertura (0,6 pantallas de scroll): la primera pantalla es el banner "La radio en casa" a tamaño completo; la cámara retrocede y gira 12° hasta dejarlo en su sitio dentro del tablero de marca publicado. Medidas del banner en el tablero (3146 × 1835): esquina 742, 540; 1406 × 790; giro −12,000°; cantante en 304, 52,9 a escala 1,0294; letrero en 61,2, 217,4 a escala 1,017.
- Orden: apertura → 01 Objetivos → 02 Proceso → 03 Marca, web y campañas (quieto) → cierre → próximos pasos y Behance. Cierre (0,6 pantallas): el micrófono del logo se abre en amarillo y los resultados quedan al lado, sin el título "Results".
- Sale el menú fijo de capítulos (con las escenas estorba). Textos: los publicados, sin cambios.
- Piezas tomadas, solo lectura, de `Documents/Antigravity/Radio a Domicilio/assets` (vectores del logo, letrero, micrófono y recorte de la cantante) y el tablero original de Framer.
- Las ondas del micrófono se animan dos veces al abrir y paran antes de 5 s (WCAG 2.2.2).

Bordes claros en las imágenes (25-dic, a pedido del dueño): 25 imágenes traían de Framer una línea clara de 1 a 4 px en el borde. Se recortaron 4 px por lado desde el original en Pro Surge JA (9), Infinited (8), Colombia 4.0 (3), Invest in Bogotá (2), Vende Digital (2) y Radio a Domicilio (1). Las dos piezas del logo de Pro Surge se redibujaron con el vector a 1240 px. Los archivos nuevos cambian de nombre por su ancho; los anteriores siguen en `assets/img` porque las maquetas los usan.

Aprobado y en las páginas reales (25-dic, EN y ES): Pro Surge JA. Generador: `ps_main()` y el trazo de la S (`PS_UP`, `PS_LOW`, `PS_S`) en `tools/build.py`; estilos y script propios en `assets/ps.css` y `assets/ps.js` (`own='ps'`); imágenes `ps-board-*`, `ps-storm-*`, `ps-stand-*`. La maqueta `proto-mockups/ps.html` queda como registro; no volver a correr `ps_build.py`, porque recorta la página anterior.

- La S del logo es un rayo. Apertura (0,6 pantallas de scroll), elegida por el dueño el 25-dic: fondo todo azul; la cola de la S es una repisa blanca que cruza la página, con una caja azul (Fridge Guard) y una roja (Surge Guard) apoyadas, y las palabras debajo. Al bajar, el rayo sale disparado, las dos mitades se separan y aparece el tablero de marca.
- Seis alternativas para la primera pantalla en `proto-mockups/ps-options.html` (`ps_options.py`, `ps_compare.py`): lado azul, cara a cara, la repisa, la tormenta dentro de la S, la persona con el casco y la página como caja. El dueño eligió la repisa, con fondo azul y dos cajas.
- Orden: apertura → Objetivos → Mi enfoque → Identidad, empaques y redes (quieto) → cierre → Próximos pasos y Conclusiones. Cierre (0,6 pantallas): calle a oscuras, cae el rayo, vuelve la luz y la cámara baja de la tormenta a la vitrina de Pro Surge, con los resultados abajo.
- Textos: los publicados, sin cambios. Desaparece el título "Results"; "Conclusions" pasa a rótulo.
- Originales del dueño, solo lectura: `~/Desktop/00-pro-surge/` (cajas a 5000 px, foto de la tormenta de Pexels a 6232 px, empaques a 2500 px, posts a 1001 px). Los empaques y el post de Surge Guard ya usan esas versiones. Los posts grandes de Fridge Guard (`2x/FG.jpg`, tapa de garantía en un tomacorriente) y Security Voltage Monitor (`2x/SV.jpg`, con el lema abajo) son otras versiones: se dejaron los publicados hasta que el dueño decida.

Infinited, tres direcciones (25-dic, sin aprobar) en `proto-mockups/inf-options.html` (`inf_options.py`, `inf_compare.py`): 1 el estudiante delante del nombre sobre verde plano, 2 el muro sin fin de piezas, 3 los anillos de "Yo escalo". Recortes de personas en `proto-mockups/img/inf-man-948.webp` e `inf-three-900.webp`. El sitio no se ha tocado.

Prueba con el motor de Safari (25-dic): los seis casos, el inicio, MirrorOS y Deck Text Randomizer en WebKit, a tamaño de celular y de portátil (no es un iPhone real). Un arreglo: en Radio a Domicilio, Safari solo repintaba la caja del banner y el tablero quedaba a medias; ahora `.rd-live` lleva un borde transparente de 2600 px que cubre toda el área (`rad.css`, `rad.js`). Para capturar WebKit hay que usar la imagen de la ventana: `takeSnapshot` aplana la perspectiva y muestra errores que no existen.

Prueba en el simulador de iPhone (25-dic; iPhone 18 Pro, iOS 27.3, Safari real, con el dedo): apertura y cierre de los seis casos, y la primera pantalla del inicio, MirrorOS y Deck Text Randomizer. Un arreglo: Safari pinta de un color plano la franja detrás del reloj y la de la barra de abajo, y ese color no era el de la escena (franja clara sobre portadas oscuras, franja oscura bajo el naranja de Colombia 4.0). El color sale de dos sitios: el fondo del `body` cuando se ve el menú, y el fondo de la sección mientras la escena está fija. Por eso cada caso fija el del `body` en su CSS (`.page-chapters`), `site.js` lo devuelve al papel al pasar la apertura y lo cambia en el cierre, `main` lleva su propio fondo para taparlo, y Colombia 4.0, Pro Surge, Radio y Vende Digital cambian el de la sección con la escena. No sirve alargar la escena ni usar `theme-color`: Safari los ignora. En computador nada cambia.

Colombia 4.0, apertura (25-dic, pedido del dueño): los momentos 2 y 3 son uno solo. Antes el post se enderezaba, paraba y después asomaban las hojas amarilla y azul; ahora salen de debajo mientras el post cae en su sitio, en el mismo plano y con la misma cámara, y luego se abren las tres. Quedan tres momentos: portada, post con sus hojas, los tres en fila. La apertura pasa de 3,24 a 2,88 pantallas (`col40.js`: `T` 224 → 188).

Colombia 4.0, fondo (25-dic, pedido del dueño): el naranja se vuelve el azul de la página entre el momento 1 y el 2, no después. El naranja se recoge hacia el post como una luz que baja (`.cx-field`, un degradado radial que se encoge) y los bordes pasan por el magenta de la campaña oscurecido, para que el medio no quede café ni ladrillo. Sale el campo naranja de borde duro que se cerraba antes del momento 3.

MirrorOS, oculto (25-dic, pedido del dueño; solo local, sin commit ni push): fuera del inicio, de "Otros trabajos" y del sitemap, en los dos idiomas. Las páginas se siguen generando, sin enlaces y con `noindex`, para trabajar en ellas. Todo vuelve con `SHOW_MIRROR = True` en `build.py`. Antes de publicar con MirrorOS oculto, no subir `mirror-os/` ni `es/mirror-os/`.

Scripts de Illustrator (25-dic; V19, textos aprobados por el dueño; solo local): "Ultimate Grid" y "Artboard Toolkit for Facebook" entran en "Diseño de producto" como tarjetas pequeñas bajo Deck Text Randomizer. Abren su página de Gumroad en otra pestaña; sin caso de estudio (el dueño: no lo necesitan). El dueño eligió sus portadas de Gumroad (opción B) sobre las dibujadas (A, en `proto-mockups/prod-cards.html`). Datos en `SCRIPTS` (`projects.py`), `script_cards()` en `build.py`, `.scripts` en `site.css`, imágenes con `tools/script_images.py`. No se muestran precios ni ventas.

Experiencia, ReloQuest (25-dic, pedido del dueño; solo local): "ReloQuest’s main website" pasa a "ReloQuest’s B2C website"; en español, "del sitio web principal" pasa a "del sitio web B2C".

Lanzamiento (25-dic, "Launch it" del dueño; en vivo, `main` 1751380): `tools/publish.py <copia de main>` escribe el sitio en vivo: direcciones reales (`/infinited/`), sin notas en el HTML, sin MirrorOS, y conserva `ads/`, `case-studies/`, `ibb-sigo.lottie`, `assets/cv` y `assets/link-to-behance`. Las tres animaciones de portada ya son locales (`assets/lottie/`): nada carga de Framer. Caché de un año solo para imágenes, fuentes, animaciones y vendor; el CV conserva su nombre y no entra. La copia del sitio anterior está en `portfolio-local/backups/live-site-2026-12-25` y en GitHub en `backup/original-framer-2026-11-01` (idéntica a `main`, 0e85ddf).

Vende Digital, logo del cierre (25-dic, pedido del dueño; en vivo desde el 26-dic, `main` a91c14b): el contorno blanco de cada letra se comía la letra vecina (n, D, g, t) y las ruedas tapaban las íes. Ahora es como en el logo original: una sola silueta blanca detrás de todo el logo (`<use class="o">`, trazo de 23, medido en `vd-key-visual`), con el interior del carrito blanco y las ruedas como puntos azules.

Infinited (25-dic, aprobado e integrado en EN y ES): el muro sin fin. `inf_main()` e `INF_ROWS` en `build.py`, `assets/inf.css`, `assets/inf.js` (`own='inf'`). Maqueta de origen: `proto-mockups/inf-wall.html` (no volver a correr `inf_wall_build.py`, `inf_build.py` ni `inf_options.py`: recortan de la página anterior). La versión de los anillos (`proto-mockups/inf.html`) queda como registro, no elegida.
- Orden: apertura (0,6 pantallas) → Proceso, con las tres fases en la misma línea → galería sin `inf-overview` y con redes sociales compacta (`.posts-grid`) → cierre (0,6 pantallas) con "Yo escalo con Infinited" encendida junto a los resultados.
- Textos: los publicados, sin cambios. El título "Results" / "Resultados" queda como nombre accesible del cierre.
- Salieron `SHAPE_INF` y `results_block()` de `build.py`, y `.rings`, `.g-3` y `.cover-shot--whole` de `site.css`. `inf-overview-*` se conserva en `assets/img` porque lo usan las maquetas.
- Con esto, los seis casos de cliente tienen su propia apertura y su propio cierre.

Infinited, cambios pedidos por el dueño sobre la maqueta (25-dic), en las dos maquetas (`inf_common.py`, `inf-common.css`): las tres fases del proceso empiezan en la misma línea; sale la imagen `inf-overview` de la galería; redes sociales pasa a dos bloques compactos (una pieza grande con ocho pequeñas y una fila de tres). En el cierre de los anillos, el logo y los anillos van a la izquierda y el párrafo, alineado a la izquierda, a la derecha (en ventanas altas y celulares, el párrafo va debajo).

Infinited, maqueta animada de la dirección 2, "El muro sin fin" (25-dic, pedida por el dueño después de ver la 3, que no lo convenció del todo; sin aprobar) en `proto-mockups/inf-wall.html` (`inf_wall_build.py`, `inf-wall.css`, `inf-wall.js`).
- Apertura (0,6 pantallas): las 16 piezas en tres filas que se repiten en un plano inclinado en perspectiva, con el nombre grande delante; al bajar, el muro se endereza en una grilla. Las filas se deslizan solas unos 3 segundos al cargar y paran (WCAG 2.2.2); después solo se mueven con el scroll.
- Orden: apertura → Proceso → galería (sin cambios) → cierre. Cierre (0,6 pantallas): el muro vuelve, se oscurece y queda encendida "Yo escalo con Infinited" junto a los resultados. "Results" queda solo como nombre accesible.
- Textos: los publicados, sin cambios. Solo usa imágenes ya publicadas.

Infinited, maqueta animada de la dirección 3, "Yo escalo" (25-dic, elegida por el dueño, sin aprobar para las páginas reales) en `proto-mockups/inf.html` (`inf_build.py`, `inf.css`, `inf.js`; el logo en blanco sale de la imagen publicada con `inf_logo.py`, porque no hay vector).
- Apertura (0,6 pantallas): los tres estudiantes del banner delante de los anillos; la cámara pasa por los anillos (un túnel en perspectiva) hasta tres piezas: Growth Hacker, Crecer y Da el primer paso. En ventanas altas las piezas van en columna.
- Orden: apertura → Proceso → galería (sin cambios) → cierre. Cierre (0,6 pantallas): los anillos se cierran alrededor del logo y aparecen los resultados. "Results" queda solo como nombre accesible.
- Textos: los publicados, sin cambios. Versión quieta sin script, con movimiento reducido y, solo en el cierre, donde el texto no cabe (320 px y celular acostado).

Vende Digital (25-dic, aprobado e integrado en EN y ES): `vd_main()` en `build.py`, `tools/parts/vd-shapes.json`, `assets/vd.css`, `assets/vd.js`, imagen `vd-in-hand-800/1200` (`tools/vd_phone.py`). Maqueta de origen: `proto-mockups/vd-hand.html` (no volver a correr `vd_hand_build.py`: recorta de la página anterior).
- Apertura (0,6 pantallas): la foto del celular; la historia 2 en alta va encima de la pantalla con las cuatro esquinas medidas en la foto. La cámara entra al celular y sale entre las tres historias.
- Cierre (0,6 pantallas): del logo (vector) a la valla en la calle, y los resultados abajo. Sin título "Results" visible.
- Galería: la foto del celular pasa a ser la portada; el key visual comparte fila con la foto del evento. La valla sale de la portada y queda en el cierre.
- Textos: los publicados, sin cambios. El título "Results" / "Resultados" queda como nombre accesible del cierre.
- Salieron de `site.css` los estilos de la portada anterior (`.links`, `.link-line`, `draw-line`) y `SHAPE_VD` de `build.py`. `vd-phone-mockup-*` se conserva porque lo usan las maquetas.
- Si aparece el original de la valla en alta, reemplazar `vd-billboard` con otro nombre: las cuatro esquinas del logo (`SIGN` en `vd.js`) están medidas sobre la foto de 1200 × 808.

Vende Digital, tres direcciones nuevas (25-dic, el dueño eligió la 2) en `proto-mockups/vd-options.html` (`vd_options.py`, `vd_compare.py`): 1 la vendedora sobre azul plano, 2 el celular en la mano, 3 del logo a la calle.

Descartada por el dueño el 25-dic ("not at all"), no volver a proponer el carrito: Vende Digital. Maqueta en `proto-mockups/vd.html` (`vd_build.py`, `vd.css`, `vd.js`, `vd-shapes.json`).

- La "d" del logo es un carrito y sus ruedas son los puntos de las dos íes de "Digital". Apertura (0,6 pantallas de scroll): la vendedora va en el carrito sobre la línea rosada de la campaña, con las piezas detrás; al bajar, el carrito sale rodando y las trae hasta llenar la pantalla.
- Orden: apertura → El cambio → Qué conservé, qué cambié → Campaña, redes y eventos (la valla, antes portada, abre la galería) → cierre → Reflexión. Cierre (0,6 pantallas): el carrito vuelve, se detiene y las letras caen a su alrededor hasta formar el logo, con los resultados al lado, sin el título "Results". Si el texto no cabe (celular muy pequeño o acostado), queda la versión quieta.
- Textos: los publicados, sin cambios. Vectores (logo, líneas topográficas) y la vendedora recortada salen de la animación propia de la tarjeta del inicio (Lottie `opJXddsePYvkvZBgp7zGeH5vII8`).
- Prueba de fluidez: con la batería por debajo del 20 %, Chrome limita todo a 30 cuadros por segundo; medir con el cargador o con `--disable-features=BatterySaverModeAvailable`.

## V18 · MirrorOS (10 de diciembre de 2026, por aprobar)

Caso nuevo en `mirror-os/` (EN y ES) y segunda tarjeta en "Product design" del inicio. Todos los textos están por aprobar (`MIR` en `redesign/tools/projects.py`). Hechos tomados de `Antigravity/fiture-mirror/story_archive/PORTFOLIO_STORY.md`.

- **Estructura:** portada · La idea (tres reglas) · seis capítulos numerados con barra fija (Entrar al espejo, Primeras versiones, Construir las funciones, Mejorar la interfaz, Probarlo en el espejo real, El espejo hoy) · Reflexión. Cada capítulo abre con una frase y sigue en "momentos": texto corto al lado de las imágenes que lo prueban, alternando lados.
- **Sin fechas ni días** en la página, por la regla de no publicar la velocidad personal. Las cifras técnicas sí van.
- **Por confirmar:** el rol ("Diseño de producto e interfaz, hardware y gráficos en tiempo real"), si se menciona el código con IA, la frase de "Product design" (habla de herramientas para diseñadores) y las capturas del control, que muestran una ciudad en el encabezado.
- **Imágenes:** `redesign/tools/mirror_images.py` (42 WebP + `mir-card`). En la foto de portada se desenfocó la IP local que el espejo mostraba. Se dejaron fuera las capturas de terminal (direcciones locales y de VPN).

### V18, puesta al día (14 de diciembre de 2026, por aprobar)

Cubre el espejo hasta el commit `4fec2fe` del 14-dic. Los textos pasaron por `VOZ.md` y la skill `humanizer`.

- **Capítulo nuevo, 04 "El clima y el cielo":** la ciudad de enfrente, Live solo muestra lo real, la luna de verdad (mapas de la NASA) y la lluvia con grabaciones reales. Los capítulos pasan de seis a siete.
- **Funciones:** Scatter en todos los cambios de estilo, Ring Light con Influence, y la voz como momento propio con los comandos nuevos.
- **Interfaz:** una sola entrada (código de seis dígitos) y las propuestas que se devolvieron.
- **Pruebas:** tres cifras nuevas en lugar de los 177 controles (que siguen en el capítulo de interfaz) y una más de visión: nueve en total.
- **Corrección:** se quitó "el espejo solo muestra el clima que está pasando". Ahora eso solo vale para Live; las demás escenas se pueden simular.
- **Imágenes:** portada, tarjeta del inicio (`mir-card-sky`) y galería final con las pantallas de hoy. Se borraron las que ya no se usan.
- **Por confirmar:** la frase principal de la Reflexión (dice qué te llevas) y que la luna a veces arranca a 45 cuadros por segundo y la causa sigue abierta.

Deck Text Randomizer, estructura propia (26-dic, pedido del dueño: "in the same style as the other projects"; aprobado y en vivo desde el 26-dic, `main` 32e420d): la pantalla de apertura es una diapositiva y la cámara retrocede mientras la app cambia todas las palabras tres veces (Lorem, Bacon, Pirate); los cuadros de texto no se mueven y las flechas del ícono giran un tercio en cada cambio. Cierre: desde dentro del ícono de la app la cámara retrocede, la letra pasa de A a B a C y vuelve a A, y queda "Shipping it" / "Lanzarlo" con el botón de Gumroad en el mismo cuadro. Los textos del caso no cambian; las palabras de la diapositiva salen de los bancos de la app (`DTR_TITLES`, `DTR_PREVIEW`). Los tres puntos de "Shipping it" van después del cierre. La portada anterior (fotograma) sale del caso y sigue en la tarjeta del inicio. `dtr_main()`, `assets/dtr.css`, `assets/dtr.js`; ícono en vectores en `tools/parts/dtr-icon.json` (flechas y A del original; B y C son de Georgia Bold). Los lectores de pantalla siempre leen el texto real.

Deck Text Randomizer, ícono construido (26-dic, pedido del dueño: "the circle is wobbly"; en vivo desde el 27-dic): en el original cada flecha tenía su propio centro y su radio (306, 234 y 234, con centros separados hasta unos 100 px de 1024). Ahora las tres van sobre un solo círculo de radio 300, con el centro de la ficha, a 120° exactos y con el mismo largo (98°); la que marca el cambio sigue siendo más gruesa. La letra queda centrada y sube 14 px por compensación óptica. `tools/dtr_icon.py` lo construye y escribe `parts/dtr-icon.json`. Cambia en la diapositiva y en el cierre; la fila "The icon" sigue mostrando el ícono de la app tal como se publicó.

### Colombia Tech Week y AI Summit (27-dic, aprobado y publicado)
- Caso nuevo en `colombia-tech-week/` (EN y ES), a partir de las diapositivas 35 a 42 del deck de Figma. `ctw_main()` en `build.py`, textos en `CTW` (`projects.py`), `assets/ctw.css` y `assets/ctw.js`, imágenes con `tools/ctw_images.py`.
- **Apertura (elegida por el dueño, «2C. Piezas levantadas»):** las piezas de los dos eventos sobre una superficie inclinada, algunas levantadas con sombra; con el scroll se endereza y bajan. La sombra es una capa aparte que se encoge y se desvanece con la pieza antes de tocar (antes desaparecía de golpe). Fondo negro de principio a fin, con letra blanca (decisión del dueño; vio también el fondo claro y el que pasaba de claro a negro). Descartadas antes: la camiseta, los 263 cuadros de colores y el patrón gigante (no comunicaba).
- **La figura es la de la marca, cuadro por cuadro** (`CTW_BAND` en `build.py`): rombo con cruz, dos chevrones con borde ajedrezado y una X; se repite cada 24 cuadros. Coincide con el archivo de patrones de la marca y con la publicación de la vacante. No inventar otras.
- **Una sección por evento.** Colombia Tech Week: one-pager, vacante, Wrapped 2025 y merch. AI Summit, sobre su gris claro: plantilla de presentación, dos correos, cuatro carruseles (26 láminas) y one-pager.
- **Cierre:** la misma tela se convierte en «20.604», la primera cifra del Wrapped. Solo verde neón y negro (pedido del dueño).
- **Información sensible fuera de la página y del repositorio:** las segundas páginas de los one-pagers (precios de patrocinio y un contacto), las firmas de correo, la presentación en inglés y los nombres reales de las camisetas. En el mockup de la espalda se cambió el nombre por uno inventado (Photoshop, archivo editable en `proto-mockups/ctw-shirt/`, fuera del repositorio).
- **Textos V19:** salen del deck, con la gramática corregida. Nuevo: la descripción, el crédito al estudio LaValentina (autor de las dos identidades) y el párrafo del cierre.
- **Cierre, texto nuevo:** cuenta los resultados del evento de 2025 (Forbes Colombia) y qué hizo el Wrapped con ellos. El anterior hablaba de 2026 y le informaba al dueño, no a un cliente. También salió «2026» de «Mi enfoque».
- **Año:** 2025 (decisión del dueño). Los archivos van del 24-nov-2025 al 13-ene-2026; las piezas anuncian las ediciones de 2026.
- **Inicio:** siete proyectos en tres filas: 7+5, 5+7 y tres tercios (Infinited, Colombia 4.0 y Pro Surge JA). La tarjeta de Colombia Tech Week ocupa media fila junto a Vende Digital (decisión del dueño; vio también la de ancho completo). Portada: las piezas levantadas de la apertura (`proto-mockups/ctw-card.html`). También sale en «Otros proyectos» y en el sitemap.
