# Discurso modelo de la defensa

Lo que se dice en cada diapositiva, en primera persona, tal como se diría frente al jurado. Lo genera
`generar_discurso.py` (voz, imagen de la diapositiva y tiempos por oración) y lo muestra `discurso.html`.
Formato: un bloque `## N · id · título · tiempo` por diapositiva, en el orden del deck; párrafos separados por una línea
en blanco. Un párrafo entre paréntesis es una acotación: se muestra, pero la voz no la dice.
Todas las cifras salen de la tesis o del deck; no agregar ninguna que no esté ahí.

## 1 · portada · Portada · 0:45
Buenos días. Maestra Mariana Ortiz García, directora de esta tesis; doctor Jaime Iván López Veyna, codirector; maestro Andrés Salas Núñez, revisor; maestro Luis Eduardo Torres Hernández, sinodal. Muchas gracias por estar aquí.

Mi nombre es Juan Carlos Soto García, y voy a presentar mi tesis de la Maestría en Sistemas Computacionales: «Sistema de skills de IA que orquesta el ciclo de desarrollo de una funcionalidad a partir de historias de usuario: de la especificación al Pull Request revisado».

En pocas palabras, voy a presentar Loom, una plataforma que toma una historia de usuario de un backlog y la lleva, con inteligencia artificial, hasta código revisado, desplegado y probado. La exposición dura unos cuarenta minutos e incluye un video corto de demostración.

## 2 · indice · Índice de la presentación · 0:30
La exposición sigue los seis capítulos de la tesis. Empiezo por el planteamiento del problema: las preguntas, los objetivos, la justificación y los alcances. Después vienen el marco teórico y el estado del arte.

En el capítulo cuatro explico la metodología y el sistema que construí, y ahí les muestro el video. Luego presento los resultados de las dos corridas y del experimento, y cierro con las conclusiones, las recomendaciones y el trabajo futuro.

## 3 · problema · El problema · 1:30
Empiezo por el problema. Hoy las herramientas de inteligencia artificial para desarrollo generan código, sugieren pruebas o comentan un cambio ya escrito, pero cada una trabaja por su lado. Quien desarrolla una funcionalidad completa tiene que pasar la intención de negocio de un asistente al siguiente, a mano.

Eso deja tres carencias, que son las tres tarjetas. La primera es la continuidad: cada etapa parte de cero, y nada garantiza que las pruebas, el diseño, el código y la revisión partan de la misma historia de usuario y de sus criterios de aceptación.

La segunda es el supuesto de proyecto nuevo. Muchas herramientas suponen que no hay código previo, cuando la mayor parte del trabajo ocurre sobre aplicaciones que ya existen, con sus propias convenciones y su propia arquitectura.

La tercera es la verificación. Un código puede parecer correcto y no serlo. En EvalPlus, al endurecer las pruebas, la tasa de aciertos de los modelos evaluados se reduce hasta en 28.9 %. Leer el código no sustituye ejecutarlo, y esa idea va a regresar cuando lleguemos a los resultados.

## 4 · pregunta · Pregunta de investigación · 1:00
De ese problema sale la pregunta general de investigación. Se las leo completa.

¿Cómo orquestar con IA el ciclo de desarrollo de una funcionalidad a partir de una historia de usuario, entregando como contexto la intención de negocio, de modo que el resultado sea verificable, revisable y generalizable a distintos proyectos y proveedores de IA?

Quiero subrayar tres palabras. Verificable, porque cada resultado se comprueba con compuertas de ejecución y con pruebas de humo. Revisable, porque la revisión recibe el contexto de la historia de usuario. Y generalizable, porque el flujo se probó en dos proyectos distintos y el proveedor de IA se puede cambiar.

## 5 · preguntas · Preguntas específicas · 1:00, recortable
La pregunta general se divide en cinco preguntas específicas: cuatro de medición y una exploratoria.

PI1 pregunta si los casos de prueba generados cubren los criterios de aceptación. PI2, si la revisión con la historia de usuario, sus casos y la arquitectura da observaciones más relevantes que la revisión con solo el diff. PI3, si el mismo flujo completa el ciclo en otro dominio cambiando la configuración y no las skills. PI4 compara proveedores de IA, Claude y Gemini. Y PI5, la exploratoria, busca los defectos que superan la revisión y la compilación y solo aparecen al ejecutar.

Cada una se responde más adelante con datos de las corridas. Les adelanto que PI4 queda como trabajo futuro.

## 6 · objetivo · Objetivo general · 1:00
El objetivo general fue diseñar e implementar un sistema de skills de IA que, a partir de una historia de usuario, orqueste todo el ciclo de desarrollo de una funcionalidad: casos de prueba, diagnóstico de avance, arquitectura, paquetes de trabajo, código, revisión, integración y validación funcional con pruebas de humo, de forma generalizable a distintos repositorios.

Está pensado para equipos pequeños y personas que desarrollan solas, que mantienen aplicaciones web con un backlog en una herramienta de seguimiento. Lo que aporta es una cadena de evidencia por cada historia: la especificación, los casos, los paquetes, el Pull Request con su revisión y el informe de las pruebas de humo.

El objetivo general se desglosa en once objetivos específicos; su cumplimiento lo presento al final.

## 7 · justificacion · Justificación · 1:15
¿Por qué vale la pena hacerlo? Primero, por el público. En un equipo pequeño, una misma persona aclara, prueba, programa, revisa y despliega.

Segundo, por el costo de no automatizar el ciclo. Sedano y sus colegas documentan los desperdicios de cada traspaso: esperas, conocimiento perdido y comunicación ineficaz. Y Bacchelli y Bird muestran que una revisión que no conoce lo pedido no puede comprobar si el cambio lo cumple.

Tercero, la utilidad práctica, que son dos rasgos. Trazabilidad, porque cada historia deja una cadena de evidencia verificable. Y control, porque las compuertas de ejecución no dejan avanzar sobre código que no compila o no pasa sus pruebas.

Cuarto, el aporte académico: un marco reproducible, con su herramienta, que mide si la historia, sus casos y la arquitectura mejoran la revisión frente a solo el diff.

Abajo está un antecedente: según Peng y sus colegas, con un asistente, una tarea acotada se completó 55.8 % más rápido. Hay que decirlo con cuidado: es una sola tarea, no el ciclo completo, que es lo que aborda esta tesis.

## 8 · alcances · Alcances y limitaciones · 1:00
Ahora, qué cubre Loom y qué no. El alcance son aplicaciones web, de los requerimientos al despliegue: historias desde Jira o Markdown, código por paquete de trabajo, Pull Requests revisados y corregidos, pruebas de humo con Playwright, despliegue en Google Cloud y una plataforma web que muestra el avance.

Queda fuera sustituir la revisión humana, optimizar para un lenguaje o un framework en particular, los proyectos que no son web y otras fuentes de historias. La indexación de varios repositorios se dejó solo como diseño.

Y quiero decir las limitaciones desde ahora. Los Pull Requests, el CI y el despliegue funcionan solo sobre GitHub. La validación se hizo en dos proyectos propios, nuevos y con Jira. Hay dependencia de servicios externos. No hubo comparación entre proveedores, y la relevancia de la revisión la calificó un modelo, así que la respuesta a PI2 es preliminar.

## 9 · marco-teorico · Marco teórico · 1:15, recortable
El capítulo dos reúne los conceptos en los que se apoya Loom. No voy a leer la tabla; la recorro en tres bloques.

El primero es la inteligencia artificial: los modelos de lenguaje, que son el motor de cada skill; los agentes, que alternan razonamiento y acción, es decir, leen, escriben y ejecutan; y la generación de código, que se evalúa ejecutando pruebas, porque el código que parece correcto puede fallar.

El segundo bloque es la ingeniería de requisitos: las historias de usuario con sus criterios de aceptación, que son la entrada del flujo, y el desarrollo dirigido por especificaciones, donde la especificación es la fuente de verdad. Loom escribe una por cada historia.

El tercero es la calidad: las pruebas de software, la revisión de código, la integración y entrega continuas, los registros de decisión de arquitectura y la evaluación experimental, que es la base de las corridas y del experimento.

Lo que une todo es que Loom combina prácticas conocidas en un solo flujo, con la historia de usuario como contexto común.

## 10 · estado-arte · Estado del arte · 1:30
En el capítulo tres revisé los trabajos relacionados. La tabla resume la tabla 3.1 de la tesis. Antes de llenarla fijé cuatro rasgos: partir de una historia de usuario, revisar con la historia y la arquitectura, validar en un ambiente y llegar hasta el despliegue.

SWE-bench, SWE-agent y Agentless parten de un issue, no de una historia. MetaGPT y ChatDev parten de una idea de producto. El agente en la nube de Copilot y Claude Code parten de una tarea o de una instrucción. Los revisores industriales parten de un Pull Request ya escrito. Cuando una celda dice «No descrito», significa que la fuente no lo afirma.

Lo más cercano son dos trabajos. SGCR ancla la revisión en especificaciones, pero escritas por personas y con reglas. Y Ferreira y sus colegas generan guiones de aceptación en Cypress desde historias de usuario, sin llegar al despliegue.

La conclusión está en la última fila: cada línea automatiza bien un tramo, y Loom es el único de la tabla que combina los cuatro rasgos, de la historia de usuario hasta el despliegue en Cloud Run.

## 11 · enfoque · Enfoque de la investigación · 1:00
Paso al capítulo cuatro, la metodología. El enfoque es la ciencia del diseño, siguiendo a Hevner y sus colegas: se construye un artefacto para un problema real y se evalúa su utilidad. El ciclo es el de la figura: el problema real, construir Loom, evaluarlo en corridas reales y contrastarlo con las cinco preguntas.

Por eso no hay hipótesis. Una versión anterior tenía tres, pero repetían tres de las preguntas y no podían comprobarse con la evidencia disponible; además, la guía del ITZ marca las hipótesis y las variables como «si es pertinente».

Cada pregunta se responde con las mediciones de dos corridas completas, y la revisión, con un experimento de control y la prueba de Wilcoxon a un nivel de 0.05. Lo que entrega la tesis es el artefacto funcionando, más la evidencia medida de qué tan bien resuelve el problema y dónde todavía no.

## 12 · metodologia · Diseño de la investigación · 1:00
Este es el diseño de la investigación: dos corridas completas y un experimento. La corrida E1c fue sobre el proyecto P1, un control de inventarios con su backlog en Jira, el 21 de septiembre de 2026. La corrida E3c fue sobre el proyecto P2, la agenda de un taller mecánico, el 26 y 27 de septiembre. Y en el experimento C tomé los 29 Pull Requests de las dos corridas y revisé cada uno dos veces: con contexto y solo con el diff.

La muestra fueron las tres primeras historias del sprint, en el orden de prioridad del tablero. Los dominios y los stacks son distintos: Java con Spring Boot y Angular en uno, Node con NestJS y React en el otro. La evidencia de cada corrida es la exportación de la base de datos, un repositorio de control, capturas y registros.

Las corridas por API con Claude y con Gemini quedaron configuradas, pero no se ejecutaron por saldo y facturación. Por eso PI4 queda pendiente.

## 13 · propuesta · La propuesta · 1:30
Esta es la idea que organiza a Loom: todas las etapas parten de la misma historia de usuario, y cada resultado se comprueba ejecutándolo.

El flujo es el de la figura. La historia de usuario se convierte en una especificación; de ahí salen los casos de prueba y una arquitectura que una persona aprueba. La arquitectura se divide en paquetes de trabajo. Cada paquete produce código y un Pull Request, pasa por las compuertas de ejecución, por la revisión con contexto y por el CI en verde antes de fusionarse. Al final vienen el despliegue y las pruebas de humo.

Hay dos ideas. La primera es el contexto común: la historia, sus criterios de aceptación, sus casos de prueba y la arquitectura aprobada llegan al código, a la revisión y a las pruebas de humo. La segunda es que la comprobación no depende del modelo: compilación, pruebas unitarias, integración continua y ejecución contra un ambiente real.

Una persona conserva las decisiones de criterio: aprobar la arquitectura y confirmar los supuestos de cada historia.

## 14 · skills · Loom por dentro · 1:30
Por dentro, Loom son diez skills encadenadas, y la salida de una es el contexto de la siguiente.

La uno especifica la historia desde Jira o Markdown. La dos genera los casos de prueba, cada uno con su criterio de origen. La tres diagnostica lo que ya existe en el repositorio. La cuatro propone la arquitectura, que una persona aprueba. La cinco la divide en paquetes de trabajo. La seis genera el código en una rama, con su Pull Request.

La siete revisa con la historia, los casos y la arquitectura; es la que se mide en el experimento de control. La ocho ejecuta las pruebas de humo con Playwright y guarda la evidencia. La nueve convierte un caso fallido en un paquete de corrección. Y la diez hace el release a Google Cloud.

Las skills que analizan devuelven salida estructurada; las que escriben código trabajan como agentes sobre una copia del repositorio.

## 15 · plataforma · La plataforma · 1:00, recortable
Las skills viven en una aplicación web que lleva cada historia por cuatro fases: requerimientos, diseño, desarrollo e implementación. Está construida con FastAPI y MongoDB, y con Angular y PrimeNG, sobre GitHub y Google Cloud Run.

El proveedor de IA es intercambiable: Claude por API, Gemini por API o el CLI de Claude, sin tocar las skills; se elige en la configuración del proyecto. Y las decisiones de diseño quedaron documentadas en más de noventa registros de decisión de arquitectura.

La captura es de la corrida E1c: se ven las tres historias del primer piloto, cada una con sus supuestos, sus 14, 14 y 16 casos de prueba y sus paquetes.

## 16 · demo-video · Video de la demo · 3:00
Ahora les muestro esa corrida funcionando, en un video de dos minutos y medio. Van a ver la lectura de las historias, la especificación con sus supuestos, los casos de prueba, la arquitectura aprobada, los paquetes, la revisión con contexto, un paquete que falló y se corrigió, y al final el despliegue y las pruebas de humo.

(Da clic para iniciar el video. Corre dos minutos y medio, con voz y subtítulos. Cuando termine, sigue.)

Eso que vieron es la corrida E1c. Ahora, los resultados del capítulo cinco.

## 17 · resultados · Resultados: qué se ejecutó · 0:45
El capítulo cinco empieza por lo que se ejecutó. Fueron tres pruebas: la corrida E1c, completa, en el proyecto de inventarios; la corrida E3c, completa, en la agenda de taller; y el experimento C con los 29 Pull Requests. Las dos corridas se hicieron con el CLI de Claude. Los escenarios por API, de E1 a E4, quedaron configurados pero no se ejecutaron, por saldo y facturación.

Presento los resultados en este orden: las dos corridas, su comparación y después los resultados por pregunta, PI1, PI2, PI5 y PI3.

## 18 · e1c · Primer proyecto: E1c, inventarios · 2:00
Primer proyecto, E1c, el control de inventarios. Loom recorrió el ciclo completo, de tres historias a la aplicación desplegada y probada, con un stack de Java con Spring Boot y Angular.

Arriba están las cifras principales. Generó 44 casos de prueba. Fusionó 12 paquetes, cada uno con su Pull Request. En las pruebas de humo se aprobaron 36 de 44 casos; 2 fallaron y 6 quedaron bloqueados. Y el costo nocional del modelo fue de 16.67 dólares por 128 llamadas. Digo nocional porque es lo que habría costado por API; la corrida usó una suscripción.

La tabla muestra el tiempo por etapa. Especificar, generar los casos, la arquitectura y los paquetes tomó 7.3 minutos. Generar el código de los 12 paquetes, 70.7 minutos. Revisar y corregir, 12.8 minutos, con 12 revisiones y una corrección. Y desplegar y probar, 22.2 minutos.

Lo que salió bien: el ciclo se completó, con los 12 paquetes fusionados, la aplicación desplegada y 36 de 44 casos aprobados. Lo que no: 2 casos fallaron, los de la bitácora de auditoría, y hubo pasos fuera de Loom: fusionar el Pull Request de despliegue, recrear la base de datos y sembrar las cuentas de prueba. Ninguna intervención consistió en editar el código generado.

## 19 · e3c · Segundo proyecto: E3c, agenda de taller · 2:00
El segundo proyecto, E3c, es la agenda de un taller mecánico: otro dominio y otro stack, Node con NestJS y Prisma, y React con Vite. Y lo importante: no se cambió ninguna skill.

Aquí el volumen fue mayor. Se generaron 101 casos de prueba y se fusionaron 17 paquetes con su Pull Request. En las pruebas de humo se aprobaron 68 de 101; 9 fallaron y 24 quedaron bloqueados. Hubo 532 llamadas al modelo, con un costo nocional de 120.99 dólares.

El costo es mayor sobre todo por el modelo: esta corrida usó Opus 5.5, y las pruebas de humo de una historia se repitieron tres veces. La infraestructura en la nube, en cambio, costó poco: 69.92 pesos del 1 de septiembre al 3 de octubre.

Hubo 17 revisiones; en la primera ronda, 10 paquetes tuvieron observaciones, 59 en total, 10 de ellas mayores. El despliegue fue correcto al tercer lanzamiento manual, después de cuatro automáticos fallidos.

En resumen, el mismo flujo funcionó en otro dominio y otro stack, con 17 paquetes fusionados. Lo que falló: el despliegue automático, cuatro veces, y 33 de los 101 casos no se aprobaron.

## 20 · comparacion · Comparación de las dos corridas · 1:00, recortable
Si pongo las dos corridas lado a lado, las dos completaron el ciclo y ninguna desplegó al primer intento. En la gráfica, los aprobados fueron 82 % en E1c y 67 % en E3c; los fallidos, 5 % y 9 %; y los bloqueados subieron de 14 % a 24 %.

En la tabla, la primera revisión dio 66 observaciones en E1c, 2 bloqueantes y 24 mayores, y 59 en E3c, 10 mayores. El CI quedó en rojo en un paquete en la primera y en dos en la segunda. Y para desplegar hicieron falta 2 lanzamientos manuales y 1 automático fallido en la primera, y 3 manuales y 4 automáticos fallidos en la segunda.

Esta comparación sirve para ver la forma de cada corrida, no para comparar calidad, porque entre una y otra cambiaron el modelo y la versión de la plataforma.

## 21 · pi1-cobertura · PI1: cobertura · 1:15
Ahora, los resultados por pregunta. PI1 es la cobertura de los criterios de aceptación. Los 110 criterios de las seis historias tienen al menos un caso de prueba. Pero hay un matiz importante: el 70 %, 77 de 110, los infirió la skill; no venían en la fuente.

Lo que este resultado sí dice es que ninguno de los 145 casos apunta a un criterio que no exista, y que la referencia reproduce el texto del criterio de forma exacta. Lo que no dice es que cubrir un criterio sea verificarlo: de esos 145 casos, 104 se aprobaron, 11 fallaron y 30 quedaron bloqueados.

La respuesta, entonces, es cobertura completa, pero sobre criterios en su mayoría inferidos. Por eso recomiendo que los criterios inferidos pasen por una persona.

## 22 · expc-diseno · PI2: diseño del experimento · 1:00, recortable
PI2 es la pregunta central sobre la revisión: ¿revisa mejor el modelo cuando conoce la historia de usuario? Para responderla diseñé un experimento de control.

Tomé los 29 Pull Requests de E1c y E3c y los revisé de nuevo con el mismo modelo, dos veces: una con la historia, sus casos y la arquitectura, y otra solo con el diff. Salieron 177 observaciones: 85 con contexto y 92 solo con el diff.

Después, un segundo modelo las calificó a ciegas, sin saber de qué condición venía cada una, con cuatro categorías: relevante y correcta, relevante mal sustentada, ruido o falsa. El revisor fue claude-sonnet-5, fijo en las dos condiciones, y el calificador, claude-opus-5-5.

## 23 · expc-resultado · PI2: resultado · 2:00
Y este es el resultado: el contexto no aumentó la relevancia. Con contexto, el 32.9 % de las observaciones fueron relevantes; solo con el diff, el 30.4 %. La prueba de Wilcoxon da p igual a 1.0: no hay diferencia significativa.

Las barras lo desglosan. Relevantes y correctas: 28.2 % con contexto y 22.8 % sin él. Relevantes pero mal sustentadas: 4.7 % y 7.6 %. Ruido: 52.9 % y 57.6 %. Y falsas: 14.1 % y 12 %.

Dos datos más. Hubo exactamente 28 observaciones relevantes en cada condición; la proporción es un poco mayor con contexto solo porque esa condición hizo menos observaciones. Y cerca de dos de cada tres observaciones fueron ruido o falsas, con contexto y sin él. Pull Request por Pull Request, el contexto dio más relevantes en 7, menos en 7 e iguales en 15.

Este resultado es preliminar: lo calificó un segundo modelo, y falta la calificación a ciegas de una persona.

## 24 · expc-hallazgos · PI2: lo que sí cambió · 1:15
Aunque la relevancia salió igual, el contexto sí cambió qué encuentra la revisión. La tabla clasifica las observaciones por su fuente.

Con contexto aparecieron 13 observaciones sobre criterios de aceptación, 6 de ellas relevantes; sin contexto no hubo ninguna, porque el diff no conoce los criterios. En seguridad pasó lo contrario: solo con el diff se encontraron 12 relevantes, contra 5 con contexto, aunque con más ruido alrededor.

Y las dos revisiones se complementan. Entre las dos hay 47 hallazgos relevantes distintos; cada una ve 28, y 19 de los 28 de cada condición no tienen equivalente en la otra. La revisión con contexto se suma a la del diff; no la reemplaza.

## 25 · pi5-ejecucion · PI5: lo que solo aparece al ejecutar · 1:30, no recortar
PI5 es la pregunta exploratoria, y para mí es el hallazgo más sólido del trabajo: defectos que la revisión y la compilación no vieron aparecieron en el CI y en las pruebas de humo.

En E1c, los dos casos que fallaron pedían una bitácora de auditoría visible para el administrador. Esa omisión no apareció en ninguna de las 66 observaciones de sus 12 revisiones. En E3c, las pruebas de humo contra la aplicación desplegada encontraron nueve omisiones, y entre ellas, otra vez, la auditoría del administrador. Y en la integración continua de E3c, el CI detuvo dos paquetes con pruebas en rojo; uno de ellos ya lo había aprobado la revisión.

La revisión de código, por sí sola, dejó pasar estos defectos. Las comprobaciones por ejecución los atraparon, porque Loom no fusiona si el CI no está en verde y cierra cada historia con pruebas de humo.

Esto conecta con lo que dije al plantear el problema: leer el código, aun con contexto, no sustituye compilarlo, probarlo y ejecutarlo en un ambiente desplegado.

## 26 · pi3-generalizacion · PI3: generalización · 1:15
Y PI3, la generalización. Las skills no cambiaron, pero la plataforma tuvo que soltar supuestos que traía del primer proyecto. La tabla muestra cuatro.

Loom suponía que el backend y el frontend vivían en la raíz del repositorio, y el release automático falló; se corrigió buscando también en las carpetas apps, packages y services. Suponía que la base de datos llegaba en variables sueltas, y el backend no arrancó; se corrigió pasando la URL de la base de datos como secreto. Y suponía que el rol de un caso coincidía con el nombre de una cuenta, y en una historia se bloquearon 33 de 35 casos; se corrigió con una cuenta por actor del rol.

Cada corrección quedó en su propio registro de decisión. El cuarto supuesto, que la compuerta encuentra el proyecto de cada capa, sigue abierto.

Así que la respuesta a PI3 es parcial. La lección es que las pruebas y la infraestructura deben adaptarse a la forma del código que se genera, no al revés.

## 27 · respuestas · Respuestas a las preguntas · 1:45, no recortar
Paso al capítulo seis, las conclusiones. Esta tabla responde las cinco preguntas, con lo que se comprobó y lo que queda por medir.

PI1: los 110 criterios tienen al menos un caso de prueba; queda por medir si los casos bastan, porque el 70 % de los criterios los infirió el sistema. Es una respuesta parcial.

PI2: el contexto cambia el tipo de hallazgo, y solo con él se detectan incumplimientos de criterios; la relevancia salió igual, según un modelo. Es una respuesta preliminar.

PI3: el ciclo se completó en otro dominio y otro stack sin cambiar ninguna skill, pero también cambió la plataforma. Respuesta parcial.

PI4: el proveedor se cambia solo con configuración, pero falta comparar calidad y costo en condiciones equivalentes. Queda sin respuesta.

PI5: hubo defectos que solo aparecieron en el CI y en las pruebas de humo, en los dos proyectos. Es una respuesta parcial: como es exploratoria, dos proyectos no alcanzan para generalizar.

La conclusión es que el sistema se implementó y completó el ciclo de punta a punta en dos proyectos, y que las comprobaciones por ejecución son indispensables. Lo pendiente es de medición: más proyectos, la calificación por una persona y la comparación entre proveedores.

## 28 · objetivos · Cumplimiento de los objetivos · 1:00
En cuanto a los objetivos específicos, se cumplieron ocho de once, contando el nueve, que pedía solo el diseño de la indexación de varios repositorios. Los objetivos dos a ocho están implementados en las skills uno a nueve; el diagnóstico de avance existente no se pudo ejercitar porque los dos proyectos eran nuevos.

Tres se cumplieron en parte, y la tesis los declara así. El uno, porque GitHub no quedó como fuente de historias; solo Jira y Markdown. El diez, porque los dos proyectos son nuevos y usan Jira, así que el modo con avance previo no se validó. Y el once, porque las métricas están por skill y por paquete, no agregadas por historia.

Además, el alcance se amplió: despliegue a Google Cloud, release automático, compuertas antes del Pull Request y corrección con el registro del CI. Eso salió de una necesidad: sin desplegar, no había un ambiente contra el cual correr las pruebas de humo.

## 29 · recomendaciones · Recomendaciones · 0:45
De las corridas salen recomendaciones para quien quiera hacer algo semejante. Las cuatro principales están en pantalla.

Compilar y probar antes del Pull Request, porque una compuerta local y barata detiene lo que después llegaría roto al CI o al despliegue. Filtrar las observaciones antes de corregir, porque con dos de cada tres en ruido o falsas, corregirlo todo gasta rondas. Separar los criterios explícitos de los inferidos, porque una cobertura del 100 % dice poco si siete de cada diez los escribió el sistema. Y sembrar cuentas y datos antes de probar, porque casi todos los casos bloqueados dependían de algo que el ambiente no tenía preparado.

## 30 · trabajo-futuro · Trabajo futuro · 0:45
El trabajo futuro cierra las preguntas abiertas. Primero, la calificación por una persona: calificar a ciegas las 177 observaciones del experimento y aplicar la rúbrica de suficiencia de los casos. Segundo, Claude frente a Gemini: repetir las corridas con las dos APIs, el modelo fijado y condiciones equivalentes, para responder PI4. Tercero, proyectos con código previo, para ejercitar el diagnóstico de avance existente, que ya está implementado. Y cuarto, que la compuerta de compilación encuentre el proyecto de cada capa aunque no viva en la raíz.

El marco es reproducible: la herramienta funciona, las mediciones están definidas y las corridas faltantes ya están configuradas.

## 31 · referencias-1 · Referencias: planteamiento y estado del arte · 0:15
Estas son las fuentes principales en que se apoya el trabajo, con la numeración de la tesis. En esta primera lámina están las del planteamiento y el estado del arte: EvalPlus, Bacchelli y Bird, Sedano, Peng, y los trabajos de la comparación.

## 32 · referencias-2 · Referencias: marco teórico y metodología · 0:15
Y en esta, las del marco teórico y la metodología: Hevner para la ciencia del diseño, Runeson y Höst y Wohlin para el estudio de caso y el experimento, y Wilcoxon para el análisis estadístico. La lista completa, de 61 referencias, está en la tesis.

## 33 · cierre · Cierre · 0:30
Para cerrar, la idea de todo el trabajo en una frase: una historia de usuario como contexto común, y cada resultado comprobado ejecutándolo.

Agradezco a mi directora, la maestra Mariana Ortiz García; a mi codirector, el doctor Jaime Iván López Veyna; al maestro Andrés Salas Núñez y al maestro Luis Eduardo Torres Hernández. Muchas gracias por su atención. Con gusto respondo sus preguntas y comentarios.

(Silencio. Deja que el jurado empiece.)

## 34 · esfuerzo-humano · Estimación de esfuerzo humano · respaldo
(Respaldo: solo si el jurado pregunta cuánto esfuerzo humano representa esto.)

La tesis no lo midió, pero para esta defensa hice una estimación con COCOMO II, a partir del tamaño real de los repositorios que generó Loom, contando solo código de producción.

En E1c, con 3,657 líneas, un equipo promedio necesitaría unas 1,860 horas, y un equipo experto, en el escenario más favorable a la persona, 287 horas, unas siete semanas. Loom lo hizo en 1.9 horas de proceso. En E3c, con 8,304 líneas, son 4,583 horas nominales y 605 horas de un equipo experto, unas quince semanas, contra 4.7 horas de proceso.

Hay una salvedad importante: la estimación no incluye las horas de supervisión de la persona en Loom, que no se midieron. Por eso no afirmo que sea un número de veces más rápido. Lo que sí puedo decir es que, aun en el escenario más favorable a la persona, son semanas de trabajo experto contra horas de proceso más la supervisión. Es una estimación hecha fuera de la tesis, con sus supuestos documentados.

## 35 · preguntas-abiertas · Preguntas abiertas · respaldo
(Respaldo: ábrela cuando empiecen las preguntas.)

Estas son las preguntas que yo mismo me hago sobre el trabajo, y cómo las respondo hoy.

¿Una IA calificando a otra IA? Es el límite principal de PI2: calificó un modelo de la misma familia, a ciegas y con rúbrica. Falta la calificación de una persona.

¿Alcanzan dos proyectos? Para mostrar que el flujo es viable en dos dominios y dos stacks, sí; para generalizar, no. Un tercer proyecto ampliaría la validez externa.

¿Y los otros proveedores? El cambio de proveedor ya funciona por configuración; la comparación de calidad y costo quedó sin ejecutar por falta de saldo y facturación en las APIs.

¿Se evalúa contra sí mismo? El 70 % de los criterios fueron inferidos. Loom marca los supuestos y no deja avanzar la revisión hasta que una persona los confirma.

¿Qué tan autónomo es? En E1c hubo nueve intervenciones de la persona, seis desde Loom y tres fuera. Ninguna consistió en editar el código generado.

¿Y cuánto ahorra? La tesis no lo midió; la estimación posterior con COCOMO II da semanas de trabajo experto contra horas de proceso más supervisión.

## 36 · glosario-1 · Glosario 1: preguntas, corridas y revisión · respaldo
(Respaldo: solo si el jurado pregunta por un término.)

Este glosario reúne los términos marcados en las diapositivas. Por ejemplo, el diff son solo las líneas que cambió el Pull Request, sin la historia, sus casos de prueba ni la arquitectura. El CI es la integración continua: GitHub compila y prueba cada Pull Request, y Loom no fusiona si no está en verde.

Las pruebas de humo se hacen contra la aplicación desplegada, con un guion de navegador en Playwright por cada caso de prueba. Y el segundo modelo es el calificador del experimento C: distinto del revisor, pero de la misma familia; por eso la respuesta a PI2 es preliminar.

## 37 · glosario-2 · Glosario 2: conceptos, herramientas y métodos · respaldo
(Respaldo: segunda parte del glosario.)

Aquí están los conceptos y las herramientas. Una skill son instrucciones empaquetadas que el modelo sigue para una tarea: especificar, generar casos o código, revisar o probar. Una compuerta es una comprobación que no depende del modelo, como compilar, el análisis estático, las pruebas o el CI, y que debe pasar para avanzar.

El costo nocional es lo que habría costado por API según el CLI; no es una factura, porque las corridas usaron una suscripción. Y Wilcoxon es una prueba estadística no paramétrica para datos pareados: compara las dos condiciones sobre los mismos Pull Requests.
