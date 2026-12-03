# Bootcamp 2 Carsystem 360 — Nivel intermedio: prototipo funcional

> Fuente: «Bootcamp2_Carsystem360_Nivel_Intermedio.docx» (Drive `1q5UDiaxF7jei2CA_uaqm_64By04rpaFF`), 19 de noviembre de 2026, Walter Alzate. Copia del texto para que el evaluador lo tenga siempre a mano; si hay diferencia, manda el documento del Drive.

## 1. El reto

En el primer bootcamp, casi todas las mesas llegaron al mismo problema: Carsystem tarda una mediana de cuatro horas en dar el precio y pierde 52 de 96 cotizaciones (cierre de 45,8 %, COT-01); además, el inventario registrado no coincide con el físico (284 frente a 127 unidades, INV-01) y muchas ventas no tienen canal. La jornada tiene una sola vertical: reducir el tiempo de respuesta en la venta. En este nivel intermedio cada mesa construye, en seis horas y con la herramienta que prefiera (AppSheet, HTML, Java u otra), un prototipo funcional al 100 % con datos, automatización con IA, analítica, seguridad y relacionamiento con el cliente. Es un prototipo, no un producto en producción: las mesas que quieran un MVP con API y base de datos propias van al nivel alto.

Cómo se trabaja. Aprendizaje basado en retos. Los docentes no entregan plantillas ni cuentas: muestran una demo de referencia de cinco minutos y acompañan. La IA se permite si se declara y se documenta. Cada equipo organiza las seis horas como considere. No hay sustentación: el jurado califica lo entregado hasta el 12 de diciembre de 2026.

## 2. Qué se construye

Funcional al 100 % significa que cada botón ejecuta una acción real, los datos vienen de la hoja o base del prototipo, las reglas se aplican solas y el recorrido funciona cuando el jurado lo prueba, sin tocar los datos por detrás.

Ocho componentes obligatorios, cada uno ligado a un problema del caso: (1) catálogo por marca, línea y año con las 12 referencias, precio y existencias (INV-01); (2) solicitud que exige tipo de cliente, canal y Ley 1581 (ventas sin canal); (3) respuesta automática con precio y vigencia en segundos si hay existencias (cuatro horas); (4) asesor con IA: sin existencias, la IA clasifica y redacta y el asesor confirma; (5) cierre como ganada o perdida con motivo, que descuenta existencias (52 de 96 sin motivo); (6) tablero con línea base y metas; (7) seguridad y nube: ocho controles y decisiones de nube; (8) relacionamiento: seguimiento, campañas, base de conocimiento y cartera (sección 5).

Herramientas de referencia: Google Sheets, AppSheet con inicio de sesión de Google, Make con Gemini (correos por webhook), Power BI Desktop (tablero de dos páginas) y Canva para piezas, diagramas y plantillas, sin tarjeta. Fuera de alcance: servidor o despliegue de producción, dominio propio, reserva de inventario, chatbots, comercio electrónico en plataformas y video.

Con qué y dónde se construye: decisión del equipo. El diagrama muestra la ruta de referencia con AppSheet, pero cada mesa puede hacer su prototipo en AppSheet, HTML, Java, Lovable u otra herramienta, y montarlo donde quiera. Como es un prototipo, no necesita servidor propio ni despliegue de producción: debe cumplir los ocho componentes con datos del caso y los controles. Reglas: (1) la carpeta completa del prototipo se sube al Drive asignado, con los archivos o el código, las instrucciones paso a paso y el enlace si quedó publicado; (2) el jurado debe poder usarlo hasta el 12 de diciembre; (3) ningún pago es obligatorio; (4) claves fuera de la interfaz y usuarios de prueba por rol; (5) despliegue.txt explica con qué se hizo, dónde quedó y cómo se entra.

## 3. Indicadores

Ocho indicadores, cada uno frente a su línea base y su meta: tiempo de respuesta (mediana con MEDIAN; 4 h → menor), respuestas automáticas (0 % → la mesa), tasa de cierre (45,8 % → igual o mayor), cotizaciones con canal (histórico → 100 %), recuperadas tras recordatorio y venta cruzada (sin registro → E-Commerce), conversión por segmento (histórico → la mesa) y ROAS por campaña (expediente → Marketing).

## 4. Seguridad y gobierno de datos

Ocho controles con evidencia; al calificar, el jurado verifica dos: (1) acceso solo para usuarios invitados o de prueba; (2) solo gerencia cambia precios y el cliente no ve el costo; (3) campos y Ley 1581 obligatorios; (4) la clave de Gemini nunca va en la interfaz (vive en Make o en un servidor); (5) solo datos del caso, con correos del equipo; (6) usuario y hora de cada cambio; (7) historial de versiones para restaurar; (8) la IA clasifica y redacta, el asesor confirma precio y cierre. Además, el seguimiento pide autorización separada sin marcar, baja y máximo dos mensajes; a Gemini solo van datos del expediente y responde desde la base de conocimiento; la cartera solo la ve gerencia; una página documenta las decisiones de nube.

## 5. Frente de negocio

Marketing, Contenidos y E-Commerce construyen el componente 8, sin código, desde el recorrido por segmento (taller recurrente y a crédito; particular de una compra).

Marketing digital: panel de campañas con ROAS; formulario, enlace y QR por campaña; seguimiento en Make; código propio para medir la campaña de lanzamiento. Reto: costo máximo por venta con el margen de las referencias y qué campañas pausar. Mínimo: tres campañas con ROAS y la decisión de pausa.

Contenidos digitales: base de preguntas que usa Gemini, mensajes, fichas e instrucciones de prueba. Lanzamiento de la nueva imagen: concepto, mensaje y tres piezas (publicación, historia y correo o WhatsApp). Plantillas del front: guía de estilo (colores, tipografía, logo) y bocetos de búsqueda, solicitud y bandeja que el equipo técnico aplica en la app. Reto: tres intentos de manipular la IA, resistidos. Mínimo: diez preguntas, tres piezas, tres pantallas y tres ataques.

E-Commerce: reglas de venta; cartera en tres segmentos con próxima recompra; embudo. Oferta de inauguración con vigencia, aplicada en la app; diagramas del recorrido del cliente y del embudo; plantilla de la tarjeta de producto. Reto: ninguna regla ni oferta vende por debajo del costo más el margen mínimo. Mínimo: tres segmentos, oferta, dos diagramas y margen verificado.

Hecho por el equipo: piezas, diagramas y plantillas se diseñan a mano en Canva (o Figma), con fotos propias o de bancos con licencia libre y sin imágenes generadas por IA; la IA solo apoya ideas o textos y se declara. Se entrega el enlace de visualización de cada archivo.

Participan las seis horas, a su ritmo: entregan pronto al equipo técnico el recorrido, los mensajes, las reglas y cinco criterios de aceptación; luego construyen, miden y prueban. Informe de negocio (dos páginas, en la carpeta): resultado de los criterios de aceptación, lectura del tablero, casos y ataques probados a la IA, y una recomendación firmada por cada disciplina sobre presupuesto, mensaje y segmento. Seguimiento: Make revisa la hoja cada 15 minutos (recordatorio a las 24 horas, oferta si se perdió por precio, encuesta si se ganó); para la prueba del jurado el plazo baja a 2 minutos.

## 6. Entrega y evaluación

No hay sustentación. El jurado califica lo entregado, sin el equipo presente, hasta el 12 de diciembre de 2026: recorre el flujo con las instrucciones desde la carpeta del Drive, verifica dos controles y contrasta la tabla de aportes con lo entregado. Entrega: dentro de las seis horas, una carpeta completa en el Drive que asigne el equipo docente, con el prototipo funcional y todos sus requisitos (el prototipo en archivos o código, con su enlace si está publicado, copia de la hoja, .pbix, evidencias, página de nube, tabla de aportes, nota de IA con tres ejemplos, despliegue.txt, enlaces de Canva, informe de negocio e instrucciones paso a paso) y un archivo integrantes.txt con los integrantes, las URL y el rol asignado a cada correo del jurado. Todo sigue accesible hasta el 12 de diciembre; lo que no funcione se califica tal como está.

| Criterio | Peso | Descriptor de logro |
|---|---|---|
| El flujo funciona | 25 % | Las seis etapas funcionan cuando el jurado prueba el prototipo con las instrucciones desde la carpeta del Drive |
| Tablero e indicadores | 15 % | Línea base e indicadores con meta; el tiempo de respuesta cambia al actualizar |
| Seguridad y nube | 15 % | Ocho controles con evidencia, los dos seleccionados verificados por el jurado y despliegue documentado y accesible |
| Frente de negocio | 15 % | Piezas funcionando; retos resueltos; lanzamiento, plantillas y diagramas hechos por el equipo; informe con recomendación firmada |
| Aportes y trabajo en equipo | 15 % | La tabla de aportes muestra quién hizo qué y cada aporte se ve en lo entregado |
| Uso responsable de la IA | 10 % | Tres ejemplos declarados y corregidos; la IA no fija precios y resiste la manipulación |
| Arquitectura sencilla | 5 % | Cada componente tiene una herramienta clara y no sobra nada |
