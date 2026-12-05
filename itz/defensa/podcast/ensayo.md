# Ensayo por diapositiva

Guion del entrenador: una entrada por diapositiva del deck de la defensa, en el orden de `deck/project/deck.json`.
Cada entrada lleva el mensaje, lo que hay que resaltar, lo que hay que cuidar, la frase para pasar a la siguiente
y lo que dice la voz (VOZ). Las cifras salen de las diapositivas, sus notas y la guía de estudio; no se agrega nada
que no esté en la tesis. `generar_ensayo.py` convierte este archivo en audio, en `audio/ensayo.json` y en un MP4.

## 1 · portada · Portada · 0:45
MENSAJE: «Voy a presentar Loom, una plataforma que toma una historia de usuario de un backlog y la lleva, con inteligencia artificial, hasta código revisado, desplegado y probado.»
RESALTA: Saluda al jurado por nombre: M.S.C. Mariana Ortiz (directora), Dr. Iván Veyna (codirector) y M.S.C. Andrés Salas (revisor).
RESALTA: Anuncia la duración: unos 40 minutos, con un video de demostración.
OJO: El título grande no es el registrado; el registrado es el subtítulo. Si lo preguntan, lee el subtítulo.
PASA: «Empiezo por el problema que motivó el trabajo.»
VOZ: Diapositiva uno, la portada. Tienes unos cuarenta y cinco segundos. Saluda al jurado por su nombre: la maestra Mariana Ortiz, tu directora; el doctor Iván Veyna, codirector; y el maestro Andrés Salas, revisor. Luego di la frase que abre todo: voy a presentar Loom, una plataforma que toma una historia de usuario de un backlog y la lleva, con inteligencia artificial, hasta código revisado, desplegado y probado. Anuncia que son unos cuarenta minutos e incluyen un video. Un detalle: el título grande no es el registrado; el registrado es el subtítulo. Si te lo preguntan, lee el subtítulo. Para pasar: empiezo por el problema que motivó el trabajo.

## 2 · problema · El problema · 1:30
MENSAJE: «Las herramientas de IA cubren tramos sueltos del ciclo, y la persona las encadena a mano.»
RESALTA: Las tres tarjetas: continuidad (cada etapa parte de cero), proyecto nuevo (se supone que no hay código previo) y verificación.
RESALTA: EvalPlus: con pruebas más estrictas, la tasa de aciertos se reduce hasta en 28.9 %.
RESALTA: Remate: leer el código no sustituye ejecutarlo. La idea vuelve en la diapositiva 20.
OJO: Nunca digas «baja a 28.9 %»; di «se reduce hasta en 28.9 %».
PASA: «De ahí sale la pregunta de investigación.»
VOZ: Diapositiva dos, el problema. Un minuto y medio. Tu mensaje: las herramientas de IA cubren tramos sueltos del ciclo, y la persona las encadena a mano. Recorre las tres tarjetas en orden. Continuidad: cada etapa parte de cero. Proyecto nuevo: se supone que no hay código previo, cuando casi todo el trabajo ocurre sobre aplicaciones que ya existen. Y verificación. En esa tercera tarjeta está la cifra que más cuidado pide: con pruebas más estrictas, la tasa de aciertos se reduce hasta en veintiocho punto nueve por ciento. Se reduce hasta en; nunca digas que baja a. Remata con: leer el código no sustituye ejecutarlo. Esa idea regresa en la diapositiva veinte, así que dila con calma. Para pasar: de ahí sale la pregunta de investigación.

## 3 · pregunta · Pregunta de investigación · 1:00
MENSAJE: Lee la pregunta completa, despacio.
RESALTA: Verificable: compuertas de ejecución y pruebas de humo.
RESALTA: Revisable: la revisión recibe el contexto de la HU.
RESALTA: Generalizable: dos proyectos distintos y un proveedor de IA intercambiable.
OJO: Esas tres palabras organizan el resto de la exposición; no las pases de largo.
PASA: «La pregunta general se baja a cinco específicas.»
VOZ: Diapositiva tres, la pregunta de investigación. Un minuto. Aquí sí lee la pregunta completa, despacio, sin prisa. Después subraya tres palabras, porque organizan todo lo que sigue. Verificable: hay compuertas de ejecución y pruebas de humo. Revisable: la revisión recibe el contexto de la historia de usuario. Generalizable: dos proyectos distintos y un proveedor de IA intercambiable. Si puedes, señala cada palabra en la pantalla mientras la dices. Para pasar: la pregunta general se baja a cinco específicas.

## 4 · preguntas · Preguntas específicas · 1:00, recortable
MENSAJE: «Cinco preguntas: cuatro de medición y una exploratoria; cada una se responde más adelante con datos de las corridas.»
RESALTA: Nómbralas por tema: PI1 cobertura, PI2 revisión con contexto, PI3 generalización, PI4 proveedores, PI5 defectos que solo aparecen al ejecutar.
RESALTA: Adelanta tú que PI4 queda sin respuesta, por saldo y facturación de las APIs.
OJO: No leas las cinco preguntas completas.
PASA: «Antes de los resultados, el enfoque, porque explica por qué no hay hipótesis.»
VOZ: Diapositiva cuatro, las preguntas específicas. Un minuto, y es recortable si vas tarde. No leas las cinco. Nómbralas por tema: PI uno, cobertura de los criterios; PI dos, revisión con contexto; PI tres, generalización; PI cuatro, proveedores; y PI cinco, la exploratoria, los defectos que solo aparecen al ejecutar. Di que cada una se responde más adelante con datos de las corridas. Y aquí adelanta tú mismo lo incómodo: PI cuatro queda sin respuesta, porque las corridas por API no se pudieron hacer por saldo y facturación. Es mejor que lo digas tú a que lo descubra el jurado. Para pasar: antes de los resultados, el enfoque, porque explica por qué no hay hipótesis.

## 5 · enfoque · Enfoque de la investigación · 1:30
MENSAJE: «Es ciencia del diseño: se construye un artefacto y se evalúa su utilidad con preguntas, no con hipótesis.»
RESALTA: Hevner et al. (apartado 4.1.1). La guía del ITZ marca hipótesis y variables como «si es pertinente».
RESALTA: Las tres hipótesis de una versión anterior repetían tres preguntas y no podían comprobarse.
RESALTA: Cada pregunta se responde con las dos corridas (E1c y E3c) y con un experimento de control con Wilcoxon (0.05).
RESALTA: Lo que entrega la tesis: el artefacto funcionando y la evidencia de qué tan bien resuelve el problema y dónde no.
OJO: Si preguntan: las hipótesis se quitaron en la v05 a sugerencia de la directora (ADR-0093).
PASA: «Con ese enfoque, el objetivo fue construir el sistema.»
VOZ: Diapositiva cinco, el enfoque. Un minuto y medio. Tu mensaje: es ciencia del diseño; se construye un artefacto y se evalúa su utilidad con preguntas, no con hipótesis. Dilo temprano, para que nadie espere la comprobación de una hipótesis. Menciona a Hevner y colaboradores. Luego explica por qué no hay hipótesis: las tres de una versión anterior repetían tres de las preguntas y no podían comprobarse, y la guía del Tecnológico marca hipótesis y variables como si es pertinente. Después, cómo se responde cada pregunta: con las dos corridas completas y con un experimento de control con la prueba de Wilcoxon. Cierra con lo que entrega la tesis: el artefacto funcionando y la evidencia de qué tan bien resuelve el problema, y dónde todavía no. Para pasar: con ese enfoque, el objetivo fue construir el sistema.

## 6 · objetivo · Objetivo general · 1:15
MENSAJE: «Diseñar e implementar un sistema de skills que, desde una historia de usuario, orqueste todo el ciclo de una funcionalidad.»
RESALTA: Para quién: equipos pequeños y personas que desarrollan solas, con backlog en una herramienta de seguimiento.
RESALTA: Trazabilidad: cada HU deja especificación, casos, paquetes, PR revisado e informe de pruebas de humo.
RESALTA: Control: las compuertas impiden avanzar sobre código que no compila o no pasa sus pruebas.
OJO: Menciona que hay once objetivos específicos y que su cumplimiento se ve en la diapositiva 23.
PASA: «¿Qué hay ya hecho en este campo?»
VOZ: Diapositiva seis, el objetivo general. Un minuto y cuarto. Tu mensaje: diseñar e implementar un sistema de skills que, desde una historia de usuario, orqueste todo el ciclo de una funcionalidad. Después, para quién: equipos pequeños y personas que desarrollan solas, con su backlog en una herramienta de seguimiento. Y qué aporta, en dos palabras. Trazabilidad, porque cada historia deja su especificación, sus casos, sus paquetes, el Pull Request revisado y el informe de humo. Y control, porque las compuertas impiden avanzar sobre código que no compila o no pasa sus pruebas. Menciona que hay once objetivos específicos y que su cumplimiento lo muestras al final, en la diapositiva veintitrés. Para pasar: ¿qué hay ya hecho en este campo?

## 7 · estado-arte · Estado del arte · 1:30
MENSAJE: «Cada línea de trabajo automatiza bien un tramo; ninguna combina los cuatro rasgos.»
RESALTA: Los cuatro rasgos: parte de una HU, revisa con HU y arquitectura, valida en un ambiente, llega al despliegue.
RESALTA: Loom es el único de la tabla que cubre los cuatro.
RESALTA: Lo más cercano: SGCR (revisión anclada en especificaciones escritas por personas) y Ferreira et al. (guiones de aceptación desde HU).
OJO: Los criterios se fijaron antes de llenar la tabla. «No descrito» significa que la fuente no lo dice, no que la herramienta no lo haga.
PASA: «Loom junta esos rasgos en un solo flujo. Así funciona.»
VOZ: Diapositiva siete, el estado del arte. Un minuto y medio. Tu mensaje: cada línea de trabajo automatiza bien un tramo, pero ninguna combina los cuatro rasgos. Nombra las cuatro columnas: parte de una historia de usuario, revisa con la historia y la arquitectura, valida en un ambiente y llega hasta el despliegue. Luego baja a la última fila: Loom es el único de la tabla que cubre los cuatro. Dos cosas que te dan rigor. Los criterios se fijaron antes de llenar la tabla. Y No descrito significa que la fuente no lo dice, no que la herramienta no lo haga. Lo más cercano a Loom: SGCR, que ancla la revisión en especificaciones escritas por personas, y Ferreira y colaboradores, que generan guiones de aceptación desde historias de usuario. Para pasar: Loom junta esos rasgos en un solo flujo; así funciona.

## 8 · propuesta · La propuesta · 2:00
MENSAJE: «Todas las etapas parten de la misma HU, y cada resultado se comprueba ejecutándolo.»
RESALTA: Recorre el flujo con el dedo: HU, especificación, casos, arquitectura aprobada, paquetes, código y PR, compuertas, revisión con contexto, CI en verde y fusión, despliegue, pruebas de humo.
RESALTA: Contexto común: la HU, sus criterios, sus casos y la arquitectura llegan al código, a la revisión y a las pruebas de humo.
RESALTA: Lo azul son comprobaciones que no dependen del modelo: compilación, pruebas unitarias, CI y ejecución contra un ambiente real.
OJO: Una persona conserva las decisiones de criterio: aprobar la arquitectura y confirmar los supuestos.
PASA: «Ese flujo lo ejecutan diez skills encadenadas.»
VOZ: Diapositiva ocho, la propuesta. Dos minutos; es de las importantes. Tu mensaje: todas las etapas parten de la misma historia de usuario, y cada resultado se comprueba ejecutándolo. Recorre el flujo con el dedo, en orden: historia, especificación, casos de prueba, arquitectura aprobada, paquetes, código y Pull Request, compuertas, revisión con contexto, integración continua en verde y fusión, despliegue y pruebas de humo. Luego explica la idea del contexto común: la historia, sus criterios, sus casos y la arquitectura llegan al código, a la revisión y a las pruebas de humo. Y explica lo azul: son comprobaciones que no dependen del modelo, como compilar, las pruebas unitarias, la integración continua y la ejecución contra un ambiente real. Deja claro que una persona conserva las decisiones de criterio: aprobar la arquitectura y confirmar los supuestos. Para pasar: ese flujo lo ejecutan diez skills encadenadas.

## 9 · skills · Loom por dentro · 2:00
MENSAJE: «Diez skills encadenadas; la salida de una es el contexto de la siguiente.»
RESALTA: Las que analizan devuelven salida estructurada; las que escriben código trabajan como agentes sobre una copia del repositorio.
RESALTA: Señala la 7, revisión con contexto: es la que se mide en el experimento de control.
RESALTA: La 3, diagnóstico de lo que ya existe, está implementada pero no se ejercitó: los dos proyectos partieron de cero.
OJO: Si preguntan qué es una skill: instrucciones empaquetadas que el modelo sigue para una tarea (glosario, diapositiva 30).
PASA: «Las skills viven dentro de una aplicación web.»
VOZ: Diapositiva nueve, Loom por dentro. Dos minutos. Tu mensaje: diez skills encadenadas; la salida de una es el contexto de la siguiente. Explica que hay dos tipos: las que analizan devuelven salida estructurada, y las que escriben código trabajan como agentes sobre una copia del repositorio. Luego señala dos números. La siete, la revisión con contexto, porque es la que se mide en el experimento de control. Y la tres, el diagnóstico de lo que ya existe: está implementada, pero no se ejercitó, porque los dos proyectos partieron de cero. Dilo tú antes de que te lo pregunten. Si alguien pregunta qué es una skill: instrucciones empaquetadas que el modelo sigue para una tarea. Para pasar: las skills viven dentro de una aplicación web.

## 10 · plataforma · La plataforma · 1:30, recortable
MENSAJE: «Una aplicación web lleva cada HU por cuatro fases: requerimientos, diseño, desarrollo e implementación.»
RESALTA: En la captura: las tres HUs de E1c con 14, 14 y 16 casos de prueba.
RESALTA: Proveedor intercambiable por configuración: Claude por API, Gemini por API o el CLI de Claude. Las skills no saben cuál está activo.
RESALTA: Más de noventa ADRs documentan las decisiones (anexo A).
OJO: El stack de Loom (FastAPI y MongoDB, Angular con PrimeNG, GitHub y Google Cloud Run) dilo rápido; no es el punto.
PASA: «¿Cómo se validó?»
VOZ: Diapositiva diez, la plataforma. Un minuto y medio, recortable. Tu mensaje: una aplicación web lleva cada historia por cuatro fases: requerimientos, diseño, desarrollo e implementación. Muestra la captura: son las tres historias del primer proyecto, con catorce, catorce y dieciséis casos de prueba. Menciona rápido cómo está hecha: FastAPI y MongoDB, Angular con PrimeNG, GitHub y Google Cloud Run. Lo que sí vale la pena subrayar es el proveedor intercambiable: Claude por API, Gemini por API o el CLI de Claude, elegido en la configuración del proyecto; las skills no saben cuál está activo. Y que más de noventa registros de decisión de arquitectura documentan cómo se construyó. Para pasar: ¿cómo se validó?

## 11 · metodologia · Cómo se validó · 1:30
MENSAJE: «Dos corridas completas en proyectos distintos y un experimento de control sobre la revisión.»
RESALTA: E1c: inventarios, Java y Angular, 21 de septiembre. E3c: agenda de taller, Node y React, 26 y 27 de septiembre.
RESALTA: Muestra: las tres primeras HUs del sprint, en el orden de prioridad del tablero; no se escogieron a mano.
RESALTA: Experimento C: los 29 PRs de las dos corridas, cada uno revisado dos veces.
RESALTA: Dilo sin rodeos: las corridas E1 a E4 por API quedaron configuradas pero no se ejecutaron por saldo y facturación. Por eso PI4 queda pendiente.
OJO: El título repite «Ciencia del diseño…» de la diapositiva 5. No lo leas otra vez; arranca por las corridas.
PASA: «Antes de los números, veamos una corrida en dos minutos y medio.»
VOZ: Diapositiva once, cómo se validó. Un minuto y medio. Ojo con el título: repite ciencia del diseño, de la diapositiva cinco, así que no lo leas otra vez; arranca directo por las corridas. Tu mensaje: dos corridas completas en proyectos distintos y un experimento de control sobre la revisión. E uno ce: inventarios, Java y Angular, el veintiuno de septiembre. E tres ce: agenda de un taller mecánico, Node y React, el veintiséis y veintisiete de septiembre. El experimento ce toma los veintinueve Pull Requests de las dos corridas y revisa cada uno dos veces. Subraya la muestra: las tres primeras historias del sprint, en el orden del tablero; no se escogieron a mano. Y di sin rodeos que las corridas por API quedaron configuradas, pero no se ejecutaron por saldo y facturación; por eso PI cuatro queda pendiente. Para pasar: antes de los números, veamos una corrida en dos minutos y medio.

## 12 · demo-video · Video de la demo · 3:00
MENSAJE: Deja que el video hable: tiene voz y subtítulos (2 min 31 s).
RESALTA: Primera flecha → reproduce el video; segunda flecha → avanza a la siguiente diapositiva.
RESALTA: Recorre E1c: lectura de HUs, especificación con supuestos, 44 casos, arquitectura aprobada, 12 paquetes, revisión con contexto, el paquete que falló y se corrigió, despliegue y pruebas de humo (36 de 44).
OJO: No hables encima del video. Respaldo: demo-loom-e1c.mp4 en la USB.
PASA: «Eso que vieron es la corrida E1c; ahora los números.»
VOZ: Diapositiva doce, el video. Unos tres minutos. Aquí lo técnico importa: la primera flecha reproduce el video y la segunda avanza a la siguiente diapositiva. Mientras corre, no hables encima: tiene voz y subtítulos, y dura dos minutos treinta y un segundos. El video recorre la corrida E uno ce: la lectura de las historias, la especificación con supuestos, cuarenta y cuatro casos, la arquitectura aprobada, doce paquetes, la revisión con contexto, el paquete que falló y se corrigió, el despliegue y las pruebas de humo, treinta y seis de cuarenta y cuatro. Lleva el respaldo en la USB. Al terminar, una sola frase: eso que vieron es la corrida E uno ce; ahora los números.

## 13 · e1c · Primer proyecto: E1c, inventarios · 2:00
MENSAJE: «El ciclo completo, de tres HUs a la aplicación desplegada y probada.»
RESALTA: Las cuatro cifras grandes: 44 casos, 12 paquetes fusionados, 36 de 44 pruebas de humo aprobadas, 16.67 USD nocionales por 128 llamadas.
RESALTA: En la tabla: generar el código se llevó 70.7 de los 113 minutos.
RESALTA: El límite, sin que te lo pregunten: 2 casos fallaron (bitácora de auditoría) y hubo tres pasos fuera de Loom: fusionar el PR de despliegue, recrear la base de datos y sembrar cuentas.
OJO: Es costo nocional: lo que habría costado por API. Se usó una suscripción del CLI. No digas «costó 16.67 dólares» a secas.
PASA: «¿Funciona igual en otro dominio y otro stack?»
VOZ: Diapositiva trece, el primer proyecto, inventarios. Dos minutos. Aquí empieza el bloque de resultados, y la regla es: primero lo que salió bien, y luego, sin que te lo pregunten, el límite. Tu mensaje: el ciclo completo, de tres historias a la aplicación desplegada y probada. Lee las cuatro cifras grandes: cuarenta y cuatro casos de prueba, doce paquetes fusionados, treinta y seis de cuarenta y cuatro pruebas de humo aprobadas, y dieciséis dólares con sesenta y siete centavos de costo nocional, por ciento veintiocho llamadas. En la tabla, señala que generar el código se llevó setenta punto siete de los ciento trece minutos. Luego el límite: dos casos fallaron, los de la bitácora de auditoría, y hubo tres pasos fuera de Loom: fusionar el Pull Request de despliegue, recrear la base de datos y sembrar cuentas. Cuidado: es costo nocional, lo que habría costado por API; se usó una suscripción. Para pasar: ¿funciona igual en otro dominio y otro stack?

## 14 · e3c · Segundo proyecto: E3c, agenda de taller · 2:00
MENSAJE: «Otro dominio y otro stack, sin cambiar ninguna skill.»
RESALTA: 101 casos, 17 paquetes fusionados, 68 de 101 aprobados, 532 llamadas, 120.99 USD nocionales.
RESALTA: Stack generado: Node con NestJS y Prisma, React con Vite. Lo propuso la skill de arquitectura.
RESALTA: Revisión: en la primera ronda, 10 paquetes con observaciones (59, de ellas 10 mayores).
RESALTA: El límite: el despliegue automático falló cuatro veces; salió al tercer lanzamiento manual.
OJO: Si preguntan por qué costó más: sobre todo por el modelo (E3c corrió con Opus) y porque las pruebas de humo de la HU-001 se repitieron tres veces. La nube costó 69.92 pesos en todo el periodo.
PASA: «Puestas lado a lado…»
VOZ: Diapositiva catorce, el segundo proyecto, la agenda de taller. Dos minutos. Tu mensaje: otro dominio y otro stack, sin cambiar ninguna skill. Las cifras: ciento un casos, diecisiete paquetes fusionados, sesenta y ocho de ciento uno aprobados, y quinientas treinta y dos llamadas, con ciento veinte dólares con noventa y nueve centavos de costo nocional. El stack lo propuso la skill de arquitectura: Node con NestJS y Prisma, y React con Vite. En la primera ronda de revisión, diez paquetes tuvieron observaciones: cincuenta y nueve, diez de ellas mayores. El límite, dilo tú: el despliegue automático falló cuatro veces, y salió al tercer lanzamiento manual. Si te preguntan por qué costó más: sobre todo por el modelo, porque esta corrida usó Opus, y porque las pruebas de humo de la primera historia se repitieron tres veces. La nube costó poco: sesenta y nueve pesos con noventa y dos centavos en todo el periodo. Para pasar: puestas lado a lado.

## 15 · comparacion · Comparación de las dos corridas · 1:30, recortable
MENSAJE: «Las dos completaron el ciclo; ninguna desplegó al primer intento.»
RESALTA: Aprobados 82 % y 67 %; bloqueados 14 % y 24 %.
RESALTA: Tres rasgos que se repiten: lo que la revisión no ve aparece al ejecutar; el despliegue es la etapa más frágil; los bloqueados vienen de datos o cuentas que el ambiente no tenía.
OJO: Di antes de que pregunten: la comparación muestra la forma de cada corrida, no compara calidad, porque el modelo y la versión de la plataforma cambiaron entre ellas.
PASA: «Ahora, pregunta por pregunta. PI1: cobertura.»
VOZ: Diapositiva quince, la comparación. Un minuto y medio, recortable. Tu mensaje: las dos completaron el ciclo, y ninguna desplegó al primer intento. Señala las barras: aprobados, ochenta y dos y sesenta y siete por ciento; bloqueados, catorce y veinticuatro por ciento. Y di antes de que te pregunten que esta comparación muestra la forma de cada corrida, no compara calidad, porque entre una y otra cambiaron el modelo y la versión de la plataforma. Cierra con los tres rasgos que se repiten: lo que la revisión no ve aparece al ejecutar; el despliegue es la etapa más frágil; y los bloqueados vienen de datos o cuentas que el ambiente no tenía. Para pasar: ahora, pregunta por pregunta. PI uno, cobertura.

## 16 · pi1-cobertura · PI1: cobertura · 1:30
MENSAJE: «Todos los criterios quedaron cubiertos, pero siete de cada diez los infirió el sistema.»
RESALTA: 110 de 110 criterios con al menos un caso; 77 inferidos (70 %).
RESALTA: Lo que sí dice: ningún caso apunta a un criterio que no exista.
RESALTA: Lo que no dice: cubrir no es verificar. De 145 casos, 104 aprobados, 11 fallidos y 30 bloqueados.
OJO: Nunca digas «cobertura del 100 %» a secas. Si preguntan «¿se evalúa contra sí mismo?»: es un riesgo real y declarado; Loom marca los supuestos y no avanza hasta que una persona los confirma.
PASA: «PI2 es la que tiene experimento de control.»
VOZ: Diapositiva dieciséis, PI uno, cobertura. Un minuto y medio. Tu mensaje: todos los criterios quedaron cubiertos, pero siete de cada diez los infirió el sistema. Las cifras: ciento diez de ciento diez criterios con al menos un caso, y setenta y siete de ellos inferidos, el setenta por ciento. Lo que sí dice: ningún caso apunta a un criterio que no exista. Lo que no dice: cubrir no es verificar; de ciento cuarenta y cinco casos, ciento cuatro se aprobaron, once fallaron y treinta quedaron bloqueados. Cuidado con decir cobertura del cien por ciento a secas: di siempre la otra mitad, que siete de cada diez fueron inferidos. Y si te preguntan si Loom se evalúa contra sí mismo: es un riesgo real y declarado; Loom marca los supuestos y no avanza hasta que una persona los confirma. Para pasar: PI dos es la que tiene experimento de control.

## 17 · expc-diseno · PI2: diseño del experimento · 1:30, recortable
MENSAJE: «¿Revisa mejor el modelo cuando conoce la historia de usuario?»
RESALTA: 29 PRs, cada uno revisado dos veces con el mismo modelo (claude-sonnet-5): con HU, casos y arquitectura, y solo con el diff.
RESALTA: 177 observaciones: 85 con contexto y 92 solo con el diff.
RESALTA: Las calificó a ciegas un segundo modelo (claude-opus-5-5) con una rúbrica de cuatro categorías escrita antes.
OJO: Rigor que conviene mencionar: una primera ejecución con contexto se descartó porque tomó un paquete que ya traía las observaciones originales; se detectó antes de calificar.
PASA: «¿Qué salió?»
VOZ: Diapositiva diecisiete, el diseño del experimento. Un minuto y medio, recortable. La pregunta: ¿revisa mejor el modelo cuando conoce la historia de usuario? Explica el diseño en tres pasos. Uno: veintinueve Pull Requests, cada uno revisado dos veces con el mismo modelo; una vez con la historia, sus casos y la arquitectura, y otra solo con el diff. Dos: salieron ciento setenta y siete observaciones, ochenta y cinco con contexto y noventa y dos sin él. Tres: un segundo modelo las calificó a ciegas, con una rúbrica de cuatro categorías escrita antes. Menciona un detalle que da rigor: una primera ejecución con contexto se descartó porque tomó un paquete que ya traía las observaciones originales, y eso se detectó antes de calificar. Para pasar: ¿qué salió?

## 18 · expc-resultado · PI2: resultado · 2:00
MENSAJE: «El contexto no aumentó la relevancia: 32.9 % frente a 30.4 %, sin diferencia significativa.»
RESALTA: Wilcoxon p = 1.0. 28 relevantes en cada condición; la proporción sube con contexto solo porque esa condición hizo menos observaciones.
RESALTA: Pareado: mejor con contexto en 7 PRs, peor en 7, igual en 15.
RESALTA: Cerca de dos de cada tres observaciones fueron ruido o falsas, con contexto y sin él.
OJO: Es preliminar: calificó un modelo; falta una persona. No digas «la revisión con contexto es mejor».
PASA: «El resultado negativo también es un resultado: el contexto no sube la proporción de aciertos, pero sí cambia qué se encuentra.»
VOZ: Diapositiva dieciocho, el resultado de PI dos. Dos minutos, y aquí cuida el tono. Tu mensaje: el contexto no aumentó la relevancia: treinta y dos punto nueve por ciento frente a treinta punto cuatro, sin diferencia significativa; la prueba de Wilcoxon da p igual a uno. Hubo veintiocho observaciones relevantes en cada condición; la proporción sube con contexto solo porque esa condición hizo menos observaciones. En la comparación pareada, el contexto ganó en siete Pull Requests, perdió en siete y empató en quince. Y un dato que conviene decir tú: cerca de dos de cada tres observaciones fueron ruido o falsas, con contexto y sin él. Remarca que es preliminar: calificó un modelo y falta una persona. Para que no suene a fracaso, pasa así: el resultado negativo también es un resultado; el contexto no sube la proporción de aciertos, pero sí cambia qué se encuentra.

## 19 · expc-hallazgos · PI2: lo que sí cambió · 1:30
MENSAJE: «El contexto cambió qué encuentra la revisión.»
RESALTA: Solo con contexto se revisa contra criterios de aceptación: 13 observaciones, 6 relevantes. Sin contexto, 0.
RESALTA: 47 hallazgos relevantes distintos entre las dos revisiones; 19 de los 28 de cada una no aparecen en la otra.
RESALTA: Se complementan más de lo que se sustituyen.
OJO: Comenta tú la fila de seguridad: sin contexto encontró más problemas de seguridad relevantes, 12 frente a 5, aunque con más ruido. La tesis no explica la causa; si preguntan, dilo así.
PASA: «Y lo que ninguna revisión vio, apareció al ejecutar.»
VOZ: Diapositiva diecinueve, lo que sí cambió. Un minuto y medio. Tu mensaje: el contexto cambió qué encuentra la revisión. Señala la primera fila de la tabla: solo con contexto se revisa contra los criterios de aceptación; trece observaciones, seis relevantes; sin contexto, cero. Luego las dos cifras grandes: hay cuarenta y siete hallazgos relevantes distintos entre las dos revisiones, y diecinueve de los veintiocho de cada una no aparecen en la otra. Se complementan más de lo que se sustituyen. Y comenta tú la fila de seguridad, no esperes a que la vean: sin contexto encontró más problemas de seguridad relevantes, doce frente a cinco, aunque con más ruido. La tesis no explica la causa; si preguntan, dilo así, y agrega que es otra razón para usar las dos revisiones juntas. Para pasar: y lo que ninguna revisión vio, apareció al ejecutar.

## 20 · pi5-ejecucion · PI5: lo que solo aparece al ejecutar · 1:30, no recortar
MENSAJE: «Este es el hallazgo más sólido: las comprobaciones por ejecución son indispensables.»
RESALTA: E1c: la bitácora de auditoría no apareció en ninguna de las 66 observaciones de sus 12 revisiones; la encontraron las pruebas de humo.
RESALTA: E3c: las pruebas de humo encontraron nueve omisiones, otra vez la auditoría entre ellas.
RESALTA: El CI detuvo dos paquetes en E3c; uno ya lo había aprobado la revisión.
OJO: Conéctala con la diapositiva 2: leer el código, aun con contexto, no sustituye ejecutarlo.
PASA: «Última pregunta: ¿generaliza?»
VOZ: Diapositiva veinte, lo que solo aparece al ejecutar. Un minuto y medio, y esta no se recorta nunca. Tu mensaje: es el hallazgo más sólido del trabajo; las comprobaciones por ejecución son indispensables. Recorre las tres tarjetas. En E uno ce, la bitácora de auditoría no apareció en ninguna de las sesenta y seis observaciones de sus doce revisiones; la encontraron las pruebas de humo. En E tres ce, las pruebas de humo encontraron nueve omisiones, otra vez la auditoría entre ellas. Y la integración continua detuvo dos paquetes; uno ya lo había aprobado la revisión. Cierra conectando con la diapositiva dos: leer el código, aun con contexto, no sustituye ejecutarlo. Dilo con convicción: es la idea que quieres que el jurado se lleve. Para pasar: última pregunta, ¿generaliza?

## 21 · pi3-generalizacion · PI3: generalización · 1:30
MENSAJE: «Las skills no cambiaron; la plataforma tuvo que soltar supuestos del primer proyecto.»
RESALTA: Estructura en la raíz del repositorio → falló el release → ADR-0086.
RESALTA: Base de datos en variables sueltas y en JDBC → el backend no arrancó → ADR-0087.
RESALTA: Rol igual al nombre de una cuenta → 33 de 35 casos bloqueados en una HU → ADR-0088.
RESALTA: La compuerta que encuentra el proyecto de cada capa → sigue abierto.
OJO: Es respuesta parcial: el flujo generaliza, la infraestructura todavía no del todo. Lección: adaptar pruebas e infraestructura a la forma del código generado, no al revés.
PASA: «Junto todo en una tabla de respuestas.»
VOZ: Diapositiva veintiuno, PI tres, generalización. Un minuto y medio. Tu mensaje: las skills no cambiaron; la plataforma tuvo que soltar supuestos del primer proyecto. Recorre la tabla fila por fila, rápido. Suponer el backend y el frontend en la raíz del repositorio hizo fallar el release, y se corrigió con el ADR ochenta y seis. La base de datos en variables sueltas impidió arrancar el backend: ADR ochenta y siete. El rol del caso igual al nombre de una cuenta bloqueó treinta y tres de treinta y cinco casos de una historia: ADR ochenta y ocho. Y la compuerta que busca cada capa sigue abierta. Por eso es una respuesta parcial: el flujo generaliza, la infraestructura todavía no del todo. La lección: las pruebas y la infraestructura deben adaptarse a la forma del código generado, no al revés. Para pasar: junto todo en una tabla de respuestas.

## 22 · respuestas · Respuestas a las preguntas · 2:00, no recortar
MENSAJE: «El sistema se implementó y completó el ciclo de punta a punta en dos proyectos; las comprobaciones por ejecución son indispensables.»
RESALTA: Recorre la tabla con una línea por pregunta: lo que se comprobó y lo que queda por medir.
RESALTA: Grado de respuesta, con las palabras de la tesis (6.1.1): PI1, PI3 y PI5 parciales; PI2 preliminar; PI4 sin respuesta.
OJO: Los objetivos van en la siguiente diapositiva; aquí basta con las cinco respuestas.
PASA: «Las preguntas se responden con evidencia; los objetivos, con lo que se construyó.»
VOZ: Diapositiva veintidós, las respuestas. Dos minutos, y no se recorta. Tu mensaje: el sistema se implementó y completó el ciclo de punta a punta en dos proyectos, y las comprobaciones por ejecución son indispensables. Recorre la tabla con una línea por pregunta. PI uno: ciento diez de ciento diez criterios con caso, pero el setenta por ciento inferidos. PI dos: el contexto cambia el tipo de hallazgo; la relevancia salió igual, según un modelo. PI tres: ciclo completo en otro dominio sin cambiar ninguna skill, aunque cambió la plataforma. PI cuatro: el proveedor se cambia por configuración, pero falta comparar calidad y costo. PI cinco: defectos que solo aparecieron al ejecutar, en los dos proyectos. Si te preguntan por el grado de respuesta, usa las palabras de la tesis: PI uno, tres y cinco, parciales; PI dos, preliminar; PI cuatro, sin respuesta. Para pasar: las preguntas se responden con evidencia; los objetivos, con lo que se construyó.

## 23 · objetivos · Cumplimiento de los objetivos · 1:00
MENSAJE: «Ocho de once cumplidos; tres en parte, y la tesis los declara así.»
RESALTA: Ocho, contando el 9, que pedía solo el diseño de la indexación de varios repositorios.
RESALTA: En parte: el 1 (Jira y Markdown, no GitHub como fuente), el 10 (dos dominios, pero ambos nuevos y de Jira) y el 11 (métricas por skill y por paquete, no por HU).
RESALTA: Alcance ampliado: despliegue a Google Cloud, release automático, compuertas antes del PR, corrección con el registro del CI y decisiones sobre supuestos.
OJO: El alcance ampliado salió de una necesidad: sin desplegar no hay ambiente para las pruebas de humo del objetivo 7.
PASA: «Una pregunta natural es cuánto esfuerzo humano representa esto. La tesis no lo midió, pero hice una estimación para hoy.»
VOZ: Diapositiva veintitrés, los objetivos. Un minuto. Tu mensaje: ocho de once cumplidos, tres en parte, y la tesis los declara así. Ocho, contando el nueve, que pedía solo diseñar la indexación de varios repositorios. Los tres en parte, uno por uno. El uno, porque las historias se leen de Jira y de Markdown, pero no de GitHub. El diez, porque los dos proyectos son de dominios distintos, pero ambos nuevos y de Jira. Y el once, porque las métricas están por skill y por paquete, no agregadas por historia. Luego señala el alcance ampliado, con el despliegue a Google Cloud y el release automático, y explica que salió de una necesidad: sin desplegar no hay ambiente para las pruebas de humo. Para pasar: una pregunta natural es cuánto esfuerzo humano representa esto; la tesis no lo midió, pero hice una estimación para hoy.

## 24 · esfuerzo-humano · Estimación de esfuerzo humano · 1:30
MENSAJE: «Aun en el escenario más favorable a la persona, son semanas de trabajo experto contra horas de proceso más la supervisión.»
RESALTA: Dilo primero: es posterior a la tesis, no parte de ella.
RESALTA: COCOMO II.2000 sobre las líneas reales de producción. E1c: 287 h de experto (7 semanas) contra 1.9 h de proceso. E3c: 605 h (15 semanas) contra 4.7 h.
RESALTA: Salvedades de memoria: COCOMO da cifras altas en aplicaciones pequeñas; el código de IA puede ser más extenso; el de Loom también tuvo omisiones (2 y 9 casos fallidos).
OJO: Las horas de supervisión no se midieron. Nunca digas «N veces más rápido».
PASA: «¿Qué le recomendaría a quien quiera hacer algo semejante?»
VOZ: Diapositiva veinticuatro, la estimación de esfuerzo. Un minuto y medio. Lo primero que dices: esto es posterior a la tesis, no parte de ella. Tu mensaje: aun en el escenario más favorable a la persona, son semanas de trabajo experto contra horas de proceso, más la supervisión. Usa la columna del equipo experto. En el primer proyecto, doscientas ochenta y siete horas, siete semanas, contra uno punto nueve horas de proceso. En el segundo, seiscientas cinco horas, quince semanas, contra cuatro punto siete. El método es COCOMO dos punto dos mil, sobre las líneas reales de código de producción. Y estas salvedades tienes que poder decirlas de memoria: las horas de supervisión no se midieron, por eso nunca dices tantas veces más rápido; COCOMO tiende a dar cifras altas en aplicaciones pequeñas; el código de una IA puede ser más extenso; y el código de Loom también tuvo omisiones. Para pasar: ¿qué le recomendaría a quien quiera hacer algo semejante?

## 25 · recomendaciones · Recomendaciones · 1:00
MENSAJE: «Lo que dejan las corridas para quien adopte un enfoque semejante.»
RESALTA: Compilar y probar antes del PR: una compuerta local y barata detiene lo que llegaría roto.
RESALTA: Filtrar las observaciones antes de corregir: dos de cada tres fueron ruido o falsas.
RESALTA: Separar criterios explícitos e inferidos: siete de cada diez los escribió el sistema.
RESALTA: Sembrar cuentas y datos antes de probar: casi todos los bloqueados dependían de eso.
OJO: Si sobra tiempo, las otras de 6.2: no fusionar con el CI distinto de verde, congelar modelo y plataforma antes de medir, prever el límite de uso del proveedor, declarar las intervenciones.
PASA: «Y lo que queda por hacer.»
VOZ: Diapositiva veinticinco, recomendaciones. Un minuto. Tu mensaje: lo que dejan las corridas para quien adopte un enfoque semejante. Son cuatro, y cada una viene de un dato que ya mostraste. Compilar y probar antes del Pull Request, porque una compuerta local y barata detiene lo que llegaría roto. Filtrar las observaciones antes de corregir, porque dos de cada tres fueron ruido o falsas. Separar criterios explícitos e inferidos, porque siete de cada diez los escribió el sistema. Y sembrar cuentas y datos antes de probar, porque casi todos los bloqueados dependían de eso. Si te sobra tiempo, agrega las otras de la tesis: no fusionar con la integración continua distinta de verde, congelar el modelo y la plataforma antes de medir, prever el límite de uso del proveedor y declarar las intervenciones. Para pasar: y lo que queda por hacer.

## 26 · trabajo-futuro · Trabajo futuro · 1:00
MENSAJE: «La herramienta funciona, las mediciones están definidas y las corridas faltantes ya están configuradas.»
RESALTA: Calificación por una persona de las 177 observaciones y de la suficiencia de los casos.
RESALTA: Claude frente a Gemini por API, con el modelo fijado, para responder PI4.
RESALTA: Un proyecto con código previo, para ejercitar el diagnóstico de avance.
RESALTA: Una compuerta que encuentre el proyecto de cada capa aunque no esté en la raíz.
OJO: Cada tarjeta cierra un pendiente que ya declaraste; dilo así.
PASA: «Antes de cerrar, las preguntas que yo mismo me hago.»
VOZ: Diapositiva veintiséis, trabajo futuro. Un minuto. Tu mensaje: la herramienta funciona, las mediciones están definidas y las corridas faltantes ya están configuradas. Las cuatro tarjetas: que una persona califique a ciegas las ciento setenta y siete observaciones; repetir las corridas con Claude y con Gemini por API, con el modelo fijado, para responder PI cuatro; probar sobre un proyecto con código previo, para ejercitar el diagnóstico de avance; y que la compuerta encuentre el proyecto de cada capa aunque no esté en la raíz. Fíjate que cada tarjeta cierra un pendiente que ya declaraste; dilo así, y el jurado verá que todo cuadra. Para pasar: antes de cerrar, las preguntas que yo mismo me hago.

## 27 · preguntas-abiertas · Preguntas abiertas · 1:00, recortable
MENSAJE: «Son las preguntas que yo mismo me hago, y cómo las respondo hoy.»
RESALTA: Preséntala como honestidad intelectual.
RESALTA: Ámbar: límites que se cierran con más medición. Verde: preguntas con una respuesta favorable ya disponible.
RESALTA: Elige una o dos; por ejemplo, la de una IA calificando a otra IA, el límite principal de PI2.
OJO: Si vas tarde, salta al cierre y deja esta pantalla para cuando empiecen las preguntas: te sirve de apoyo.
PASA: Directo al cierre.
VOZ: Diapositiva veintisiete, preguntas abiertas. Un minuto, recortable. Tu mensaje: son las preguntas que yo mismo me hago, y cómo las respondo hoy. Preséntala como honestidad intelectual. Explica los colores: las ámbar son límites que se cierran con más medición; las verdes ya tienen una respuesta favorable. No las leas todas: elige una o dos, por ejemplo la de una IA calificando a otra, que es el límite principal de PI dos. Si vas tarde, salta directo al cierre y deja esta pantalla para cuando empiecen las preguntas: te sirve de apoyo.

## 28 · cierre · Cierre · 0:30
MENSAJE: «Una historia de usuario como contexto común, y cada resultado comprobado ejecutándolo.»
RESALTA: Agradece al comité por nombre: M.S.C. Mariana Ortiz, Dr. Iván Veyna y M.S.C. Andrés Salas.
RESALTA: Si sobra tiempo, ofrece la demo en vivo antes de las preguntas.
OJO: Luego, silencio: deja que el jurado empiece.
PASA: Preguntas del jurado.
VOZ: Diapositiva veintiocho, el cierre. Treinta segundos. Di la frase que resume todo: una historia de usuario como contexto común, y cada resultado comprobado ejecutándolo. Agradece al comité por su nombre: la maestra Mariana Ortiz, el doctor Iván Veyna y el maestro Andrés Salas. Si sobra tiempo, ofrece la demo en vivo antes de las preguntas. Y luego, silencio: deja que el jurado empiece. No llenes ese silencio; es normal que tarden unos segundos.

## 29 · glosario-1 · Glosario 1: preguntas, corridas y revisión · respaldo
MENSAJE: No se presenta: se abre solo si el jurado pregunta por un término marcado con ⁱ.
RESALTA: Aquí están PI1 a PI5, E1c y E3c, HU, Pull Request, diff, CI, pruebas de humo y el segundo modelo.
OJO: Lee la definición corta de la pantalla y vuelve a tu respuesta.
PASA: Regresa a la diapositiva donde estabas.
VOZ: Diapositivas veintinueve y treinta, el glosario. No se presentan; son de respaldo, después del cierre. Solo las abres si el jurado pregunta por un término marcado con la i pequeña naranja. Memoriza dónde está cada cosa. La veintinueve tiene las preguntas, las corridas y la revisión: PI uno a PI cinco, las dos corridas, historia de usuario, Pull Request, diff, integración continua, pruebas de humo y el segundo modelo.

## 30 · glosario-2 · Glosario 2: conceptos, herramientas y métodos · respaldo
MENSAJE: Conceptos, herramientas y métodos, también de respaldo.
RESALTA: Aquí están skill, compuerta, ADR, release, stack, costo nocional, CLI, API, COCOMO II, nominal, Wilcoxon, Jira, Playwright, ITZ y Google Cloud Run.
OJO: Lee la definición corta de la pantalla y vuelve a tu respuesta.
PASA: Regresa a la diapositiva donde estabas.
VOZ: La treinta tiene conceptos, herramientas y métodos: skill, compuerta, ADR, release, costo nocional, COCOMO, Wilcoxon, Jira, Playwright y Google Cloud Run. Si te piden explicar uno, lee la definición corta de la pantalla y vuelve a tu respuesta. Con esto termina el ensayo. Repite las diapositivas que te costaron más trabajo, hasta que puedas decir el mensaje de cada una sin mirar.
