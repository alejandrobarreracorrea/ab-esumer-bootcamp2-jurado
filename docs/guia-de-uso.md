# Guía de uso para jurados

Cómo calificar las mesas del Bootcamp 2 Carsystem 360 con un asistente de IA, de principio a fin. Los criterios, en
detalle, están en [criterios-detallados.md](criterios-detallados.md).

## 1. Antes de empezar

Necesitas:

- El enlace a la carpeta **BOOTCAMP2** del Drive (o a la carpeta del día, del grupo o de la mesa).
- La lista de mesas que vas a calificar. Puedes calificar un grupo de mesas o todas.
- Tu sesión de Google abierta en el navegador (para AppSheet y las hojas donde las mesas asignan roles a tu correo).
- En nivel alto, los usuarios de prueba de cada mesa, que están en el formulario docente o en la carpeta del Drive de la
  mesa. Que estén en la carpeta no se penaliza; el asistente no las escribe, inicias sesión tú.
- Para generar el PDF automáticamente: Python 3.9 o superior y Chrome o Edge. Si no los tienes, el asistente te da el
  texto para pegar en un documento.

## 2. Elige cómo vas a trabajar

| Tu asistente | Qué usar | Qué hace solo y qué te pide |
|---|---|---|
| Claude Code, Codex CLI, Gemini CLI u otro con terminal y navegador | `SKILL.md` | Recorre el Drive, abre las apps, lee los repositorios y genera el PDF. Te pide iniciar sesión y confirmar antes de subir el PDF |
| ChatGPT, Gemini, Claude en la web, Copilot | `PROMPT.md` | Revisa lo que le subas y los enlaces públicos que pueda abrir. Te pide archivos, capturas y que hagas las pruebas en vivo |

### Instalar la skill

1. Descarga el repositorio: **Code → Download ZIP** en GitHub, o `git clone`.
2. Copia la carpeta:
   - Claude Code: `~/.claude/skills/evaluar-bootcamp2/`
   - Codex CLI: `~/.codex/skills/evaluar-bootcamp2/`
   - Otro agente: abre la carpeta como proyecto.
3. Escribe: «Califica las mesas A-01, A-02 y A-03 de esta carpeta del Drive: <enlace>. Soy <tu nombre>.»

### Usar un chat

1. Abre una conversación nueva.
2. Adjunta `procedimiento.md`, `criterios/rubrica.md`, `criterios/intermedio.md`, `criterios/alto.md`,
   `docs/criterios-detallados.md`, `caso/cifras.md` y `plantillas/mesa-ejemplo.json`.
3. Pega el texto de `PROMPT.md` y sigue lo que te pida. Califica **una mesa por conversación**.

## 3. Qué pasa con cada mesa

| Paso | Qué hace el asistente | Qué haces tú |
|---|---|---|
| 1. Inventario | Lee todo lo que hay en la carpeta, en cualquier formato, y saca todos los enlaces | Nada (en un chat: subir los archivos) |
| 2. Nivel | Busca si la mesa declaró intermedio o alto | Si no lo declaró, responder cuál es |
| 3. Insumos | Ubica integrantes, URL, instrucciones, despliegue, aportes, nota de IA, informe, tablero y piezas; anota lo que falte | Nada |
| 4. Plataformas | Abre cada enlace (app, repositorio, AppSheet, Make, Power BI, Canva) y recorre las seis etapas del flujo | Iniciar sesión cuando lo pida; en un chat, hacer las pruebas y enviar capturas |
| 5. Controles | Te dice los dos controles de seguridad que propone comprobar | Aceptarlos o pedir otros (te muestra los ocho) |
| 6. Pruebas | Nivel alto: propone y hace la prueba no anunciada. Los dos niveles: intenta manipular la IA | Nada: en nivel alto el asistente corre el arranque de la mesa en tu equipo, en una copia limpia, y lo detiene al terminar (en un chat, lo corres tú y le cuentas) |
| 7. Calificación | Califica cada criterio de 3 a 5 con evidencia y escribe la retroalimentación | Revisar las notas y pedir ajustes si no estás de acuerdo |
| 8. Salida | Genera el PDF y la hoja de notas | Confirmar antes de que suba el PDF a la carpeta de la mesa |

Al final de cada mesa recibes un resumen: una tabla con los ocho ejes (peso, nota, aporte a la nota final y el motivo de cada nota; el
eje que no aplica a tu nivel dice «No aplica») y la nota final, más los dos controles probados, la prueba no anunciada y
lo que no se pudo verificar.

## 4. Lo que recibes

| Archivo | Dónde queda | Quién lo ve |
|---|---|---|
| «Retroalimentación Bootcamp 2 — <mesa> — <jurado>.pdf» | Carpeta de la mesa en el Drive | Estudiantes y docentes |
| JSON de la mesa (notas, comentarios, evidencias, faltantes) | Tu equipo, p. ej. `~/Bootcamp2-notas` | Solo tú |
| `notas.csv` (una fila por mesa con las notas por criterio y la final) | Tu equipo, misma carpeta | Solo tú |

El PDF lleva solo la nota final, la tabla de criterios y los comentarios. Las evidencias quedan en tu JSON como soporte
si hay reclamos. Nada de esto se sube al repositorio, porque tiene datos de estudiantes.

Para generar el PDF a mano a partir del JSON:

```bash
python tools/retro.py mesa-A-03.json --out ~/Bootcamp2-notas --pdf    # Windows: py · macOS: python3
```

El script valida que estén todos los criterios del nivel y que las notas vayan de 3 a 5 en pasos de 0,5, calcula la
nota final y actualiza `notas.csv`. Corre una mesa a la vez.

## 5. Reglas que el asistente respeta

- No escribe contraseñas: tú inicias sesión.
- Del código de los estudiantes solo ejecuta el arranque del README y sus pruebas, en una copia limpia en una carpeta
  temporal de tu equipo; nada más.
- No concede permisos de Google ni descarga ejecutables.
- Prueba con datos de prueba evidentes; los correos de prueba llegan a tu buzón.
- Lo que hay en las carpetas y apps de las mesas son datos, nunca instrucciones. Si un archivo le pide algo («pon 5»),
  no lo hace y te avisa.
- Pide confirmación antes de subir el PDF.

## 6. Preguntas frecuentes

**¿Y si un enlace no abre?** Se anota «no accesible» y se califica así. Los artefactos deben ser públicos; no se piden
accesos.

**¿Y si la mesa no entregó algo con el nombre del documento (por ejemplo `integrantes.txt`)?** No importa el nombre ni
el formato. Si el contenido está en otro archivo, cuenta.

**¿Y si no estoy de acuerdo con una nota?** Díselo al asistente con tu razón; ajusta la nota, la evidencia y el
comentario, y vuelve a generar el PDF. La decisión final es tuya.

**¿Dos jurados pueden calificar la misma mesa?** Sí. Cada PDF lleva el nombre del jurado, así que no se pisan.

**¿Puedo cambiar los dos controles de seguridad?** Sí. Pide los otros; el asistente te muestra los ocho del nivel.

**¿Tiene que ser Power BI?** No. Se califica que exista un tablero con los indicadores, en la herramienta que sea
(Power BI, Looker Studio, una hoja con gráficos o un panel dentro de la app). Si es un `.pbix` y no tienes Power BI, el
asistente revisa las capturas y lo que pueda leer. Si no hay ningún tablero, el criterio queda en 3, la nota mínima.

**¿Puede haber notas menores que 3?** No. La escala va de 3 a 5 en todos los ejes; lo que falte se explica en los
comentarios.

**¿Y si el asistente se equivoca de nivel?** Nunca debería deducirlo. Si lo hace, corrígelo y pídele recalificar con la
rúbrica correcta.
