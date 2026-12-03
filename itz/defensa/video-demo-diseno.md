# Video de la demo de Loom: diseño y guion (borrador)

## Para qué es

En la defensa (11 de diciembre de 2026, unos 45 minutos) el video sustituye a la demo en vivo: muestra el ciclo
completo de Loom sobre la corrida E1c (inventarios) sin depender de la nube, que está apagada. La demo en vivo queda
como opcional, al final, si sobra tiempo.

- **Duración objetivo:** unos 4 minutos (máximo 4:30).
- **Voz:** `es-MX-DaliaNeural` de Microsoft (edge-tts, velocidad −5 %), un audio por escena en `narracion/`
  (`guion.json` es la fuente; los `.mp3` no van a git). Las muestras de Qwen3-TTS sonaban robotizadas (2026-12-02).
  La narración completa dura 2:26 con un segundo entre escenas.
- **Material visual:** las capturas de la corrida E1c (`itz/tesis/evidencia/corrida-E1c-2026-09-21/capturas/`),
  con acercamientos y recorridos de cámara. No se graba nada nuevo.
- **Formato:** HyperFrames, 1920×1080, mismo estilo que el deck (tinta #14171f, papel #f4f0e8, naranja para el contexto
  de la HU, azul para las comprobaciones que no dependen del modelo).

## Qué no debe pasar

- Mostrar datos que no son públicos: el usuario de GitHub de la cuenta de desarrollo (capturas 27c y 34 a 35c), el
  correo y el hash de la contraseña del administrador (39c, que no se usa), la URL del repositorio (10) y la URL del
  ambiente con el número de proyecto de Google Cloud (capturas 40–44). Se recortan o se tapan.
- Inventar cifras: todo número dicho o mostrado sale de la tesis v05 o de las capturas.
- Narrar lo mismo que la diapositiva siguiente; el video enseña cómo se ve, las diapositivas de resultados dan las cifras.

## Enfoques considerados

1. **Capturas de E1c con movimiento de cámara + voz por línea (elegido).** La evidencia ya existe y es la misma que
   reporta la tesis; el audio de cada línea fija la duración de su escena.
2. Grabar una corrida nueva en local. Da movimiento real, pero exige levantar la plataforma, gastar llamadas al modelo
   y producir datos que no están en la tesis.
3. Video sin voz con subtítulos. Más rápido de producir, pero el autor tendría que narrar encima y pidió voz de IA.

## Guion (349 palabras; 2:26 de voz, ≈3 min de video con los cortes)

| # | Escena | Capturas | Narración |
|---|---|---|---|
| 1 | Punto de partida | 01, 02 | Este es Loom con un proyecto vacío: un sistema de inventarios del que solo tenemos tres historias de usuario en Jira. Iniciar sesión, recuperar la contraseña y cerrar la sesión. Seleccionamos las tres y arrancamos. |
| 2 | Especificación y casos de prueba | 03, 06b, 07b | Lo primero que hace Loom es leer cada historia y escribir su especificación. Separa los criterios de aceptación que vienen de la historia de los que infiere, y cuando algo no está claro, no lo decide solo: lo deja como supuesto para que una persona lo confirme. Con la especificación lista, genera los casos de prueba. En las tres historias salieron cuarenta y cuatro. |
| 3 | Arquitectura y paquetes | 10, 11, 14b | Después propone la arquitectura: el stack, las entidades y cómo se reparten el backend y el frontend. Una persona la revisa y la aprueba. Con eso, cada historia se divide en paquetes de trabajo pequeños, cada uno con sus dependencias y con los casos de prueba que debe cumplir. Fueron doce paquetes. |
| 4 | Generar y revisar | 27a, 27c, 27d | Ahora viene el código. Para cada paquete, Loom genera la implementación, compila y corre las pruebas en local antes de abrir el Pull Request. Luego la revisión: no mira solo el diff, lo compara contra la historia, sus criterios y sus casos de prueba. Así encuentra lo que falta, no solo lo que está mal escrito. |
| 5 | Cuando algo falla | 34, 34b, 34e, 35c | Aquí hay un ejemplo real. En el último paquete del frontend, la compilación local falló, la revisión dejó dos observaciones bloqueantes y la integración continua quedó en rojo. Loom no dejó fusionarlo. Una ronda de corrección atendió todo eso, las compuertas pasaron a verde y entonces sí se fusionó. |
| 6 | Desplegar y probar | 41, 42b, 42f (recortada) | Con los doce paquetes fusionados, Loom genera el release y despliega la aplicación en Google Cloud. Al final prueba la aplicación desplegada: escribe un guion de navegador para cada caso de prueba y lo ejecuta. Treinta y seis de cuarenta y cuatro pasaron. Casi todos los bloqueados pedían algo que el ambiente no tenía, como una cuenta de prueba o un buzón de correo, y Loom explica cada uno. |
| 7 | Cierre | 41 | De tres historias de usuario a una aplicación desplegada y probada, con una persona que decide en los puntos que importan. Eso es Loom. |

Notas del guion:

- La escena 5 usa HU-003 PT-02 (captura 34: «Con observaciones»; 34b–34e: corrección; 35c: fusionado). Fuente:
  anexo C de la v05 (compuerta de Docker fallida en 3 intentos, 2 observaciones bloqueantes, CI en rojo por una regla
  de lint del frontend, una ronda de corrección de 6 min 13 s).
- Fuente de la escena 6: anexo C (36 aprobados, 2 fallidos, 6 bloqueados; los bloqueos por cuenta, buzón o fallo
  forzado del correo, y uno por un guion inválido).
- La escena 6 usa la corrida de HU-001 (11 pasan, 0 fallan, 3 bloqueadas) como ejemplo visual; la cifra dicha es la
  total de E1c (36/44, con 2 fallas y 6 bloqueadas).
- Si el audio total pasa de 4:30, se recorta primero la escena 3.

## Lo que queda a quien lo construya

- Ritmo de cada escena según la duración de su audio; transiciones cortas (≤0.4 s) entre escenas.
- Qué zona de cada captura se acerca, y los rótulos breves en pantalla (p. ej. «44 casos de prueba», «CI en rojo →
  corrección → fusionado»).
- Render a MP4 y su inserción en la diapositiva `demo-video` del deck.

## Construcción (2026-12-02)

- Proyecto HyperFrames en [video/](video/). `herramientas/recortar.sh` recorta las capturas y tapa lo privado;
  `herramientas/generar.py` escribe `index.html` y `compositions/escena-N.html` a partir de los tiempos de la narración
  (`narracion/escena-N.srt`). Para cambiar un rótulo, un recuadro o un acercamiento, se edita `generar.py` y se vuelve a
  correr; las escenas no se editan a mano.
- Cada toma entra cuando la voz la nombra; un recuadro naranja y un acercamiento señalan la zona que se explica, y un
  rótulo breve la resume. Sin música: es una demo para un jurado y la voz basta.
- Duración: 2:31 (150.6 s). Render: `video/demo-loom-e1c.mp4` (no va a git).
