# Discurso modelo de la defensa

Lo que se dice en cada diapositiva, en primera persona, tal como se diría frente al jurado. Lo genera
`generar_discurso.py` (voz, imagen de la diapositiva y tiempos por oración) y lo muestra `discurso.html`.
Formato: un bloque `## N · id · título · tiempo` por diapositiva, en el orden del deck; párrafos separados por una línea
en blanco. Un párrafo entre paréntesis es una acotación: se muestra, pero la voz no la dice.
Todas las cifras salen de la tesis o del deck; no agregar ninguna que no esté ahí.
Registro formal de estudiante (revisión del 2026-12-09, a partir de las observaciones del codirector): sin coloquialismos,
sin frases de efecto y sin construcciones del tipo «no es X, es Y».

## 1 · portada · Portada · 0:45
Buenos días. Maestra Mariana Ortiz García, directora de esta tesis; doctor Jaime Iván López Veyna, codirector; maestro Andrés Salas Núñez, revisor; maestro Luis Eduardo Torres Hernández, sinodal. Agradezco su presencia.

Mi nombre es Juan Carlos Soto García. Presento la tesis de la Maestría en Sistemas Computacionales titulada «Sistema de skills de IA que orquesta el ciclo de desarrollo de una funcionalidad a partir de historias de usuario: de la especificación al Pull Request revisado».

El trabajo consiste en Loom, una plataforma que toma una historia de usuario de un backlog y, con modelos de inteligencia artificial, la lleva hasta código revisado, desplegado y probado. La exposición dura alrededor de cuarenta minutos e incluye un video de demostración.

## 2 · indice · Índice · 0:30
La exposición sigue la estructura de la tesis. El capítulo uno plantea el problema, las preguntas de investigación, los objetivos, la justificación, los alcances y las limitaciones. Los capítulos dos y tres presentan el marco teórico y el estado del arte.

El capítulo cuatro describe la metodología y el sistema implementado, e incluye la demostración. El capítulo cinco presenta los resultados de las dos corridas y del experimento de control, y el seis, las conclusiones, las recomendaciones y el trabajo futuro.

## 3 · problema · Problema · 1:30
Las herramientas de asistencia por inteligencia artificial para el desarrollo de software cubren, en su mayoría, un tramo estrecho del ciclo. Unas generan código, otras sugieren pruebas y otras comentan un cambio ya escrito. Quien desarrolla una funcionalidad completa debe encadenarlas manualmente y trasladar la intención de negocio de un asistente al siguiente.

Ese encadenamiento deja tres carencias. La primera es la falta de continuidad entre etapas: no hay garantía de que los casos de prueba, el diseño, el código y la revisión partan de la misma historia de usuario y de sus criterios de aceptación.

La segunda es el supuesto de proyecto nuevo. La mayor parte del trabajo se realiza sobre aplicaciones con código, convenciones y arquitectura existentes, y una herramienta que ignora ese avance previo lo reescribe o lo contradice.

La tercera es la verificación insuficiente. El código generado tiene apariencia correcta, sin garantía de que compile o pase sus pruebas. EvalPlus, de Liu y colaboradores, amplió con casos generados automáticamente las pruebas unitarias de HumanEval, un conjunto de problemas de programación. Con las pruebas ampliadas, la tasa de aciertos de los modelos evaluados se redujo hasta en 28.9 %, porque parte de las soluciones antes aceptadas resultó incorrecta. La lectura del código no sustituye su ejecución, y este punto se retoma en los resultados.

## 4 · pregunta · Pregunta de investigación · 1:00
De este problema se deriva la pregunta general de investigación:

¿Cómo orquestar con IA el ciclo de desarrollo de una funcionalidad a partir de una historia de usuario, entregando como contexto la intención de negocio, de modo que el resultado sea verificable, revisable y generalizable a distintos proyectos y proveedores de IA?

Los tres atributos tienen un significado preciso en este trabajo. Verificable, porque cada resultado se comprueba con compuertas de ejecución y con pruebas de humo. Revisable, porque la revisión recibe el contexto de la historia de usuario. Generalizable, porque el flujo se evaluó en dos proyectos distintos y el proveedor de IA se puede intercambiar.

## 5 · preguntas · Preguntas específicas de investigación · 1:00, recortable
La pregunta general se descompone en cinco preguntas específicas. Las cuatro primeras se responden con mediciones, y la quinta es exploratoria.

PI1 indaga en qué medida los casos de prueba generados cubren los criterios de aceptación. PI2 compara una revisión que recibe la historia, sus casos y la arquitectura con una revisión que solo recibe el diff. PI3 evalúa si el mismo flujo completa el ciclo en otro dominio cambiando la configuración y no las skills. PI4 compara dos proveedores de IA, Claude y Gemini. PI5 busca los defectos que superan la revisión y la compilación, y que solo aparecen al ejecutar.

Cada pregunta se responde en el capítulo cinco con datos de las corridas. PI4 quedó como trabajo futuro.

## 6 · objetivo · Objetivo general · 1:00
El objetivo general de la tesis fue diseñar e implementar un sistema de skills de IA que, a partir de una historia de usuario, orqueste todo el ciclo de desarrollo de una funcionalidad: generación de casos de prueba, diagnóstico de avance existente, diseño de arquitectura, descomposición en paquetes de trabajo, generación y revisión de código, integración y validación funcional mediante pruebas de humo, de forma generalizable a distintos repositorios y sistemas.

Este objetivo se desglosa en once objetivos específicos, cuyo cumplimiento presento en las conclusiones.

## 7 · justificacion · Justificación · 1:15
El trabajo se dirige a equipos pequeños y a personas que desarrollan solas. En ese contexto, una misma persona aclara requerimientos, escribe pruebas, programa, revisa y despliega.

Sedano, Ralph y Péraire, en un estudio empírico presentado en ICSE en 2017, identificaron entre los desperdicios del desarrollo de software la espera entre tareas, la pérdida de conocimiento que después debe recuperarse y la comunicación ineficaz. Esos costos se presentan en cada traspaso entre etapas.

Bacchelli y Bird, en ICSE 2013, estudiaron la revisión de código en Microsoft mediante entrevistas y encuestas. Encontraron que la detección de defectos es la motivación más declarada, que las revisiones encuentran menos defectos de lo esperado y que el principal reto es comprender el código y el cambio. Una revisión que no conoce lo solicitado no puede comprobar si el cambio lo cumple.

La utilidad práctica de la propuesta está en la trazabilidad y en el control. Cada historia deja una cadena de evidencia, desde la especificación hasta el informe de pruebas de humo, y las compuertas de ejecución impiden avanzar sobre código que no compila o no pasa sus pruebas.

El aporte académico es un marco reproducible, con su herramienta, para medir si la historia, sus casos de prueba y la arquitectura mejoran la revisión frente a una revisión basada solo en el diff.

Como antecedente, Peng y colaboradores reportaron en 2023 un experimento controlado con GitHub Copilot: quienes usaron el asistente completaron una tarea acotada 55.8 % más rápido que el grupo de control. Ese resultado corresponde a una sola tarea; esta tesis aborda el ciclo completo.

## 8 · alcances · Alcances y limitaciones · 1:00
El alcance comprende aplicaciones web, desde los requerimientos hasta el despliegue: historias desde Jira o Markdown, código por paquete de trabajo, Pull Requests revisados y corregidos, pruebas de humo con Playwright, despliegue en Google Cloud y una plataforma web de seguimiento.

Quedan fuera de alcance la sustitución de la revisión humana, la optimización para un lenguaje o framework particular, los proyectos que no son web y otras fuentes de historias. La indexación multi-repositorio se documenta solo como diseño.

Las limitaciones son las siguientes. Los Pull Requests, el CI y el despliegue están implementados solo sobre GitHub. La validación se realizó en dos proyectos propios, nuevos y con Jira. El sistema depende de servicios externos. No se realizó la comparación entre proveedores, y la relevancia de la revisión la calificó un modelo, por lo que la respuesta a PI2 es preliminar.

## 9 · marco-teorico · Marco teórico · 1:15, recortable
El capítulo dos reúne los conceptos que sustentan el trabajo. Los agrupo en tres bloques.

El primero corresponde a la inteligencia artificial. Los modelos de lenguaje ejecutan cada skill, y la mayoría se basa en la arquitectura transformer, propuesta por Vaswani y colaboradores en 2017, que sustituye la recurrencia por mecanismos de atención. Los agentes alternan razonamiento y acción, como en el trabajo de Yao y colaboradores: el modelo invoca una herramienta, lee o escribe un archivo o ejecuta un comando, recibe el resultado y continúa hasta terminar. La generación de código se evalúa mediante la ejecución de pruebas, porque el código de apariencia correcta puede fallar.

El segundo bloque es la ingeniería de requisitos. Cohn define la historia de usuario como una necesidad expresada desde quien la tiene, con criterios de aceptación que delimitan cuándo se cumple; es la entrada del flujo. North propuso redactar esos criterios en la forma dado, cuando, entonces, que los vuelve verificables. En el desarrollo dirigido por especificaciones, en la formulación que difundió Delimarsky en el blog de GitHub en 2025, la especificación es la fuente de verdad y el trabajo avanza por etapas: especificar, planear, dividir en tareas e implementar. Loom genera una especificación por cada historia.

El tercer bloque es la calidad. Además de las pruebas de software, incluye la revisión de código: Sadowski y colaboradores analizaron nueve millones de cambios revisados en Google y encontraron, en la mayoría de los casos, un solo revisor, cambios pequeños y una mediana inferior a cuatro horas por revisión. Incluye también la integración y entrega continuas, y los registros de decisión de arquitectura de Nygard: un documento breve con el contexto, la decisión y sus consecuencias, que no se modifica; si la decisión cambia, otro registro la sustituye. Por último, la evaluación experimental: Runeson y Höst establecieron las pautas del estudio de caso, y Wohlin y colaboradores agrupan las amenazas a la validez en cuatro tipos: interna, externa, de constructo y de conclusión. Estas pautas sustentan las corridas y el experimento.

Loom integra estas prácticas en un solo flujo, con la historia de usuario como contexto común.

## 10 · estado-arte · Estado del arte · 1:30
El capítulo tres revisa los trabajos relacionados, y esta tabla resume la tabla 3.1 de la tesis. La comparación se hizo con cuatro rasgos definidos de antemano: partir de una historia de usuario, revisar con la historia y la arquitectura, validar en un ambiente y llegar hasta el despliegue.

La primera fila agrupa los trabajos que resuelven issues de repositorios reales. SWE-bench es un banco de pruebas con 2,294 issues de 12 repositorios de Python; en su evaluación original, el mejor modelo resolvió 1.96 %. SWE-agent dio al modelo una interfaz de comandos para navegar, editar y probar, y alcanzó 12.5 %. Agentless prescindió del agente y usó un proceso fijo de tres fases, localizar, reparar y validar, que resolvió 32 % de SWE-bench Lite con un costo de 0.70 dólares por tarea. Ese resultado influyó en el diseño de Loom, que también emplea un flujo fijo con etapas y compuertas. Los tres trabajos parten de un issue ya redactado y no de una historia de usuario.

MetaGPT y ChatDev distribuyen roles entre varios agentes. MetaGPT codifica procedimientos operativos en una línea de ensamble, y en ChatDev los agentes colaboran por diálogo en el diseño, la codificación y las pruebas; ambos parten de una idea de producto. El agente en la nube de Copilot recibe una tarea, investiga el repositorio, propone un plan y realiza cambios en una rama, con pruebas. Claude Code es una herramienta basada en agentes que lee el código, edita archivos, ejecuta comandos y abre Pull Requests; Loom la utiliza como uno de sus proveedores. Los revisores industriales comentan un Pull Request ya escrito. La anotación «No descrito» indica que la fuente no lo reporta.

Los dos trabajos más cercanos son SGCR y el de Ferreira y colaboradores. SGCR fundamenta la revisión en especificaciones escritas por personas y verifica reglas derivadas de ellas; en un entorno industrial se adoptó el 42 % de sus sugerencias, frente al 22 % de un modelo sin ese fundamento. Ferreira y colaboradores reportan un caso industrial que va de las historias de usuario a escenarios de aceptación en Gherkin y de ahí a guiones en Cypress, con 92 % de guiones considerados útiles. Es la misma cadena que siguen las skills dos y ocho de Loom, sin llegar al despliegue.

De los trabajos comparados, solo Loom reúne los cuatro rasgos, desde la historia de usuario hasta el despliegue en Cloud Run.

## 11 · enfoque · Enfoque de la investigación · 1:00
El capítulo cuatro presenta la metodología. El enfoque es la ciencia del diseño, en la formulación de Hevner, March, Park y Ram de 2004, cuyo propósito es ampliar las capacidades humanas y organizacionales mediante la creación de artefactos novedosos. Se construye un artefacto para un problema real y se evalúa su utilidad. El ciclo es el de la figura: el problema, la construcción de Loom, su evaluación en corridas completas y la respuesta a las cinco preguntas.

Por esta razón, el trabajo no plantea hipótesis. Una versión anterior incluía tres, pero repetían tres de las preguntas y no podían comprobarse con la evidencia disponible. Además, la guía del ITZ establece las hipótesis y las variables «si es pertinente».

Las preguntas se responden con las mediciones de dos corridas completas, y la de la revisión, con un experimento de control y la prueba de Wilcoxon a un nivel de significancia de 0.05.

## 12 · metodologia · Diseño de la investigación · 1:00
El diseño de la investigación comprende dos corridas completas y un experimento. La corrida E1c se realizó sobre el proyecto P1, un control de inventarios con su backlog en Jira, el 21 de septiembre de 2026. La corrida E3c se realizó sobre el proyecto P2, la agenda de un taller mecánico, el 26 y 27 de septiembre. En el experimento C, los 29 Pull Requests de ambas corridas se revisaron dos veces: con contexto y solo con el diff.

La muestra fueron las tres primeras historias del sprint, según la prioridad del tablero. Los dominios y las tecnologías son distintos: Java con Spring Boot y Angular en un proyecto, y Node con NestJS y React en el otro. La evidencia de cada corrida incluye la exportación de la base de datos, un repositorio de control, capturas y registros. Cada corrida constituye un estudio de caso en el sentido de Runeson y Höst, porque observa el flujo en su contexto real, con un backlog, repositorios y un ambiente en la nube.

Las corridas por API con Claude y con Gemini quedaron configuradas, pero no se ejecutaron por falta de saldo y facturación. Por ello, PI4 queda pendiente.

## 13 · propuesta · Flujo propuesto · 1:30
En el flujo propuesto, todas las etapas parten de la misma historia de usuario, y cada resultado se comprueba mediante su ejecución.

La historia de usuario se convierte en una especificación, de la que se derivan los casos de prueba y una arquitectura que una persona aprueba. La arquitectura se divide en paquetes de trabajo. Cada paquete produce código y un Pull Request, que pasa por las compuertas de ejecución, por la revisión con contexto y por el CI en verde antes de fusionarse. El ciclo termina con el despliegue y las pruebas de humo.

La propuesta se apoya en dos principios. El primero es el contexto común: la historia, sus criterios de aceptación, sus casos de prueba y la arquitectura aprobada se entregan a la generación de código, a la revisión y a las pruebas de humo. El segundo es que la comprobación no depende del modelo: compilación, pruebas unitarias, integración continua y ejecución contra un ambiente real.

Una persona conserva los puntos de decisión: aprueba la arquitectura y confirma los supuestos de cada historia.

## 14 · skills · Skills de Loom · 1:30
Loom se compone de diez skills encadenadas, en las que la salida de una es el contexto de la siguiente.

La primera especifica la historia desde Jira o Markdown. La segunda genera los casos de prueba, cada uno con su criterio de origen. La tercera diagnostica lo que ya existe en el repositorio. La cuarta propone la arquitectura, que una persona aprueba. La quinta la divide en paquetes de trabajo. La sexta genera el código en una rama, con su Pull Request.

La séptima revisa con la historia, los casos y la arquitectura, y es la que se evalúa en el experimento de control. La octava ejecuta las pruebas de humo con Playwright y guarda la evidencia. La novena convierte un caso fallido en un paquete de corrección. La décima genera el release y lo despliega en Google Cloud.

Las skills de análisis devuelven salida estructurada, y las que escriben código trabajan como agentes sobre una copia del repositorio.

## 15 · plataforma · Plataforma · 1:00, recortable
Las skills se ejecutan en una aplicación web que lleva cada historia por cuatro fases: requerimientos, diseño, desarrollo e implementación. Está construida con FastAPI y MongoDB, y con Angular y PrimeNG, sobre GitHub y Google Cloud Run.

El proveedor de IA es intercambiable: Claude por API, Gemini por API o el CLI de Claude, sin modificar las skills; se selecciona en la configuración del proyecto. Las decisiones de diseño están documentadas en más de noventa registros de decisión de arquitectura.

La captura corresponde a la corrida E1c y muestra las tres historias del primer piloto, cada una con sus supuestos, sus 14, 14 y 16 casos de prueba y sus paquetes.

## 16 · demo-video · Video de la demo · 3:00
El siguiente video, de dos minutos y medio, muestra esa corrida. Incluye la lectura de las historias, la especificación con sus supuestos, los casos de prueba, la arquitectura aprobada, los paquetes, la revisión con contexto, un paquete que falló y se corrigió, y finalmente el despliegue y las pruebas de humo.

(Da clic para iniciar el video. Corre dos minutos y medio, con voz y subtítulos. Cuando termine, sigue.)

Esa fue la corrida E1c. A continuación presento los resultados del capítulo cinco.

## 17 · resultados · Resultados · 0:45
El capítulo cinco inicia con las pruebas realizadas. Fueron tres: la corrida E1c, completa, en el proyecto de inventarios; la corrida E3c, completa, en la agenda de taller; y el experimento C con los 29 Pull Requests. Ambas corridas se ejecutaron con el CLI de Claude. Los escenarios por API, de E1 a E4, quedaron configurados, pero no se ejecutaron por falta de saldo y facturación.

Los resultados se presentan en el siguiente orden: las dos corridas, su comparación y los resultados por pregunta, PI1, PI2, PI5 y PI3.

## 18 · e1c · Primer proyecto (E1c): control de inventarios · 2:00
En el primer proyecto, E1c, el control de inventarios, Loom recorrió el ciclo completo, desde tres historias hasta la aplicación desplegada y probada, con Java, Spring Boot y Angular.

Las cifras principales aparecen en la parte superior. Se generaron 44 casos de prueba y se fusionaron 12 paquetes, cada uno con su Pull Request. En las pruebas de humo se aprobaron 36 de 44 casos; 2 fallaron y 6 quedaron bloqueados. El costo nocional del modelo fue de 16.67 dólares por 128 llamadas. Se denomina nocional porque es el costo equivalente por API; la corrida usó una suscripción.

La tabla muestra el tiempo por etapa. La especificación, los casos, la arquitectura y los paquetes tomaron 7.3 minutos. La generación del código de los 12 paquetes, 70.7 minutos. La revisión y corrección, 12.8 minutos, con 12 revisiones y una corrección. El despliegue y las pruebas, 22.2 minutos.

El ciclo se completó con los 12 paquetes fusionados, la aplicación desplegada y 36 de 44 casos aprobados. Dos casos fallaron, los correspondientes a la bitácora de auditoría. La fusión del Pull Request de despliegue, la recreación de la base de datos y la creación de las cuentas de prueba se realizaron fuera de Loom. Ninguna intervención consistió en editar el código generado.

## 19 · e3c · Segundo proyecto (E3c): agenda de un taller mecánico · 2:00
El segundo proyecto, E3c, es la agenda de un taller mecánico, con otro dominio y otra pila tecnológica: Node con NestJS y Prisma, y React con Vite. Ninguna skill se modificó.

En esta corrida se generaron 101 casos de prueba y se fusionaron 17 paquetes con su Pull Request. En las pruebas de humo se aprobaron 68 de 101; 9 fallaron y 24 quedaron bloqueados. Se realizaron 532 llamadas al modelo, con un costo nocional de 120.99 dólares.

El costo es mayor principalmente por el modelo: esta corrida usó Opus 5.5, y las pruebas de humo de una historia se repitieron tres veces. La infraestructura en la nube costó 69.92 pesos del 1 de septiembre al 3 de octubre.

Se realizaron 17 revisiones; en la primera ronda, 10 paquetes tuvieron observaciones, 59 en total, de las cuales 10 fueron mayores. El despliegue fue exitoso en el tercer lanzamiento manual, después de cuatro lanzamientos automáticos fallidos.

El mismo flujo, sin cambios en las skills, fusionó 17 paquetes en otro dominio. El despliegue automático falló cuatro veces, y 33 de los 101 casos no se aprobaron.

## 20 · comparacion · Comparación de las dos corridas · 1:00, recortable
Ambas corridas completaron el ciclo, y ninguna desplegó al primer intento. En la gráfica, los casos aprobados fueron 82 % en E1c y 67 % en E3c; los fallidos, 5 % y 9 %; y los bloqueados aumentaron de 14 % a 24 %.

En la tabla, la primera revisión produjo 66 observaciones en E1c, 2 bloqueantes y 24 mayores, y 59 en E3c, 10 de ellas mayores. El CI quedó en rojo en un paquete en la primera corrida y en dos en la segunda. El despliegue requirió 2 lanzamientos manuales y 1 automático fallido en la primera, y 3 manuales y 4 automáticos fallidos en la segunda.

Esta comparación describe el comportamiento de cada corrida, pero no permite comparar su calidad, porque entre una y otra cambiaron el modelo y la versión de la plataforma.

## 21 · pi1-cobertura · PI1: cobertura de los criterios de aceptación · 1:15
Paso a los resultados por pregunta. PI1 se refiere a la cobertura de los criterios de aceptación. Los 110 criterios de las seis historias tienen al menos un caso de prueba. Sin embargo, el 70 % de ellos, 77 de 110, fueron inferidos por la skill y no provenían de la fuente.

En cuanto a la trazabilidad, ninguno de los 145 casos hace referencia a un criterio inexistente, y cada referencia reproduce el texto del criterio de forma exacta. La cobertura, sin embargo, no equivale a verificación: de esos 145 casos, 104 se aprobaron, 11 fallaron y 30 quedaron bloqueados.

La respuesta a PI1 es una cobertura completa sobre criterios mayoritariamente inferidos. Por ello, recomiendo que los criterios inferidos se sometan a la confirmación de una persona.

## 22 · expc-diseno · PI2: diseño del experimento de control · 1:00, recortable
PI2 es la pregunta central sobre la revisión: si el modelo revisa mejor cuando conoce la historia de usuario. Para responderla se diseñó un experimento de control.

Los 29 Pull Requests de E1c y E3c se revisaron nuevamente con el mismo modelo, dos veces: una con la historia, sus casos y la arquitectura, y otra solo con el diff. Se obtuvieron 177 observaciones: 85 con contexto y 92 solo con el diff.

Un segundo modelo las calificó a ciegas, sin conocer la condición de origen, con cuatro categorías: relevante y correcta, relevante mal sustentada, ruido o falsa. El revisor fue claude-sonnet-5, fijo en ambas condiciones, y el calificador, claude-opus-5-5.

## 23 · expc-resultado · PI2: relevancia de las observaciones · 2:00
El contexto no aumentó la relevancia. Con contexto, el 32.9 % de las observaciones fueron relevantes; solo con el diff, el 30.4 %. La comparación por Pull Request se hizo con la prueba de rangos con signo de Wilcoxon, que compara pares sin suponer una distribución normal de las diferencias. El valor p es 1.0, de modo que no hay una diferencia significativa.

Las barras presentan el desglose. Relevantes y correctas: 28.2 % con contexto y 22.8 % sin él. Relevantes mal sustentadas: 4.7 % y 7.6 %. Ruido: 52.9 % y 57.6 %. Falsas: 14.1 % y 12 %.

Hubo exactamente 28 observaciones relevantes en cada condición; la proporción es ligeramente mayor con contexto porque esa condición produjo menos observaciones. Aproximadamente dos de cada tres observaciones fueron ruido o falsas en ambas condiciones. Por Pull Request, el contexto produjo más observaciones relevantes en 7, menos en 7 y las mismas en 15.

Este resultado es preliminar, porque la calificación la realizó un segundo modelo y falta la calificación a ciegas por una persona. El uso de un modelo como juez tiene un costo bajo, pero Zheng y colaboradores documentaron sus sesgos: cambia de preferencia según el orden de las respuestas, favorece las más extensas y favorece las de un modelo semejante.

## 24 · expc-hallazgos · PI2: tipo de hallazgos por condición · 1:15
Aunque la relevancia fue equivalente, el contexto modificó el tipo de hallazgos de la revisión. La tabla clasifica las observaciones según su fuente.

Con contexto surgieron 13 observaciones sobre criterios de aceptación, 6 de ellas relevantes; sin contexto no hubo ninguna, porque el diff no incluye los criterios. En seguridad ocurrió lo contrario: solo con el diff se encontraron 12 observaciones relevantes, frente a 5 con contexto, aunque acompañadas de más ruido.

Las dos revisiones son complementarias. Entre ambas hay 47 hallazgos relevantes distintos; cada una tiene 28, y 19 de los 28 de cada condición no tienen equivalente en la otra. La revisión con contexto complementa a la revisión basada en el diff.

## 25 · pi5-ejecucion · PI5: defectos detectados solo al ejecutar · 1:30, no recortar
PI5 es la pregunta exploratoria, y su resultado es el más consistente del trabajo: defectos que la revisión y la compilación no detectaron aparecieron en el CI y en las pruebas de humo.

En E1c, los dos casos que fallaron correspondían a una bitácora de auditoría visible para el administrador, omisión que no apareció en ninguna de las 66 observaciones de sus 12 revisiones. En E3c, las pruebas de humo contra la aplicación desplegada detectaron nueve omisiones, entre ellas, de nuevo, la auditoría del administrador. En la integración continua de E3c, el CI detuvo dos paquetes con pruebas fallidas, y la revisión había aprobado uno de ellos.

La revisión de código no detectó estos defectos. Las comprobaciones por ejecución sí los detectaron, porque Loom no fusiona sin el CI en verde y cierra cada historia con pruebas de humo.

Este resultado confirma lo planteado en el problema: la lectura del código, incluso con contexto, no sustituye su compilación, sus pruebas y su ejecución en un ambiente desplegado.

## 26 · pi3-generalizacion · PI3: generalización · 1:15
PI3 se refiere a la generalización. Las skills se usaron sin cambios, pero la plataforma tuvo que corregir supuestos heredados del primer proyecto. La tabla presenta cuatro.

Loom suponía que el backend y el frontend se encontraban en la raíz del repositorio, y el release automático falló; se corrigió extendiendo la búsqueda a las carpetas apps, packages y services. Suponía que la base de datos se configuraba con variables separadas, y el backend no arrancó; se corrigió entregando la URL de la base de datos como secreto. Suponía que el rol de un caso coincidía con el nombre de una cuenta, y en una historia se bloquearon 33 de 35 casos; se corrigió con una cuenta por actor del rol.

Cada corrección quedó registrada en su propio registro de decisión. El cuarto supuesto, que la compuerta localiza el proyecto de cada capa, permanece abierto.

La respuesta a PI3 es, por tanto, parcial. Las pruebas y la infraestructura deben adaptarse a la estructura del código que se genera.

## 27 · respuestas · Respuestas a las preguntas de investigación · 1:45, no recortar
El capítulo seis presenta las conclusiones. Esta tabla resume la respuesta a cada pregunta, con el resultado y lo que queda pendiente.

PI1: los 110 criterios tienen al menos un caso de prueba. Queda pendiente evaluar la suficiencia de los casos, porque el 70 % de los criterios fue inferido por el sistema. Es una respuesta parcial.

PI2: el contexto cambia el tipo de hallazgo, y solo con él se detectan incumplimientos de criterios. La relevancia fue equivalente según un modelo. Es una respuesta preliminar.

PI3: el ciclo se completó en otro dominio y otra pila tecnológica sin cambios en las skills, aunque la plataforma sí requirió cambios. Es una respuesta parcial.

PI4: el proveedor se cambia solo mediante configuración, pero falta comparar calidad y costo en condiciones equivalentes. Queda sin respuesta.

PI5: hubo defectos que solo aparecieron en el CI y en las pruebas de humo, en los dos proyectos. Es una respuesta parcial, porque, al ser exploratoria, dos proyectos no permiten generalizar.

En conclusión, el sistema se implementó y completó el ciclo en dos proyectos, y las comprobaciones por ejecución resultaron indispensables. Los pendientes son de medición: más proyectos, la calificación por una persona y la comparación entre proveedores.

## 28 · objetivos · Cumplimiento de los objetivos específicos · 1:00
De los once objetivos específicos, se cumplieron ocho, incluido el noveno, que solicitaba únicamente el diseño de la indexación multi-repositorio. Los objetivos dos a ocho están implementados en las skills uno a nueve; el diagnóstico de avance existente no se ejercitó porque los dos proyectos eran nuevos.

Tres objetivos se cumplieron parcialmente, y la tesis lo declara. El primero, porque GitHub no quedó implementado como fuente de historias; solo Jira y Markdown. El décimo, porque los dos proyectos son nuevos y usan Jira, de modo que el modo con avance previo no se validó. El undécimo, porque las métricas se registran por skill y por paquete, y no de forma agregada por historia.

El alcance, además, se amplió con el despliegue en Google Cloud, el release automático, las compuertas antes del Pull Request y la corrección a partir del registro del CI. Esta ampliación respondió a una necesidad: sin despliegue no existía un ambiente contra el cual ejecutar las pruebas de humo.

## 29 · recomendaciones · Recomendaciones · 0:45
De las corridas se derivan cuatro recomendaciones para quien adopte un enfoque semejante.

Primera, compilar y probar antes del Pull Request, porque una compuerta local y de bajo costo detiene los defectos que de otro modo llegarían al CI o al despliegue. Segunda, filtrar las observaciones antes de corregir, porque dos de cada tres fueron ruido o falsas, y atenderlas todas consume rondas de corrección innecesarias. Tercera, separar los criterios explícitos de los inferidos, porque una cobertura del 100 % es poco informativa si siete de cada diez criterios los generó el sistema. Cuarta, preparar cuentas y datos antes de probar, porque casi todos los casos bloqueados dependían de condiciones que el ambiente no tenía preparadas.

## 30 · trabajo-futuro · Trabajo futuro · 0:45
El trabajo futuro atiende las preguntas que quedaron abiertas. Primero, la calificación por una persona: calificar a ciegas las 177 observaciones del experimento y aplicar la rúbrica de suficiencia de los casos. Segundo, la comparación entre proveedores: repetir las corridas con las APIs de Claude y Gemini, con el modelo fijado y en condiciones equivalentes, para responder PI4. Tercero, proyectos con código previo, para ejercitar el diagnóstico de avance existente, que ya está implementado. Cuarto, una compuerta de compilación que localice el proyecto de cada capa aunque no se encuentre en la raíz del repositorio.

La herramienta funciona, las mediciones están definidas y las corridas faltantes están configuradas, de modo que el marco puede reproducirse.

## 31 · referencias-1 · Referencias: planteamiento y estado del arte · 0:15
Estas son las fuentes principales del trabajo, con la numeración de la tesis. Esta primera lámina contiene las del planteamiento y el estado del arte: EvalPlus, Bacchelli y Bird, Sedano, Peng y los trabajos de la comparación.

## 32 · referencias-2 · Referencias: marco teórico y metodología · 0:15
Esta segunda lámina contiene las del marco teórico y la metodología: Hevner para la ciencia del diseño, Runeson y Höst y Wohlin para el estudio de caso y el experimento, y Wilcoxon para el análisis estadístico. La lista completa, de 61 referencias, se encuentra en la tesis.

## 33 · cierre · Cierre · 0:30
Con esto concluyo la exposición.

Agradezco a mi directora, la maestra Mariana Ortiz García; a mi codirector, el doctor Jaime Iván López Veyna; al maestro Andrés Salas Núñez y al maestro Luis Eduardo Torres Hernández. Gracias por su atención. Quedo atento a sus preguntas y comentarios.

(Silencio. Deja que el jurado empiece.)

## 34 · esfuerzo-humano · Esfuerzo humano equivalente · respaldo
(Respaldo: solo si el jurado pregunta cuánto esfuerzo humano representa esto.)

La tesis no midió este aspecto. Para esta defensa elaboré una estimación con COCOMO II, el modelo de estimación de esfuerzo de Boehm, de la Universidad del Sur de California, que calcula las horas de trabajo a partir de las líneas de código. Usé el tamaño real de los repositorios que generó Loom, contando solo el código de producción.

En E1c, con 3,657 líneas, un equipo promedio requeriría unas 1,860 horas, y un equipo experto, en el escenario más favorable a la persona, 287 horas, alrededor de siete semanas. Loom lo realizó en 1.9 horas de proceso. En E3c, con 8,304 líneas, son 4,583 horas nominales y 605 horas de un equipo experto, alrededor de quince semanas, frente a 4.7 horas de proceso.

La estimación no incluye las horas de supervisión de la persona en Loom, que no se midieron, y por ello no reporto un factor de aceleración. En el escenario más favorable a la persona, el código equivale a semanas de trabajo experto, frente a horas de proceso más la supervisión. Es una estimación elaborada fuera de la tesis, con sus supuestos documentados.

## 35 · preguntas-abiertas · Preguntas abiertas · respaldo
(Respaldo: ábrela cuando empiecen las preguntas.)

Estas son las preguntas abiertas del trabajo y su estado actual.

Sobre la calificación de un modelo por otro: es la principal limitación de PI2. Calificó un modelo de la misma familia, a ciegas y con rúbrica, y falta la calificación por una persona.

Sobre si dos proyectos son suficientes: muestran la viabilidad del flujo en dos dominios y dos pilas tecnológicas, pero no permiten generalizar. Un tercer proyecto ampliaría la validez externa.

Sobre la comparación entre proveedores: el cambio de proveedor funciona por configuración, pero la comparación de calidad y costo no se ejecutó por falta de saldo y facturación en las APIs.

Sobre si el sistema se evalúa contra sí mismo: el 70 % de los criterios fue inferido. Loom marca los supuestos y no permite que la revisión avance hasta que una persona los confirma.

Sobre el grado de autonomía: en E1c hubo nueve intervenciones de la persona, seis desde Loom y tres fuera de él, y ninguna consistió en editar el código generado.

Sobre el ahorro de esfuerzo: la tesis no lo midió. La estimación posterior con COCOMO II indica semanas de trabajo experto frente a horas de proceso más supervisión.

## 36 · glosario-1 · Glosario 1: preguntas, corridas y revisión · respaldo
(Respaldo: solo si el jurado pregunta por un término.)

Este glosario reúne los términos de la presentación. El diff son solo las líneas que cambió el Pull Request, sin la historia, sus casos de prueba ni la arquitectura. El CI es la integración continua: GitHub compila y prueba cada Pull Request, y Loom no fusiona si no está en verde.

Las pruebas de humo, en inglés smoke tests, se ejecutan contra la aplicación desplegada, con un guion de navegador en Playwright por cada caso de prueba. El segundo modelo es el calificador del experimento C: distinto del revisor, pero de la misma familia; por eso la respuesta a PI2 es preliminar.

## 37 · glosario-2 · Glosario 2: conceptos, herramientas y métodos · respaldo
(Respaldo: segunda parte del glosario.)

Esta lámina contiene los conceptos y las herramientas. Una skill es un conjunto de instrucciones que el modelo sigue para una tarea: especificar, generar casos o código, revisar o probar. Una compuerta es una comprobación que no depende del modelo, como la compilación, el análisis estático, las pruebas o el CI, y que debe aprobarse para avanzar.

El costo nocional es el costo equivalente por API que informa el CLI; no corresponde a una factura, porque las corridas usaron una suscripción. La prueba de Wilcoxon es una prueba estadística no paramétrica para datos pareados, que compara las dos condiciones sobre los mismos Pull Requests.
