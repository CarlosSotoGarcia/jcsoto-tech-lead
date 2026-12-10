# Ensayo por diapositiva

Guion del entrenador: una entrada por diapositiva del deck de la defensa, en el orden de `deck/project/deck.json`.
Cada entrada lleva el mensaje, lo que hay que resaltar, lo que hay que cuidar, la frase para pasar a la siguiente
y lo que dice la voz (VOZ). Las cifras salen de las diapositivas, sus notas y la guía de estudio; no se agrega nada
que no esté en la tesis. `generar_ensayo.py` convierte este archivo en audio, en `audio/ensayo.json` y en un MP4.

## 1 · portada · Portada · 0:45
MENSAJE: «Voy a presentar Loom, una plataforma que toma una historia de usuario de un backlog y la lleva, con inteligencia artificial, hasta código revisado, desplegado y probado.»
RESALTA: Saluda al jurado por nombre: M.S.C. Mariana Ortiz García (directora), Dr. Jaime Iván López Veyna (codirector) y M.S.C. Andrés Salas Núñez (revisor). Son los tres sinodales del examen.
RESALTA: Anuncia la duración: unos 40 minutos, con un video de demostración.
OJO: El título de la portada es el registrado ante el Tecnológico; léelo completo, sin abreviarlo.
PASA: «La exposición sigue el orden de la tesis.»
VOZ: Diapositiva uno, la portada. Tienes unos cuarenta y cinco segundos. Saluda al jurado por su nombre: la maestra Mariana Ortiz García, tu directora; el doctor Jaime Iván López Veyna, codirector, y el maestro Andrés Salas Núñez, revisor. Son los tres sinodales del examen. Luego di la frase que abre todo: voy a presentar Loom, una plataforma que toma una historia de usuario de un backlog y la lleva, con inteligencia artificial, hasta código revisado, desplegado y probado. Anuncia que son unos cuarenta minutos e incluyen un video. Lee completo el título de la tesis, que es el que aparece en la portada. Para pasar: la exposición sigue el orden de la tesis.

## 2 · indice · Índice · 0:30
MENSAJE: «La exposición sigue los seis capítulos de la tesis, del planteamiento a las conclusiones.»
RESALTA: No leas la lista: di que el orden es el de la tesis, que cada sección lleva su número de diapositiva y que el video de la demostración es la diapositiva 16.
RESALTA: Menciona que después del cierre hay diapositivas de respaldo: esfuerzo humano, preguntas abiertas y glosario.
OJO: Fueron observaciones de la directora: que la exposición siga cada capítulo y que el índice sea de la presentación, con el número de cada diapositiva. Que se note.
PASA: «Empiezo por el problema que motivó el trabajo.»
VOZ: Diapositiva dos, el índice. Treinta segundos. No leas la lista. Di una sola idea: la exposición sigue los seis capítulos de la tesis, del planteamiento a las conclusiones; cada sección lleva su número de diapositiva, y el video de la demostración es la diapositiva dieciséis. Menciona también que después del cierre hay diapositivas de respaldo, que solo abres si el jurado pregunta. Para pasar: empiezo por el problema que motivó el trabajo.

## 3 · problema · Problema · 1:30
MENSAJE: «Las herramientas de IA cubren un tramo estrecho del ciclo, y quien desarrolla una funcionalidad completa debe encadenarlas manualmente.»
RESALTA: Las tres carencias, una por tarjeta: falta de continuidad entre etapas, supuesto de proyecto nuevo y verificación insuficiente.
RESALTA: EvalPlus [4]: con pruebas más estrictas, la tasa de aciertos se reduce hasta en 28.9 %.
RESALTA: Cierre: la lectura del código no sustituye su ejecución. La idea vuelve en la diapositiva 25.
OJO: Nunca digas «baja a 28.9 %»; di «se reduce hasta en 28.9 %». Usa lenguaje formal: «encadenarlas manualmente», no «a mano».
PASA: «De este problema se deriva la pregunta general de investigación.»
VOZ: Diapositiva tres, el problema. Aquí empieza el capítulo uno, el planteamiento del problema. Un minuto y medio. Tu mensaje está en el párrafo de arriba: las herramientas de IA cubren un tramo estrecho del ciclo, y quien desarrolla una funcionalidad completa debe encadenarlas manualmente. Después recorre las tres carencias, una por tarjeta. Falta de continuidad entre etapas: no hay garantía de que todo parta de la misma historia de usuario. Supuesto de proyecto nuevo: la mayor parte del trabajo se hace sobre aplicaciones que ya existen. Y verificación insuficiente. En esa tercera tarjeta está la cifra que más cuidado pide: con pruebas más estrictas, la tasa de aciertos se reduce hasta en veintiocho punto nueve por ciento. Se reduce hasta en; nunca digas que baja a. La banda de abajo explica qué hizo EvalPlus. Cierra con: la lectura del código no sustituye su ejecución. Esa idea regresa en la diapositiva veinticinco. Para pasar: de este problema se deriva la pregunta general de investigación.

## 4 · pregunta · Pregunta de investigación · 1:00
MENSAJE: Lee la pregunta completa, despacio.
RESALTA: Verificable: compuertas de ejecución y pruebas de humo.
RESALTA: Revisable: la revisión recibe el contexto de la HU.
RESALTA: Generalizable: dos proyectos distintos y un proveedor de IA intercambiable.
OJO: Esas tres palabras organizan el resto de la exposición; no las pases de largo.
PASA: «La pregunta general se baja a cinco específicas.»
VOZ: Diapositiva cuatro, la pregunta de investigación. Un minuto. Aquí sí lee la pregunta completa, despacio, sin prisa. Después subraya tres palabras, porque organizan todo lo que sigue. Verificable: hay compuertas de ejecución y pruebas de humo. Revisable: la revisión recibe el contexto de la historia de usuario. Generalizable: dos proyectos distintos y un proveedor de IA intercambiable. Si puedes, señala cada palabra en la pantalla mientras la dices. Para pasar: la pregunta general se baja a cinco específicas.

## 5 · preguntas · Preguntas específicas · 1:00, recortable
MENSAJE: «Cinco preguntas: cuatro de medición y una exploratoria; cada una se responde más adelante con datos de las corridas.»
RESALTA: Nómbralas por tema: PI1 cobertura, PI2 revisión con contexto, PI3 generalización, PI4 proveedores, PI5 defectos que solo aparecen al ejecutar.
RESALTA: Adelanta tú que PI4 queda sin respuesta, por saldo y facturación de las APIs.
OJO: No leas las cinco preguntas completas.
PASA: «Las preguntas sirven a un objetivo.»
VOZ: Diapositiva cinco, las preguntas específicas. Un minuto, y es recortable si vas tarde. No leas las cinco. Nómbralas por tema: PI uno, cobertura de los criterios; PI dos, revisión con contexto; PI tres, generalización; PI cuatro, proveedores; y PI cinco, la exploratoria, los defectos que solo aparecen al ejecutar. Di que cada una se responde más adelante con datos de las corridas. Y aquí adelanta tú mismo lo incómodo: PI cuatro queda sin respuesta, porque las corridas por API no se pudieron hacer por saldo y facturación. Es mejor que lo digas tú a que lo descubra el jurado. Para pasar: las preguntas sirven a un objetivo.

## 6 · objetivo · Objetivo general · 1:00
MENSAJE: Lee el objetivo general completo; es el texto de la tesis.
RESALTA: La lista entre paréntesis es el ciclo completo: casos de prueba, diagnóstico, arquitectura, paquetes, código, revisión, integración y pruebas de humo.
RESALTA: Menciona que hay once objetivos específicos y que su cumplimiento se presenta en la diapositiva 28.
OJO: La diapositiva ya no tiene «Para quién» ni «Qué aporta»: esos puntos se dicen en la justificación.
PASA: «El trabajo se justifica por el contexto en que se aplica.»
VOZ: Diapositiva seis, el objetivo general. Un minuto. La diapositiva muestra el objetivo tal como está en la tesis: léelo completo y con calma. Diseñar e implementar un sistema de skills de IA que, a partir de una historia de usuario, orqueste todo el ciclo de desarrollo de una funcionalidad. La lista entre paréntesis es el ciclo completo; no hace falta que la expliques, solo que se escuche entera. Después menciona que el objetivo se desglosa en once objetivos específicos, y que su cumplimiento lo presentas en las conclusiones, en la diapositiva veintiocho. Para pasar: el trabajo se justifica por el contexto en que se aplica.

## 7 · justificacion · Justificación · 1:15
MENSAJE: «Una misma persona recorre todo el ciclo, y cada traspaso entre etapas tiene un costo.»
RESALTA: Contexto de aplicación: equipos pequeños y personas que desarrollan solas; esperas y pérdida de conocimiento en cada traspaso (Sedano et al. [5]).
RESALTA: Dilo tú, porque ya no está en la diapositiva: Bacchelli y Bird [2] encontraron que el principal reto de la revisión es comprender el código y el cambio.
RESALTA: Utilidad práctica: trazabilidad de cada HU y compuertas de ejecución. Aporte académico: medir la revisión con contexto frente a solo el diff.
OJO: El 55.8 % de Peng et al. [6] ya no está en la diapositiva. Si lo mencionas, aclara que es de una tarea acotada.
PASA: «Ahora, los alcances y las limitaciones del trabajo.»
VOZ: Diapositiva siete, la justificación. Un minuto y cuarto. La diapositiva tiene tres tarjetas y quedó más ligera; lo que se quitó lo dices tú. Primera tarjeta, el contexto de aplicación: equipos pequeños y personas que desarrollan solas, donde una misma persona aclara requerimientos, prueba, programa, revisa y despliega. Cita a Sedano y colaboradores: cada traspaso implica esperas y pérdida de conocimiento. Agrega, de viva voz, a Bacchelli y Bird: el principal reto de la revisión es comprender el código y el cambio, así que una revisión sin contexto no puede comprobar lo pedido. Segunda tarjeta, la utilidad práctica: trazabilidad y control. Tercera, el aporte académico: un marco reproducible para medir si la historia, sus casos y la arquitectura mejoran la revisión. Si mencionas el cincuenta y cinco punto ocho por ciento de Peng, aclara que es de una sola tarea acotada. Para pasar: ahora, los alcances y las limitaciones.

## 8 · alcances · Alcances y limitaciones · 1:00
MENSAJE: «Qué cubre Loom, qué queda fuera y qué limita los resultados.»
RESALTA: Alcance: aplicaciones web, de los requerimientos al despliegue; HUs de Jira o Markdown; pruebas de humo con Playwright; despliegue en Google Cloud.
RESALTA: Fuera de alcance: sustituir la revisión humana, optimizar para un lenguaje o framework, proyectos que no sean web; la indexación de varios repositorios queda solo en diseño.
RESALTA: Limitaciones: solo GitHub; dos proyectos propios, nuevos y con Jira; servicios externos; sin comparación entre proveedores (ADR-0092); la revisión la calificó un modelo.
OJO: Dilas aquí, con naturalidad: cuando lleguen los resultados, el jurado ya las conoce y no parece que escondes algo.
PASA: «Los conceptos en que se apoya: el marco teórico.»
VOZ: Diapositiva ocho, alcances y limitaciones. Un minuto. Tu mensaje: qué cubre Loom, qué queda fuera y qué limita los resultados. El alcance: aplicaciones web, de los requerimientos al despliegue, con historias de Jira o de Markdown, pruebas de humo y despliegue en Google Cloud. Fuera de alcance: sustituir la revisión humana, optimizar para un lenguaje en particular y los proyectos que no son web. Y las limitaciones, dichas con calma: solo GitHub; dos proyectos propios, nuevos y con Jira; dependencia de servicios externos; sin comparación entre proveedores; y la relevancia de la revisión la calificó un modelo, por eso PI dos es preliminar. Decirlas aquí te conviene: cuando lleguen los resultados, el jurado ya las conoce. Para pasar: los conceptos en que se apoya, el marco teórico.

## 9 · marco-teorico · Marco teórico · 1:15, recortable
MENSAJE: «Loom combina prácticas conocidas en un solo flujo, con la HU como contexto común.»
RESALTA: No leas la tabla. Recórrela en tres bloques: la IA (LLM, agentes y generación de código), los requisitos (HU, criterios y SDD) y la calidad (pruebas, revisión, CI/CD, ADR y evaluación experimental).
RESALTA: Los números entre corchetes son los de la lista de referencias de la tesis, en las diapositivas 31 y 32.
OJO: Si vas tarde, di solo la frase clave y pasa. Si preguntan por un concepto: SDD, ADR, ciencia del diseño, Wilcoxon y Arcuri y Briand son los más probables (2.10).
PASA: «¿Qué hay ya hecho en este campo?»
VOZ: Diapositiva nueve. Aquí empieza el capítulo dos, el marco teórico. Un minuto y cuarto, recortable. Tu mensaje: Loom combina prácticas conocidas en un solo flujo, con la historia de usuario como contexto común. No leas la tabla; recórrela en tres bloques. Primero la inteligencia artificial: modelos de lenguaje, agentes que usan herramientas y generación de código. Luego los requisitos: historias de usuario, criterios de aceptación y desarrollo dirigido por especificaciones. Y al final la calidad: pruebas, revisión de código, integración y entrega continuas, registros de decisión y evaluación experimental. Los números entre corchetes son los de las referencias de la tesis, que muestras al final. Si vas tarde, di solo la frase clave y pasa. Para pasar: ¿qué hay ya hecho en este campo?

## 10 · estado-arte · Estado del arte · 1:30
MENSAJE: «Cada línea de trabajo automatiza bien un tramo; ninguna combina los cuatro rasgos.»
RESALTA: Los cuatro rasgos: parte de una HU, revisa con HU y arquitectura, valida en un ambiente, llega al despliegue.
RESALTA: Loom es el único de la tabla que cubre los cuatro.
RESALTA: Lo más cercano: SGCR (revisión anclada en especificaciones escritas por personas) y Ferreira et al. (guiones de aceptación desde HU).
OJO: Los criterios se fijaron antes de llenar la tabla. «No descrito» significa que la fuente no lo dice, no que la herramienta no lo haga.
PASA: «Con eso, el capítulo 4: cómo se evaluó y cómo se construyó Loom.»
VOZ: Diapositiva diez, el estado del arte. Aquí empieza el capítulo tres. Un minuto y medio. Tu mensaje: cada línea de trabajo automatiza bien un tramo, pero ninguna combina los cuatro rasgos. Nombra las cuatro columnas: parte de una historia de usuario, revisa con la historia y la arquitectura, valida en un ambiente y llega hasta el despliegue. Luego baja a la última fila: Loom es el único de la tabla que cubre los cuatro. Dos cosas que te dan rigor. Los criterios se fijaron antes de llenar la tabla. Y No descrito significa que la fuente no lo dice, no que la herramienta no lo haga. Lo más cercano a Loom: SGCR, que ancla la revisión en especificaciones escritas por personas, y Ferreira y colaboradores, que generan guiones de aceptación desde historias de usuario. Para pasar: con eso, el capítulo cuatro; cómo se evaluó y cómo se construyó Loom.

## 11 · enfoque · Enfoque de la investigación · 1:00
MENSAJE: «Es ciencia del diseño: se construye un artefacto y se evalúa su utilidad con preguntas, no con hipótesis.»
RESALTA: Hevner et al. (apartado 4.1.1). La guía del ITZ marca hipótesis y variables como «si es pertinente».
RESALTA: Las tres hipótesis de una versión anterior repetían tres preguntas y no podían comprobarse.
RESALTA: Cada pregunta se responde con las dos corridas (E1c y E3c) y con un experimento de control con Wilcoxon (0.05).
RESALTA: La banda de abajo define la ciencia del diseño [59]: se construye un artefacto y se evalúa su utilidad frente al problema que lo motiva.
OJO: Si preguntan: las hipótesis se quitaron en la v05 a sugerencia de la directora (ADR-0093).
PASA: «Con ese enfoque, qué se corrió y sobre qué.»
VOZ: Diapositiva once, el enfoque. Aquí empieza el capítulo cuatro, la metodología. Un minuto. Tu mensaje: es ciencia del diseño; se construye un artefacto y se evalúa su utilidad con preguntas, no con hipótesis. Dilo al abrir la metodología, para que nadie espere la comprobación de una hipótesis. Menciona a Hevner y colaboradores. Luego explica por qué no hay hipótesis: las tres de una versión anterior repetían tres de las preguntas y no podían comprobarse, y la guía del Tecnológico marca hipótesis y variables como si es pertinente. Después, cómo se responde cada pregunta: con las dos corridas completas y con un experimento de control con la prueba de Wilcoxon. Cierra con la banda de abajo: en la ciencia del diseño se construye un artefacto y se evalúa su utilidad frente al problema que lo motiva. Para pasar: con ese enfoque, qué se corrió y sobre qué.

## 12 · metodologia · Diseño de la investigación · 1:00
MENSAJE: «Dos corridas completas en proyectos distintos y un experimento de control sobre la revisión.»
RESALTA: E1c: inventarios, Java y Angular, 21 de septiembre. E3c: agenda de taller, Node y React, 26 y 27 de septiembre.
RESALTA: Muestra: las tres primeras HUs del sprint, en el orden de prioridad del tablero; no se escogieron a mano.
RESALTA: Experimento C: los 29 PRs de las dos corridas, cada uno revisado dos veces.
RESALTA: Dilo sin rodeos: las corridas E1 a E4 por API quedaron configuradas pero no se ejecutaron por saldo y facturación. Por eso PI4 queda pendiente.
PASA: «Lo que se evaluó es este sistema. Así funciona.»
VOZ: Diapositiva doce, el diseño de la investigación. Un minuto. Tu mensaje: dos corridas completas en proyectos distintos y un experimento de control sobre la revisión. E uno ce: inventarios, Java y Angular, el veintiuno de septiembre. E tres ce: agenda de un taller mecánico, Node y React, el veintiséis y veintisiete de septiembre. El experimento ce toma los veintinueve Pull Requests de las dos corridas y revisa cada uno dos veces. Subraya la muestra: las tres primeras historias del sprint, en el orden del tablero; no se escogieron a mano. Y di sin rodeos que las corridas por API quedaron configuradas, pero no se ejecutaron por saldo y facturación; por eso PI cuatro queda pendiente. Para pasar: lo que se evaluó es este sistema; así funciona.

## 13 · propuesta · La propuesta · 1:30
MENSAJE: «Todas las etapas parten de la misma HU, y cada resultado se comprueba ejecutándolo.»
RESALTA: Recorre el flujo con el dedo: HU, especificación, casos, arquitectura aprobada, paquetes, código y PR, compuertas, revisión con contexto, CI en verde y fusión, despliegue, pruebas de humo.
RESALTA: Contexto común: la HU, sus criterios, sus casos y la arquitectura llegan al código, a la revisión y a las pruebas de humo.
RESALTA: Lo azul son comprobaciones que no dependen del modelo: compilación, pruebas unitarias, CI y ejecución contra un ambiente real.
OJO: Una persona conserva las decisiones de criterio: aprobar la arquitectura y confirmar los supuestos.
PASA: «Ese flujo lo ejecutan diez skills encadenadas.»
VOZ: Diapositiva trece, la propuesta. Un minuto y medio; es de las importantes. Tu mensaje: todas las etapas parten de la misma historia de usuario, y cada resultado se comprueba ejecutándolo. Recorre el flujo con el dedo, en orden: historia, especificación, casos de prueba, arquitectura aprobada, paquetes, código y Pull Request, compuertas, revisión con contexto, integración continua en verde y fusión, despliegue y pruebas de humo. Luego explica la idea del contexto común: la historia, sus criterios, sus casos y la arquitectura llegan al código, a la revisión y a las pruebas de humo. Y explica lo azul: son comprobaciones que no dependen del modelo, como compilar, las pruebas unitarias, la integración continua y la ejecución contra un ambiente real. Deja claro que una persona conserva las decisiones de criterio: aprobar la arquitectura y confirmar los supuestos. Para pasar: ese flujo lo ejecutan diez skills encadenadas.

## 14 · skills · Loom por dentro · 1:30
MENSAJE: «Diez skills encadenadas; la salida de una es el contexto de la siguiente.»
RESALTA: Las que analizan devuelven salida estructurada; las que escriben código trabajan como agentes sobre una copia del repositorio.
RESALTA: Señala la 7, revisión con contexto: es la que se mide en el experimento de control.
RESALTA: La 3, diagnóstico de lo que ya existe, está implementada pero no se ejercitó: los dos proyectos partieron de cero.
OJO: Si preguntan qué es una skill: instrucciones empaquetadas que el modelo sigue para una tarea (glosario, diapositiva 37).
PASA: «Las skills viven dentro de una aplicación web.»
VOZ: Diapositiva catorce, Loom por dentro. Un minuto y medio. Tu mensaje: diez skills encadenadas; la salida de una es el contexto de la siguiente. Explica que hay dos tipos: las que analizan devuelven salida estructurada, y las que escriben código trabajan como agentes sobre una copia del repositorio. Luego señala dos números. La siete, la revisión con contexto, porque es la que se mide en el experimento de control. Y la tres, el diagnóstico de lo que ya existe: está implementada, pero no se ejercitó, porque los dos proyectos partieron de cero. Dilo tú antes de que te lo pregunten. Si alguien pregunta qué es una skill: instrucciones empaquetadas que el modelo sigue para una tarea. Para pasar: las skills viven dentro de una aplicación web.

## 15 · plataforma · La plataforma · 1:00, recortable
MENSAJE: «Una aplicación web lleva cada HU por cuatro fases: requerimientos, diseño, desarrollo e implementación.»
RESALTA: En la captura: las tres HUs de E1c con 14, 14 y 16 casos de prueba.
RESALTA: Proveedor intercambiable por configuración: Claude por API, Gemini por API o el CLI de Claude. Las skills no saben cuál está activo.
RESALTA: Más de noventa ADRs documentan las decisiones (anexo A).
OJO: El stack de Loom (FastAPI y MongoDB, Angular con PrimeNG, GitHub y Google Cloud Run) dilo rápido; no es el punto.
PASA: «Veámoslo funcionando en una corrida real, en dos minutos y medio.»
VOZ: Diapositiva quince, la plataforma. Un minuto, recortable. Tu mensaje: una aplicación web lleva cada historia por cuatro fases: requerimientos, diseño, desarrollo e implementación. Muestra la captura: son las tres historias del primer proyecto, con catorce, catorce y dieciséis casos de prueba. Menciona rápido cómo está hecha: FastAPI y MongoDB, Angular con PrimeNG, GitHub y Google Cloud Run. Lo que sí vale la pena subrayar es el proveedor intercambiable: Claude por API, Gemini por API o el CLI de Claude, elegido en la configuración del proyecto; las skills no saben cuál está activo. Y que más de noventa registros de decisión de arquitectura documentan cómo se construyó. Para pasar: veámoslo funcionando en una corrida real, en dos minutos y medio.

## 16 · demo-video · Video de la demo · 3:00
MENSAJE: Deja que el video hable: tiene voz y subtítulos (2 min 31 s).
RESALTA: Primera flecha → reproduce el video; segunda flecha → avanza a la siguiente diapositiva.
RESALTA: Recorre E1c: lectura de HUs, especificación con supuestos, 44 casos, arquitectura aprobada, 12 paquetes, revisión con contexto, el paquete que falló y se corrigió, despliegue y pruebas de humo (36 de 44).
OJO: No hables encima del video. Respaldo: demo-loom-e1c.mp4 en la USB.
PASA: «Eso que vieron es la corrida E1c; ahora, los resultados del capítulo 5.»
VOZ: Diapositiva dieciséis, el video. Unos tres minutos. Aquí lo técnico importa: la primera flecha reproduce el video y la segunda avanza a la siguiente diapositiva. Mientras corre, no hables encima: tiene voz y subtítulos, y dura dos minutos treinta y un segundos. El video recorre la corrida E uno ce: la lectura de las historias, la especificación con supuestos, cuarenta y cuatro casos, la arquitectura aprobada, doce paquetes, la revisión con contexto, el paquete que falló y se corrigió, el despliegue y las pruebas de humo, treinta y seis de cuarenta y cuatro. Lleva el respaldo en la USB. Al terminar, una sola frase: eso que vieron es la corrida E uno ce; ahora, los resultados del capítulo cinco.

## 17 · resultados · Resultados: qué se ejecutó · 0:45
MENSAJE: «Tres pruebas ejecutadas; de ahí salen los resultados de cada pregunta.»
RESALTA: Qué se ejecutó (5.1): E1c y E3c, ciclos completos con el CLI de Claude, y el experimento C sobre los 29 PRs.
RESALTA: Qué no: E1 a E4 por API, configurados pero sin ejecutar por saldo y facturación; por eso PI4 queda sin respuesta.
RESALTA: El orden (5.2): las dos corridas, su comparación y luego PI1, PI2, PI5 y PI3.
OJO: Es el «punto de resultados» que pidió la directora: desde aquí explicas cada resultado.
PASA: «Primer proyecto: inventarios.»
VOZ: Diapositiva diecisiete. Aquí empieza el capítulo cinco, los resultados. Cuarenta y cinco segundos. Tu mensaje: tres pruebas ejecutadas, y de ahí salen los resultados de cada pregunta. A la izquierda, qué se ejecutó: las dos corridas completas, E uno ce y E tres ce, y el experimento ce sobre los veintinueve Pull Requests. Y qué no: los escenarios por API quedaron configurados, pero no se ejecutaron por saldo y facturación; por eso PI cuatro queda sin respuesta. A la derecha, anuncia el orden: las dos corridas, su comparación y luego PI uno, PI dos, PI cinco y PI tres. Para pasar: primer proyecto, inventarios.

## 18 · e1c · Primer proyecto: E1c, inventarios · 2:00
MENSAJE: «El ciclo completo, de tres HUs a la aplicación desplegada y probada.»
RESALTA: Las cuatro cifras grandes: 44 casos, 12 paquetes fusionados, 36 de 44 pruebas de humo aprobadas, 16.67 USD nocionales por 128 llamadas.
RESALTA: En la tabla: generar el código se llevó 70.7 de los 113 minutos.
RESALTA: El límite, sin que te lo pregunten: 2 casos fallaron (bitácora de auditoría) y hubo tres pasos fuera de Loom: fusionar el PR de despliegue, recrear la base de datos y sembrar cuentas.
OJO: Es costo nocional: lo que habría costado por API. Se usó una suscripción del CLI. No digas «costó 16.67 dólares» a secas.
PASA: «¿Funciona igual en otro dominio y otro stack?»
VOZ: Diapositiva dieciocho, el primer proyecto, inventarios. Dos minutos. Con esta empiezan las cifras, y la regla es: primero lo que salió bien, y luego, sin que te lo pregunten, el límite. Tu mensaje: el ciclo completo, de tres historias a la aplicación desplegada y probada. Lee las cuatro cifras grandes: cuarenta y cuatro casos de prueba, doce paquetes fusionados, treinta y seis de cuarenta y cuatro pruebas de humo aprobadas, y dieciséis dólares con sesenta y siete centavos de costo nocional, por ciento veintiocho llamadas. En la tabla, señala que generar el código se llevó setenta punto siete de los ciento trece minutos. Luego el límite: dos casos fallaron, los de la bitácora de auditoría, y hubo tres pasos fuera de Loom: fusionar el Pull Request de despliegue, recrear la base de datos y sembrar cuentas. Cuidado: es costo nocional, lo que habría costado por API; se usó una suscripción. Para pasar: ¿funciona igual en otro dominio y otro stack?

## 19 · e3c · Segundo proyecto: E3c, agenda de taller · 2:00
MENSAJE: «Otro dominio y otro stack, sin cambiar ninguna skill.»
RESALTA: 101 casos, 17 paquetes fusionados, 68 de 101 aprobados, 532 llamadas, 120.99 USD nocionales.
RESALTA: Stack generado: Node con NestJS y Prisma, React con Vite. Lo propuso la skill de arquitectura.
RESALTA: Revisión: en la primera ronda, 10 paquetes con observaciones (59, de ellas 10 mayores).
RESALTA: El límite: el despliegue automático falló cuatro veces; salió al tercer lanzamiento manual.
OJO: Si preguntan por qué costó más: sobre todo por el modelo (E3c corrió con Opus) y porque las pruebas de humo de la HU-001 se repitieron tres veces. La nube costó 69.92 pesos en todo el periodo.
PASA: «Puestas lado a lado…»
VOZ: Diapositiva diecinueve, el segundo proyecto, la agenda de taller. Dos minutos. Tu mensaje: otro dominio y otro stack, sin cambiar ninguna skill. Las cifras: ciento un casos, diecisiete paquetes fusionados, sesenta y ocho de ciento uno aprobados, y quinientas treinta y dos llamadas, con ciento veinte dólares con noventa y nueve centavos de costo nocional. El stack lo propuso la skill de arquitectura: Node con NestJS y Prisma, y React con Vite. En la primera ronda de revisión, diez paquetes tuvieron observaciones: cincuenta y nueve, diez de ellas mayores. El límite, dilo tú: el despliegue automático falló cuatro veces, y salió al tercer lanzamiento manual. Si te preguntan por qué costó más: sobre todo por el modelo, porque esta corrida usó Opus, y porque las pruebas de humo de la primera historia se repitieron tres veces. La nube costó poco: sesenta y nueve pesos con noventa y dos centavos en todo el periodo. Para pasar: puestas lado a lado.

## 20 · comparacion · Comparación de las dos corridas · 1:00, recortable
MENSAJE: «Las dos completaron el ciclo; ninguna desplegó al primer intento.»
RESALTA: Aprobados 82 % y 67 %; bloqueados 14 % y 24 %.
RESALTA: Tres rasgos que se repiten: lo que la revisión no ve aparece al ejecutar; el despliegue es la etapa más frágil; los bloqueados vienen de datos o cuentas que el ambiente no tenía.
OJO: Di antes de que pregunten: la comparación muestra la forma de cada corrida, no compara calidad, porque el modelo y la versión de la plataforma cambiaron entre ellas.
PASA: «Ahora, pregunta por pregunta. PI1: cobertura.»
VOZ: Diapositiva veinte, la comparación. Un minuto, recortable. Tu mensaje: las dos completaron el ciclo, y ninguna desplegó al primer intento. Señala las barras: aprobados, ochenta y dos y sesenta y siete por ciento; bloqueados, catorce y veinticuatro por ciento. Y di antes de que te pregunten que esta comparación muestra la forma de cada corrida, no compara calidad, porque entre una y otra cambiaron el modelo y la versión de la plataforma. Cierra con los tres rasgos que se repiten: lo que la revisión no ve aparece al ejecutar; el despliegue es la etapa más frágil; y los bloqueados vienen de datos o cuentas que el ambiente no tenía. Para pasar: ahora, pregunta por pregunta. PI uno, cobertura.

## 21 · pi1-cobertura · PI1: cobertura de los criterios de aceptación · 1:15
MENSAJE: «Todos los criterios tienen al menos un caso de prueba, pero el 70 % fue inferido por el sistema.»
RESALTA: 110 de 110 criterios con al menos un caso; 77 inferidos (70 %).
RESALTA: Trazabilidad: ningún caso hace referencia a un criterio inexistente.
RESALTA: Límite de la medición: la cobertura no equivale a verificación. De 145 casos, 104 aprobados, 11 fallidos y 30 bloqueados.
OJO: Nunca digas «cobertura del 100 %» a secas. Si preguntan «¿se evalúa contra sí mismo?»: es un riesgo declarado; Loom marca los supuestos y no avanza hasta que una persona los confirma.
PASA: «PI2 se respondió con un experimento de control.»
VOZ: Diapositiva veintiuno, PI uno, cobertura de los criterios de aceptación. Un minuto y cuarto. Tu mensaje: todos los criterios tienen al menos un caso de prueba, pero el setenta por ciento fue inferido por el sistema. Las cifras: ciento diez de ciento diez criterios con al menos un caso, y setenta y siete de ellos inferidos. La tarjeta de trazabilidad: ningún caso hace referencia a un criterio inexistente. La tarjeta del límite de la medición: la cobertura no equivale a verificación; de ciento cuarenta y cinco casos, ciento cuatro se aprobaron, once fallaron y treinta quedaron bloqueados. Nunca digas cobertura del cien por ciento a secas: di siempre que siete de cada diez criterios fueron inferidos. Y si te preguntan si Loom se evalúa contra sí mismo: es un riesgo declarado; Loom marca los supuestos y no avanza hasta que una persona los confirma. Para pasar: PI dos se respondió con un experimento de control.

## 22 · expc-diseno · PI2: diseño del experimento · 1:00, recortable
MENSAJE: «¿Revisa mejor el modelo cuando conoce la historia de usuario?»
RESALTA: 29 PRs, cada uno revisado dos veces con el mismo modelo (claude-sonnet-5): con HU, casos y arquitectura, y solo con el diff.
RESALTA: 177 observaciones: 85 con contexto y 92 solo con el diff.
RESALTA: Las calificó a ciegas un segundo modelo (claude-opus-5-5) con una rúbrica de cuatro categorías escrita antes.
OJO: Rigor que conviene mencionar: una primera ejecución con contexto se descartó porque tomó un paquete que ya traía las observaciones originales; se detectó antes de calificar.
PASA: «¿Qué salió?»
VOZ: Diapositiva veintidós, el diseño del experimento. Un minuto, recortable. La pregunta: ¿revisa mejor el modelo cuando conoce la historia de usuario? Explica el diseño en tres pasos. Uno: veintinueve Pull Requests, cada uno revisado dos veces con el mismo modelo; una vez con la historia, sus casos y la arquitectura, y otra solo con el diff. Dos: salieron ciento setenta y siete observaciones, ochenta y cinco con contexto y noventa y dos sin él. Tres: un segundo modelo las calificó a ciegas, con una rúbrica de cuatro categorías escrita antes. Menciona un detalle que da rigor: una primera ejecución con contexto se descartó porque tomó un paquete que ya traía las observaciones originales, y eso se detectó antes de calificar. Para pasar: ¿qué salió?

## 23 · expc-resultado · PI2: resultado · 2:00
MENSAJE: «El contexto no aumentó la relevancia: 32.9 % frente a 30.4 %, sin diferencia significativa.»
RESALTA: Wilcoxon p = 1.0. 28 relevantes en cada condición; la proporción sube con contexto solo porque esa condición hizo menos observaciones.
RESALTA: Pareado: mejor con contexto en 7 PRs, peor en 7, igual en 15.
RESALTA: Cerca de dos de cada tres observaciones fueron ruido o falsas, con contexto y sin él.
OJO: Es preliminar: calificó un modelo; falta una persona. No digas «la revisión con contexto es mejor».
PASA: «El resultado negativo también es un resultado: el contexto no sube la proporción de aciertos, pero sí cambia qué se encuentra.»
VOZ: Diapositiva veintitrés, el resultado de PI dos. Dos minutos, y aquí cuida el tono. Tu mensaje: el contexto no aumentó la relevancia: treinta y dos punto nueve por ciento frente a treinta punto cuatro, sin diferencia significativa; la prueba de Wilcoxon da p igual a uno. Hubo veintiocho observaciones relevantes en cada condición; la proporción sube con contexto solo porque esa condición hizo menos observaciones. En la comparación pareada, el contexto ganó en siete Pull Requests, perdió en siete y empató en quince. Y un dato que conviene decir tú: cerca de dos de cada tres observaciones fueron ruido o falsas, con contexto y sin él. Remarca que es preliminar: calificó un modelo y falta una persona. Para que no suene a fracaso, pasa así: el resultado negativo también es un resultado; el contexto no sube la proporción de aciertos, pero sí cambia qué se encuentra.

## 24 · expc-hallazgos · PI2: lo que sí cambió · 1:15
MENSAJE: «El contexto cambió qué encuentra la revisión.»
RESALTA: Solo con contexto se revisa contra criterios de aceptación: 13 observaciones, 6 relevantes. Sin contexto, 0.
RESALTA: 47 hallazgos relevantes distintos entre las dos revisiones; 19 de los 28 de cada una no aparecen en la otra.
RESALTA: Se complementan más de lo que se sustituyen.
OJO: Comenta tú la fila de seguridad: sin contexto encontró más problemas de seguridad relevantes, 12 frente a 5, aunque con más ruido. La tesis no explica la causa; si preguntan, dilo así.
PASA: «Y lo que ninguna revisión vio, apareció al ejecutar.»
VOZ: Diapositiva veinticuatro, lo que sí cambió. Un minuto y cuarto. Tu mensaje: el contexto cambió qué encuentra la revisión. Señala la primera fila de la tabla: solo con contexto se revisa contra los criterios de aceptación; trece observaciones, seis relevantes; sin contexto, cero. Luego las dos cifras grandes: hay cuarenta y siete hallazgos relevantes distintos entre las dos revisiones, y diecinueve de los veintiocho de cada una no aparecen en la otra. Se complementan más de lo que se sustituyen. Y comenta tú la fila de seguridad, no esperes a que la vean: sin contexto encontró más problemas de seguridad relevantes, doce frente a cinco, aunque con más ruido. La tesis no explica la causa; si preguntan, dilo así, y agrega que es otra razón para usar las dos revisiones juntas. Para pasar: y lo que ninguna revisión vio, apareció al ejecutar.

## 25 · pi5-ejecucion · PI5: lo que solo aparece al ejecutar · 1:30, no recortar
MENSAJE: «Este es el hallazgo más sólido: las comprobaciones por ejecución son indispensables.»
RESALTA: E1c: la bitácora de auditoría no apareció en ninguna de las 66 observaciones de sus 12 revisiones; la encontraron las pruebas de humo.
RESALTA: E3c: las pruebas de humo encontraron nueve omisiones, otra vez la auditoría entre ellas.
RESALTA: El CI detuvo dos paquetes en E3c; uno ya lo había aprobado la revisión.
OJO: Conéctala con la diapositiva 3: leer el código, aun con contexto, no sustituye ejecutarlo.
PASA: «Última pregunta: ¿generaliza?»
VOZ: Diapositiva veinticinco, lo que solo aparece al ejecutar. Un minuto y medio, y esta no se recorta nunca. Tu mensaje: es el hallazgo más sólido del trabajo; las comprobaciones por ejecución son indispensables. Recorre las tres tarjetas. En E uno ce, la bitácora de auditoría no apareció en ninguna de las sesenta y seis observaciones de sus doce revisiones; la encontraron las pruebas de humo. En E tres ce, las pruebas de humo encontraron nueve omisiones, otra vez la auditoría entre ellas. Y la integración continua detuvo dos paquetes; uno ya lo había aprobado la revisión. Cierra conectando con la diapositiva tres: leer el código, aun con contexto, no sustituye ejecutarlo. Dilo con convicción: es la idea que quieres que el jurado se lleve. Para pasar: última pregunta, ¿generaliza?

## 26 · pi3-generalizacion · PI3: generalización · 1:15
MENSAJE: «Las skills se usaron sin cambios; la plataforma tuvo que corregir supuestos heredados del primer proyecto.»
RESALTA: Estructura en la raíz del repositorio → falló el release → ADR-0086.
RESALTA: Base de datos en variables separadas y en JDBC → el backend no arrancó → ADR-0087.
RESALTA: Rol igual al nombre de una cuenta → 33 de 35 casos bloqueados en una HU → ADR-0088.
RESALTA: La compuerta que localiza el proyecto de cada capa → sigue abierto.
OJO: Es una respuesta parcial. Conclusión: las pruebas y la infraestructura deben adaptarse a la estructura del código generado.
PASA: «Las respuestas a las cinco preguntas se resumen en la siguiente tabla.»
VOZ: Diapositiva veintiséis, PI tres, generalización. Un minuto y cuarto. Tu mensaje: las skills se usaron sin cambios, pero la plataforma tuvo que corregir supuestos heredados del primer proyecto. Recorre la tabla fila por fila. Suponer el backend y el frontend en la raíz del repositorio hizo fallar el release, y se corrigió con el ADR ochenta y seis. La base de datos en variables separadas impidió arrancar el backend: ADR ochenta y siete. El rol del caso igual al nombre de una cuenta bloqueó treinta y tres de treinta y cinco casos de una historia: ADR ochenta y ocho. Y la compuerta que localiza cada capa sigue abierta. Por eso es una respuesta parcial. La conclusión: las pruebas y la infraestructura deben adaptarse a la estructura del código que se genera. Para pasar: las respuestas a las cinco preguntas se resumen en la siguiente tabla.

## 27 · respuestas · Respuestas a las preguntas · 1:45, no recortar
MENSAJE: «El sistema se implementó y completó el ciclo de punta a punta en dos proyectos; las comprobaciones por ejecución son indispensables.»
RESALTA: Recorre la tabla con una línea por pregunta: lo que se comprobó y lo que queda por medir.
RESALTA: Grado de respuesta, con las palabras de la tesis (6.1.1): PI1, PI3 y PI5 parciales; PI2 preliminar; PI4 sin respuesta.
OJO: Los objetivos van en la siguiente diapositiva; aquí basta con las cinco respuestas.
PASA: «Las preguntas se responden con evidencia; los objetivos, con lo que se construyó.»
VOZ: Diapositiva veintisiete, las respuestas. Aquí empieza el capítulo seis, las conclusiones. Un minuto cuarenta y cinco, y no se recorta. Tu mensaje: el sistema se implementó y completó el ciclo de punta a punta en dos proyectos, y las comprobaciones por ejecución son indispensables. Recorre la tabla con una línea por pregunta. PI uno: ciento diez de ciento diez criterios con caso, pero el setenta por ciento inferidos. PI dos: el contexto cambia el tipo de hallazgo; la relevancia salió igual, según un modelo. PI tres: ciclo completo en otro dominio sin cambiar ninguna skill, aunque cambió la plataforma. PI cuatro: el proveedor se cambia por configuración, pero falta comparar calidad y costo. PI cinco: defectos que solo aparecieron al ejecutar, en los dos proyectos. Si te preguntan por el grado de respuesta, usa las palabras de la tesis: PI uno, tres y cinco, parciales; PI dos, preliminar; PI cuatro, sin respuesta. Para pasar: las preguntas se responden con evidencia; los objetivos, con lo que se construyó.

## 28 · objetivos · Cumplimiento de los objetivos · 1:00
MENSAJE: «Ocho de once cumplidos; tres en parte, y la tesis los declara así.»
RESALTA: Ocho, contando el 9, que pedía solo el diseño de la indexación de varios repositorios.
RESALTA: En parte: el 1 (Jira y Markdown, no GitHub como fuente), el 10 (dos dominios, pero ambos nuevos y de Jira) y el 11 (métricas por skill y por paquete, no por HU).
RESALTA: Alcance ampliado: despliegue a Google Cloud, release automático, compuertas antes del PR, corrección con el registro del CI y decisiones sobre supuestos.
OJO: El alcance ampliado salió de una necesidad: sin desplegar no hay ambiente para las pruebas de humo del objetivo 7.
PASA: «¿Qué le recomendaría a quien quiera hacer algo semejante?»
VOZ: Diapositiva veintiocho, los objetivos. Un minuto. Tu mensaje: ocho de once cumplidos, tres en parte, y la tesis los declara así. Ocho, contando el nueve, que pedía solo diseñar la indexación de varios repositorios. Los tres en parte, uno por uno. El uno, porque las historias se leen de Jira y de Markdown, pero no de GitHub. El diez, porque los dos proyectos son de dominios distintos, pero ambos nuevos y de Jira. Y el once, porque las métricas están por skill y por paquete, no agregadas por historia. Luego señala el alcance ampliado, con el despliegue a Google Cloud y el release automático, y explica que salió de una necesidad: sin desplegar no hay ambiente para las pruebas de humo. Para pasar: ¿qué le recomendaría a quien quiera hacer algo semejante?

## 29 · recomendaciones · Recomendaciones · 0:45
MENSAJE: «Lo que dejan las corridas para quien adopte un enfoque semejante.»
RESALTA: Compilar y probar antes del PR: una compuerta local y barata detiene lo que llegaría roto.
RESALTA: Filtrar las observaciones antes de corregir: dos de cada tres fueron ruido o falsas.
RESALTA: Separar criterios explícitos e inferidos: siete de cada diez los escribió el sistema.
RESALTA: Sembrar cuentas y datos antes de probar: casi todos los bloqueados dependían de eso.
OJO: Si sobra tiempo, las otras de 6.2: no fusionar con el CI distinto de verde, congelar modelo y plataforma antes de medir, prever el límite de uso del proveedor, declarar las intervenciones.
PASA: «Y lo que queda por hacer.»
VOZ: Diapositiva veintinueve, recomendaciones. Cuarenta y cinco segundos. Tu mensaje: lo que dejan las corridas para quien adopte un enfoque semejante. Son cuatro, y cada una viene de un dato que ya mostraste. Compilar y probar antes del Pull Request, porque una compuerta local y barata detiene lo que llegaría roto. Filtrar las observaciones antes de corregir, porque dos de cada tres fueron ruido o falsas. Separar criterios explícitos e inferidos, porque siete de cada diez los escribió el sistema. Y sembrar cuentas y datos antes de probar, porque casi todos los bloqueados dependían de eso. Si te sobra tiempo, agrega las otras de la tesis: no fusionar con la integración continua distinta de verde, congelar el modelo y la plataforma antes de medir, prever el límite de uso del proveedor y declarar las intervenciones. Para pasar: y lo que queda por hacer.

## 30 · trabajo-futuro · Trabajo futuro · 0:45
MENSAJE: «La herramienta funciona, las mediciones están definidas y las corridas faltantes ya están configuradas.»
RESALTA: Calificación por una persona de las 177 observaciones y de la suficiencia de los casos.
RESALTA: Claude frente a Gemini por API, con el modelo fijado, para responder PI4.
RESALTA: Un proyecto con código previo, para ejercitar el diagnóstico de avance.
RESALTA: Una compuerta que encuentre el proyecto de cada capa aunque no esté en la raíz.
OJO: Cada tarjeta cierra un pendiente que ya declaraste; dilo así.
PASA: «Estas son las fuentes en que se apoya el trabajo.»
VOZ: Diapositiva treinta, trabajo futuro. Cuarenta y cinco segundos. Tu mensaje: la herramienta funciona, las mediciones están definidas y las corridas faltantes ya están configuradas. Las cuatro tarjetas: que una persona califique a ciegas las ciento setenta y siete observaciones; repetir las corridas con Claude y con Gemini por API, con el modelo fijado, para responder PI cuatro; probar sobre un proyecto con código previo, para ejercitar el diagnóstico de avance; y que la compuerta encuentre el proyecto de cada capa aunque no esté en la raíz. Fíjate que cada tarjeta cierra un pendiente que ya declaraste; dilo así, y el jurado verá que todo cuadra. Para pasar: estas son las fuentes en que se apoya el trabajo.

## 31 · referencias-1 · Referencias: planteamiento y estado del arte · 0:15
MENSAJE: «Estas son las fuentes principales; la lista completa, con 61 referencias en formato IEEE, está en la tesis.»
RESALTA: No las leas. Esta sostiene el planteamiento y el estado del arte: SWE-bench, EvalPlus, Bacchelli y Bird, y los trabajos de la tabla comparativa.
RESALTA: Los números son los de la tesis, los mismos que aparecen entre corchetes en las diapositivas 7 y 9.
OJO: Si preguntan por qué solo 28: son las que sostienen lo que se presenta, y todas se verificaron contra la fuente.
PASA: Avanza a la siguiente sin comentar.
VOZ: Diapositivas treinta y uno y treinta y dos, las referencias. Medio minuto entre las dos. No las leas. Di una frase: estas son las fuentes principales; la lista completa, con sesenta y una referencias en formato IEEE, está en la tesis. La treinta y uno sostiene el planteamiento y el estado del arte. Los números son los mismos de la tesis y los que aparecen entre corchetes en la justificación y en el marco teórico.

## 32 · referencias-2 · Referencias: marco teórico y metodología · 0:15
MENSAJE: Las fuentes del marco teórico y de la metodología.
RESALTA: Ciencia del diseño (Hevner), estudio de caso y experimento (Runeson y Höst; Wohlin), análisis estadístico (Wilcoxon; Arcuri y Briand; Kerby) y un modelo como evaluador (Zheng).
OJO: Si preguntan por la prueba estadística, la fuente es Wilcoxon (40) con las pautas de Arcuri y Briand (39).
PASA: «Para cerrar.»
VOZ: La treinta y dos tiene las del marco teórico y la metodología: la ciencia del diseño, las pautas para estudios de caso y experimentos, y las del análisis estadístico del experimento ce, empezando por la prueba de Wilcoxon. Si te preguntan por la prueba estadística, esa es la fuente. Para pasar: para cerrar.

## 33 · cierre · Cierre · 0:30
MENSAJE: «Una historia de usuario como contexto común, y cada resultado comprobado ejecutándolo.»
RESALTA: Agradece a los tres sinodales por nombre: M.S.C. Mariana Ortiz García, Dr. Jaime Iván López Veyna y M.S.C. Andrés Salas Núñez.
RESALTA: Si sobra tiempo, ofrece la demo en vivo antes de las preguntas.
OJO: Luego, silencio: deja que el jurado empiece.
PASA: Preguntas del jurado.
VOZ: Diapositiva treinta y tres, el cierre. Treinta segundos. Di la frase que resume todo: una historia de usuario como contexto común, y cada resultado comprobado ejecutándolo. Agradece a los tres sinodales por su nombre: la maestra Mariana Ortiz García, el doctor Jaime Iván López Veyna y el maestro Andrés Salas Núñez. Si sobra tiempo, ofrece la demo en vivo antes de las preguntas. Y luego, silencio: deja que el jurado empiece. No llenes ese silencio; es normal que tarden unos segundos.

## 34 · esfuerzo-humano · Estimación de esfuerzo humano · respaldo
MENSAJE: «Aun en el escenario más favorable a la persona, son semanas de trabajo experto contra horas de proceso más la supervisión.»
RESALTA: Dilo primero: es posterior a la tesis, no parte de ella.
RESALTA: COCOMO II.2000 sobre las líneas reales de producción. E1c: 287 h de experto (7 semanas) contra 1.9 h de proceso. E3c: 605 h (15 semanas) contra 4.7 h.
RESALTA: Salvedades de memoria: COCOMO da cifras altas en aplicaciones pequeñas; el código de IA puede ser más extenso; el de Loom también tuvo omisiones (2 y 9 casos fallidos).
OJO: Las horas de supervisión no se midieron. Nunca digas «N veces más rápido».
PASA: Vuelve al cierre o a la pregunta del jurado.
VOZ: Diapositiva treinta y cuatro, la estimación de esfuerzo. Es de respaldo, después del cierre: solo la abres si el jurado pregunta cuánto esfuerzo humano representa esto. Lo primero que dices: esto es posterior a la tesis, no parte de ella. Tu mensaje: aun en el escenario más favorable a la persona, son semanas de trabajo experto contra horas de proceso, más la supervisión. Usa la columna del equipo experto. En el primer proyecto, doscientas ochenta y siete horas, siete semanas, contra uno punto nueve horas de proceso. En el segundo, seiscientas cinco horas, quince semanas, contra cuatro punto siete. El método es COCOMO dos punto dos mil, sobre las líneas reales de código de producción. Y estas salvedades tienes que poder decirlas de memoria: las horas de supervisión no se midieron, por eso nunca dices tantas veces más rápido; COCOMO tiende a dar cifras altas en aplicaciones pequeñas; el código de una IA puede ser más extenso; y el código de Loom también tuvo omisiones. Después, vuelve al cierre.

## 35 · preguntas-abiertas · Preguntas abiertas · respaldo
MENSAJE: «Son las preguntas que yo mismo me hago, y cómo las respondo hoy.»
RESALTA: Preséntala como honestidad intelectual.
RESALTA: Ámbar: límites que se cierran con más medición. Verde: preguntas con una respuesta favorable ya disponible.
RESALTA: Elige una o dos; por ejemplo, la calificación de un modelo por otro, la principal limitación de PI2.
OJO: Es de respaldo: ábrela cuando empiecen las preguntas; te sirve de apoyo.
PASA: Vuelve al cierre o a la pregunta del jurado.
VOZ: Diapositiva treinta y cinco, preguntas abiertas. Es de respaldo, después del cierre. Tu mensaje: estas son las preguntas abiertas del trabajo y su estado actual. Explica los colores: las ámbar son límites que se cierran con más medición; las verdes ya tienen una respuesta favorable. No las leas todas: elige una o dos, por ejemplo la calificación de un modelo por otro, que es la principal limitación de PI dos. Ábrela cuando empiecen las preguntas: te sirve de apoyo.

## 36 · glosario-1 · Glosario 1: preguntas, corridas y revisión · respaldo
MENSAJE: No se presenta: se abre solo si el jurado pregunta por un término.
RESALTA: Aquí están PI1 a PI5, E1c y E3c, HU, Pull Request, diff, CI, pruebas de humo y el segundo modelo.
OJO: Lee la definición corta de la pantalla y vuelve a tu respuesta.
PASA: Regresa a la diapositiva donde estabas.
VOZ: Diapositivas treinta y seis y treinta y siete, el glosario. No se presentan; son de respaldo, después del cierre. Solo las abres si el jurado pregunta por un término; las diapositivas ya no llevan notas al pie. Memoriza dónde está cada cosa. La treinta y seis tiene las preguntas, las corridas y la revisión: PI uno a PI cinco, las dos corridas, historia de usuario, Pull Request, diff, integración continua, pruebas de humo y el segundo modelo.

## 37 · glosario-2 · Glosario 2: conceptos, herramientas y métodos · respaldo
MENSAJE: Conceptos, herramientas y métodos, también de respaldo.
RESALTA: Aquí están skill, compuerta, ADR, release, stack, costo nocional, CLI, API, COCOMO II, nominal, Wilcoxon, Jira, Playwright, ITZ y Google Cloud Run.
OJO: Lee la definición corta de la pantalla y vuelve a tu respuesta.
PASA: Regresa a la diapositiva donde estabas.
VOZ: La treinta y siete tiene conceptos, herramientas y métodos: skill, compuerta, ADR, release, costo nocional, COCOMO, Wilcoxon, Jira, Playwright y Google Cloud Run. Si te piden explicar uno, lee la definición corta de la pantalla y vuelve a tu respuesta. Con esto termina el ensayo. Repite las diapositivas que te costaron más trabajo, hasta que puedas decir el mensaje de cada una sin mirar.
