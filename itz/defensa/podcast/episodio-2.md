# Episodio 2 · Los conceptos y lo que ya existía

DALIA: En el episodio anterior vimos el problema y la pregunta. Hoy toca el marco teórico y el estado del arte: los conceptos que usa la tesis y lo que otros ya habían hecho. Empecemos por lo más básico: ¿qué es un modelo de lenguaje de gran tamaño?

JORGE: Es una red neuronal entrenada para predecir el siguiente fragmento de texto a partir del anterior. Casi todos usan la arquitectura transformer, que trabaja con mecanismos de atención. Al entrenarse con textos muy amplios, que incluyen código, aprenden a resolver tareas nuevas a partir de instrucciones y de algunos ejemplos en la entrada, sin cambiar sus parámetros. Eso se llama aprendizaje en contexto.

DALIA: ¿Y qué propiedades de estos modelos importan para construir algo como Loom?

JORGE: La tesis destaca tres. La primera: la salida es probabilística. La misma entrada puede dar respuestas distintas, y eso obliga a cuidar cómo se mide. La segunda: la ventana de contexto. Lo que el modelo necesita saber tiene que caber en la llamada, y aun así no hay garantía de que lo use; Liu y colaboradores mostraron que el desempeño cae cuando la información relevante queda en medio de un contexto largo. Y la tercera: el modelo puede producir texto que parece correcto y está equivocado. En código, eso son soluciones que fallan cuando se les aplican pruebas más exigentes. Por eso Loom juzga el código con comprobaciones que no dependen del modelo.

DALIA: La tesis habla mucho de agentes. ¿Qué es un agente?

JORGE: Un agente basado en un modelo alterna razonar y actuar. El modelo decide usar una herramienta, como leer o escribir un archivo, recibe el resultado y sigue así hasta terminar la tarea. Hay una versión más acotada, la invocación de funciones: la aplicación define una función con su esquema y el modelo devuelve una llamada estructurada. Para Loom eso es muy práctico, porque la salida llega como datos con campos definidos, por ejemplo una lista de casos de prueba con el criterio del que deriva cada uno, y no como texto libre que haya que interpretar.

DALIA: ¿Y cómo se ha medido la generación automática de código?

JORGE: Primero con funciones aisladas. HumanEval es un conjunto de problemas que se califican con pruebas unitarias, con la métrica pass arroba k: un problema cuenta como resuelto si al menos una de k soluciones pasa todas sus pruebas. Luego se vio que esas pruebas eran permisivas, y ahí entra EvalPlus. Después la tarea se llevó a repositorios reales con SWE-bench, que reúne dos mil doscientos noventa y cuatro issues reales de doce repositorios de Python. Resolver uno exige entender código existente y editarlo, y solo cuenta si pasan las pruebas del propio proyecto.

DALIA: ¿Y la seguridad?

JORGE: Pearce y colaboradores generaron mil seiscientos ochenta y nueve programas con GitHub Copilot en escenarios diseñados alrededor de debilidades conocidas, y alrededor del cuarenta por ciento resultaron vulnerables. Es decir, un código que compila y pasa sus pruebas puede aun así ser inseguro, y la seguridad necesita una revisión propia.

DALIA: Vamos a los conceptos de ingeniería de software. ¿Qué es una historia de usuario?

JORGE: Describe una necesidad desde la perspectiva de quien la tiene, con su valor para el negocio, y se acompaña de criterios de aceptación que dicen cuándo se considera cumplida. Los criterios suelen escribirse en la forma dado, cuando, entonces. Pero una historia bien escrita sigue siendo incompleta: deja fuera decisiones que quien la escribió dio por obvias, como cuántos intentos fallidos bloquean una cuenta. Un sistema que genera código tiene que elegir entre inventar esas decisiones en silencio o mostrarlas como supuestos para que una persona los confirme. Loom hace lo segundo.

DALIA: ¿Y el desarrollo dirigido por especificaciones?

JORGE: En inglés, Spec-Driven Development. La especificación es el artefacto principal: la fuente de verdad con la que se genera, se prueba y se valida el código, avanzando por etapas con supervisión humana. Para Loom, la especificación cumple dos papeles. Es el contexto que se entrega al modelo en cada etapa, para que todas partan del mismo texto. Y es la base de la trazabilidad: cada artefacto posterior conserva la referencia al requisito que lo originó.

DALIA: ¿Qué hay que saber de pruebas?

JORGE: Los niveles: unitarias, de integración y de extremo a extremo. El desarrollo dirigido por pruebas escribe la prueba antes que el código. Playwright es la biblioteca que automatiza el navegador, y con ella Loom corre sus pruebas de humo. El glosario del ISTQB define la prueba de humo como el conjunto de pruebas que cubre la funcionalidad principal para saber si el sistema funciona antes de las pruebas planeadas.

DALIA: ¿Y de revisión de código?

JORGE: Fagan formalizó las inspecciones en IBM. La revisión moderna es más ligera: asíncrona, con herramienta y centrada en un cambio. Un dato importante viene de Bacchelli y Bird en Microsoft: detectar defectos es la motivación más declarada, pero las revisiones encuentran menos defectos de lo esperado, y entender el cambio es el principal reto. Y Mäntylä y Lassenius encontraron que alrededor del setenta y cinco por ciento de los defectos de una revisión no afectan la funcionalidad visible: son de mantenibilidad. Una observación así puede ser relevante o ser ruido.

DALIA: Eso conecta con el experimento de la tesis.

JORGE: Exacto. Una revisión automática puede clasificar cada observación por su fuente: criterios de aceptación, arquitectura, buenas prácticas, pruebas o seguridad. Las dos primeras fuentes solo se pueden evaluar si el revisor conoce la historia y la arquitectura. El diff solo no las contiene.

DALIA: Rápido, los conceptos de entrega e infraestructura.

JORGE: Integración continua: cada cambio se verifica con una construcción automática que incluye las pruebas. En un flujo que genera código con IA, la integración continua es un juez externo que el modelo no controla. Los contenedores empaquetan la aplicación con sus dependencias. Y los registros de decisión de arquitectura, los ADR, son documentos breves con el contexto, la decisión y sus consecuencias, que no se modifican; si la decisión cambia, se escribe un registro nuevo. Loom tiene más de noventa.

DALIA: El último apartado del marco teórico es sobre evaluación experimental. Ese es delicado.

JORGE: Sí, porque de ahí salen preguntas del jurado. El estudio de caso investiga un fenómeno en su contexto real; el experimento controlado manipula una variable y deja fijas las demás. Wohlin agrupa las amenazas a la validez en interna, externa, de constructo y de conclusión. Y luego está Arcuri y Briand: los sistemas con modelos de lenguaje se parecen a los algoritmos aleatorios, porque la misma ejecución da resultados distintos. Ellos recomiendan correr varias veces, usar pruebas estadísticas acordes con los datos y reportar el tamaño del efecto. Para comparar dos condiciones sobre los mismos objetos, los datos son pareados, y ahí entra la prueba de Wilcoxon.

DALIA: ¿Y lo de usar un modelo como juez?

JORGE: Es barato y un modelo fuerte puede acercarse al acuerdo entre personas, pero tiene sesgos documentados por Zheng y colaboradores: le influye el orden de las respuestas, prefiere las más largas y favorece las que produjo un modelo como él. Por eso lo ideal es que califique una persona, a ciegas y con una rúbrica escrita antes. Ese es justo el límite que la tesis reconoce en la pregunta dos.

DALIA: Pasemos al estado del arte. ¿Cómo se buscaron los trabajos?

JORGE: Fue una revisión dirigida, no sistemática, hecha en septiembre de dos mil veintiséis, sobre arXiv y las bibliotecas de ACM e IEEE. Se incluían trabajos que usan un modelo de lenguaje, automatizan al menos una etapa, reportan una evaluación empírica y son de dos mil veinte en adelante. La tesis declara sus límites: no se consultaron Scopus ni Web of Science. Por eso no afirma que no exista nada equivalente a Loom; lo que hace es ubicarlo frente a los trabajos más citados y recientes de cada línea.

DALIA: ¿Qué líneas encontró?

JORGE: Cuatro. Primero, los agentes que resuelven tareas en repositorios: SWE-bench, SWE-agent, AutoCodeRover, OpenHands y Agentless. Parten de un issue ya redactado. Segundo, los sistemas de varios agentes como MetaGPT y ChatDev, y los asistentes comerciales como el agente de Copilot en la nube y Claude Code: parten de una idea de producto, una tarea o una instrucción. Tercero, los revisores de código automatizados, industriales y académicos, como SGCR, que ancla la revisión en especificaciones escritas por personas. Y cuarto, la generación de pruebas, donde Ferreira y colaboradores generan guiones de aceptación desde historias de usuario.

DALIA: ¿Y cómo se comparan con Loom?

JORGE: Con una tabla de criterios fijados antes de llenarla, para no elegirlos a favor de Loom. Los cuatro rasgos clave son: parte de una historia de usuario, revisa con la historia y la arquitectura, valida en un ambiente real y llega hasta el despliegue. Las celdas de otros trabajos dicen solo lo que afirman sus fuentes; si la fuente no lo dice, la celda dice no descrito.

DALIA: ¿Y la conclusión?

JORGE: Cada línea automatiza bien un tramo, pero ningún trabajo revisado encadena la historia de usuario con sus casos de prueba, el código, una revisión que conoce esos casos y la arquitectura, y la validación de la aplicación desplegada. Esa es la brecha de diseño que ocupa Loom. Ahora, si cerrar esa brecha da mejores resultados es otra pregunta, y la tesis la acota a una parte medible: el efecto del contexto sobre la revisión, que es la pregunta dos. En el próximo episodio entramos a Loom por dentro.
