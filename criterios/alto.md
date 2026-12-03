# Bootcamp 2 Carsystem 360 — Nivel alto: producto mínimo viable (MVP)

> Fuente: «Bootcamp2_Carsystem360_Nivel_Alto.docx» (Drive `1ekroe6B1tDCP3B9f70ybkF0nyyN5jwN3`). Copia del texto para que el evaluador lo tenga siempre a mano; si hay diferencia, manda el documento del Drive.
>
> **Aclaración del equipo docente (2026-12-02):** la sección 1 dice «no hay sustentación» y la sección 6 dice «sí hay sustentación». La sustentación **es esta misma evaluación**: el jurado califica lo entregado y, al usar el MVP, hace la prueba no anunciada.

## 1. El reto

En el primer bootcamp, casi todas las mesas llegaron al mismo problema: Carsystem tarda una mediana de cuatro horas en dar el precio y pierde 52 de 96 cotizaciones (cierre de 45,8 %, COT-01); además, el inventario registrado no coincide con el físico (284 frente a 127 unidades, INV-01) y muchas ventas no tienen canal. La jornada tiene una sola vertical: reducir el tiempo de respuesta en la venta. En este nivel alto, cada mesa con al menos dos integrantes que programan construye en seis horas un producto mínimo viable (MVP) con base de datos relacional, API propia, automatización con IA, analítica, seguridad y relacionamiento con el cliente. Las demás mesas trabajan en el nivel intermedio.

Cómo se trabaja. Aprendizaje basado en retos, por frentes (API, interfaz, datos y analítica, seguridad y nube, negocio). Como en un primer sprint, los docentes no entregan plantillas, código ni entornos: muestran una demo de referencia de cinco minutos y acompañan. La IA, incluido el código, se permite si se declara y se documenta. Cada equipo organiza las seis horas como considere. No hay sustentación: el jurado califica lo entregado hasta el 12 de diciembre de 2026.

## 2. Qué se construye

Un MVP es la versión más pequeña que podría usarse con clientes reales: base relacional propia, una API que concentra reglas y seguridad (ninguna pantalla toca la base) y arranque con un solo comando siguiendo el README. Ocho componentes obligatorios: (1) catálogo por marca, línea y año con las 12 referencias, precio y existencias (INV-01); (2) solicitud con nombre, tipo de cliente, canal y Ley 1581; (3) respuesta automática: con existencias, la API calcula precio y vigencia, registra la hora y envía el correo en segundos; (4) bandeja del asesor: sin existencias, Gemini da urgencia y borrador y el asesor confirma; (5) cierre con motivo, que descuenta existencias (52 de 96 sin motivo); (6) tablero con línea base y metas; (7) seguridad y ejecución: ocho controles, un solo comando y despliegue documentado; (8) relacionamiento (sección 5).

Ejecución. FastAPI (o Express), SQLite, interfaz servida por la API, Gemini y Make llamados desde la API y Power BI con el conector Web sobre un endpoint de solo lectura; iniciar.bat o iniciar.sh instala, crea la base, carga los CSV y levanta la API. Fuera de alcance: escribir contenedores, integración continua, balanceadores, dominio propio, microservicios, reserva de inventario, chatbots, comercio electrónico en plataformas y video.

Dónde se publica: decisión del equipo. Cada mesa monta el MVP donde le resulte más factible: en local, Lovable, Vercel, Netlify, Render, Railway, AWS, Oracle u otra plataforma. Reglas: (1) el jurado debe poder usarlo hasta el 12 de diciembre, con una URL pública con HTTPS o, si queda en local, levantándolo con un solo comando siguiendo el README; (2) ningún pago es obligatorio, y si una plataforma pide tarjeta la decisión es del equipo; (3) la API, las claves y la base nunca van en el navegador ni en un sitio estático; (4) docs/despliegue.md explica dónde quedó, por qué se eligió, cómo se entra y qué controles se activaron.

## 3. Indicadores

Nueve indicadores, cada uno frente a su línea base y su meta: tiempo de respuesta (mediana con MEDIAN; 4 h → menor), respuestas automáticas (0 % → la mesa), tasa de cierre (45,8 % → igual o mayor), cotizaciones con canal (histórico → 100 %), recuperadas tras recordatorio y venta cruzada (sin registro → E-Commerce), conversión por segmento (histórico → la mesa), ROAS por campaña (expediente → Marketing) y conversión por versión A/B del recordatorio (gana la que convierte mejor).

## 4. Seguridad y gobierno de datos

Ocho controles con evidencia; el jurado verifica dos: (1) autenticación con hash; (2) rol verificado en la API y solo gerencia cambia precios; (3) validación y consultas parametrizadas; (4) claves en variables de entorno; (5) solo datos del caso; (6) usuario y hora de cada cambio; (7) respaldo y restauración de SQLite; (8) clave de Gemini solo en la API y el asesor confirma. Al publicar: solo HTTPS, base sin exponer, claves nunca en el bucket ni en el navegador, usuarios de prueba sin contraseñas por defecto, dos pasos y alerta de presupuesto. El seguimiento pide autorización separada, baja y máximo dos mensajes; a Gemini solo van datos del expediente; la cartera RFM solo la ve gerencia; tras la calificación se retira la publicación y se revocan las claves.

## 5. Frente de negocio

Marketing, Contenidos y E-Commerce construyen el componente 8 desde el recorrido por segmento (taller recurrente y a crédito; particular de una compra), con piezas que el MVP usa en funcionamiento.

Marketing digital: atribución con enlace y código de campaña (?c=WA-CMP01, y uno propio para el lanzamiento), panel con costo por venta, ROAS y embudo, y escenario de Make. Reto: costo máximo por venta, escenario con 20 % menos de inversión y alerta en Make cuando el ROAS cae bajo el umbral. Mínimo: tres campañas con ROAS y el escenario.

Contenidos digitales: base de conocimiento en la base de datos, instrucciones de Gemini versionadas con ocho casos y A/B del recordatorio. Lanzamiento de la nueva imagen: concepto, mensaje y tres piezas (publicación, historia y correo). Plantillas del front: guía de estilo y diseño de las pantallas que el frente de interfaz implementa. Reto: precisión de la IA sobre 10 PQR y tres ataques resistidos. Mínimo: doce preguntas, tres piezas, tres pantallas, A/B y precisión medidas.

E-Commerce: cartera RFM, regla por segmento que aplica la API y valor por segmento. Oferta de inauguración con vigencia como regla de la API; diagramas del recorrido del cliente y del embudo; plantilla de la tarjeta de producto. Reto: margen mínimo en toda regla y oferta, cinco pruebas de precio que la API pasa y punto de reorden (INV-01). Mínimo: tres segmentos, oferta, dos diagramas y las pruebas en verde.

Hecho por el equipo: piezas, diagramas y plantillas se diseñan a mano en Canva (o Figma), con fotos propias o de bancos con licencia libre y sin imágenes generadas por IA; la IA solo apoya ideas o textos y se declara. Los enlaces de visualización van en docs/negocio.md.

Participan las seis horas, a su ritmo, y lo técnico suma cuatro integraciones: cargar sus CSV, guardar el código de campaña, pasar pregunta y regla, y convertir los casos de precio en pruebas. Informe de negocio (docs/negocio.md, dos páginas): resultado de los cinco criterios de aceptación, lectura del tablero, precisión y ataques de la IA, y una recomendación firmada por cada disciplina. Seguimiento: la API avisa al webhook de Make; para la prueba del jurado el plazo baja a 2 minutos.

## 6. Entrega y evaluación

SI hay sustentación. El jurado califica lo entregado hasta la hora 5 del Bootcamp: usa el MVP con los usuarios de prueba (incluida una prueba no anunciada), verifica dos controles y contrasta la tabla de aportes con los commits. Entrega, dentro de las seis horas: el MVP funcionando en el lugar que eligió el equipo (URL pública o arranque local con un comando) hasta el 12 de diciembre; un repositorio de GitHub con el nombre de la mesa (carsystem-mesa-a03), README con instrucciones de prueba, scripts y carpeta docs (.pbix, evidencias, aportes, nota de IA, despliegue.md y negocio.md), con integrantes.txt en la raíz (integrantes y URL del MVP, la API y el repositorio); y un usuario de prueba por rol en el formulario docente, nunca en el repositorio. Si el MVP no es viable, el equipo puede pasar al intermedio. Lo que no funcione se califica tal como está.

| Criterio | Peso | Descriptor de logro |
|---|---|---|
| El flujo funciona | 25 % | Las seis etapas funcionan donde el equipo lo publicó sobre la API y la base, y la prueba no anunciada se supera |
| Tablero e indicadores | 15 % | Línea base e indicadores con meta; el tiempo cambia al actualizar |
| Seguridad y nube | 15 % | Ocho controles con evidencia, dos verificados por el jurado y despliegue documentado y accesible y claves fuera del código |
| Frente de negocio | 15 % | Piezas funcionando; retos resueltos (escenario de inversión, precisión y ataques a la IA, pruebas de precio con margen; lanzamiento, plantillas y diagramas hechos por el equipo); informe con recomendación firmada |
| Aportes y trabajo en equipo | 15 % | La tabla de aportes muestra quién hizo qué y cada aporte se ve en los commits o en el MVP |
| Uso responsable de la IA | 10 % | Tres ejemplos declarados y corregidos; la IA no fija precios y resiste la manipulación |
| Ejecución reproducible | 5 % | Un solo comando con el README, desde una copia limpia |
