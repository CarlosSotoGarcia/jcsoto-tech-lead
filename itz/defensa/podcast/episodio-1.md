# Episodio 1 · El problema, la pregunta y por qué no hay hipótesis

DALIA: Bienvenidos a este repaso de la tesis Loom. En seis episodios vamos a recorrer el trabajo completo, del problema a las conclusiones. Hoy empezamos por lo básico: qué problema resuelve, qué se preguntó y cómo se planteó la investigación.

JORGE: Empecemos por el nombre. Loom es una plataforma que toma una historia de usuario de un backlog y la lleva, con inteligencia artificial, hasta código revisado, desplegado y probado. La tesis se llama: sistema de skills de IA que orquesta el ciclo de desarrollo de una funcionalidad a partir de historias de usuario, de la especificación al Pull Request revisado.

DALIA: ¿Y cuál es el problema? Porque herramientas de IA para programar ya hay muchas.

JORGE: Justo ese es el punto. Las herramientas actuales cubren tramos sueltos del ciclo. Una genera código, otra sugiere pruebas, otra comenta un cambio que ya está escrito. Cada una por su lado. Y quien desarrolla una funcionalidad completa tiene que encadenarlas a mano, pasando la intención de negocio de un asistente al siguiente.

DALIA: ¿Qué se pierde en ese paso de mano en mano?

JORGE: La tesis identifica tres carencias. La primera es la continuidad: nada garantiza que las pruebas, el diseño, el código y la revisión partan de la misma historia de usuario y de sus criterios de aceptación. Cada etapa empieza de cero. La segunda es que muchas herramientas suponen un proyecto nuevo, cuando la mayor parte del trabajo real ocurre sobre aplicaciones que ya existen, con sus convenciones y su arquitectura. Y la tercera es la verificación.

DALIA: Explícame la de verificación, porque esa vuelve varias veces en la tesis.

JORGE: Un modelo de lenguaje produce código que parece correcto, pero nada garantiza que compile, que pase sus pruebas o que arranque. Hay un dato que lo muestra bien: el trabajo de EvalPlus reforzó las pruebas del conjunto HumanEval, y con esas pruebas más estrictas la tasa de aciertos de los modelos evaluados se reduce hasta en veintiocho punto nueve por ciento. Ojo, se reduce hasta en ese porcentaje; no es que baje a ese valor. La lección es que leer el código no sustituye ejecutarlo.

DALIA: Con ese problema, ¿cuál es la pregunta de investigación?

JORGE: La pregunta general es: ¿cómo orquestar con IA el ciclo de desarrollo de una funcionalidad a partir de una historia de usuario, entregando como contexto la intención de negocio, de modo que el resultado sea verificable, revisable y generalizable a distintos proyectos y proveedores de IA?

DALIA: Son tres adjetivos. ¿Qué significa cada uno en la práctica?

JORGE: Verificable quiere decir que cada resultado se comprueba con mecanismos que no dependen del modelo: compuertas de compilación y pruebas, integración continua y pruebas de humo contra la aplicación desplegada. Revisable quiere decir que la revisión de código recibe el contexto de la historia de usuario, no solo el cambio. Y generalizable quiere decir que el mismo flujo funcione en proyectos distintos y con proveedores de IA intercambiables.

DALIA: Y de ahí salen las preguntas específicas.

JORGE: Son cinco: cuatro de medición y una exploratoria. La primera, PI uno, pregunta en qué medida los casos de prueba generados cubren los criterios de aceptación de la historia. La segunda, PI dos, si una revisión que recibe la historia, sus casos y la arquitectura da observaciones más relevantes que una que solo recibe el diff, es decir, las líneas que cambiaron. La tercera, PI tres, si el mismo flujo completa el ciclo en dominios distintos cambiando la configuración y no las skills. La cuarta, PI cuatro, qué cambia en calidad, tiempo y costo al intercambiar el proveedor, Claude o Gemini. Y la quinta, exploratoria, qué defectos superan la revisión y la compilación y solo aparecen al ejecutar.

DALIA: Adelántame algo: ¿todas tienen respuesta?

JORGE: No, y conviene decirlo desde el principio. PI cuatro quedó sin respuesta, porque las corridas con las APIs de Claude y de Gemini no se pudieron ejecutar: la de Anthropic no tenía saldo y la de Gemini tenía la facturación bloqueada. Eso quedó como trabajo futuro y se documentó en el registro de decisión cero cero noventa y dos.

DALIA: Ahora, algo que seguramente preguntará el jurado: la tesis no tiene hipótesis. ¿Por qué?

JORGE: Porque es una investigación de ciencia del diseño, siguiendo a Hevner y colaboradores. En ciencia del diseño se construye un artefacto nuevo y se evalúa su utilidad sobre un problema real. El resultado es el artefacto funcionando más la evidencia medida de qué tan bien resuelve el problema y dónde todavía no. Se evalúa con preguntas, no con hipótesis.

DALIA: Pero hubo hipótesis en una versión anterior, ¿no?

JORGE: Sí. Hasta la versión cuatro hubo tres hipótesis, pero repetían tres de las preguntas y ninguna podía comprobarse con la evidencia disponible. Se quitaron en la versión cinco, a sugerencia de la directora, y quedó registrado en el registro de decisión cero cero noventa y tres. Además, la guía del Tecnológico de Zacatecas marca las hipótesis y las variables como algo que se incluye si es pertinente.

DALIA: ¿Entonces no hay nada estadístico en la tesis?

JORGE: Sí lo hay, pero donde tiene sentido. Para la pregunta dos se diseñó un experimento de control, con la prueba de rangos con signo de Wilcoxon a un nivel de cero punto cero cinco. Eso se mantuvo como la forma de responder esa pregunta.

DALIA: Pasemos al objetivo general.

JORGE: Diseñar e implementar un sistema de skills de IA que, a partir de una historia de usuario, orqueste todo el ciclo de desarrollo de una funcionalidad: casos de prueba, diagnóstico de avance, arquitectura, paquetes de trabajo, código, revisión, integración y validación funcional con pruebas de humo, de forma generalizable a distintos repositorios.

DALIA: ¿Para quién está pensado?

JORGE: Para equipos pequeños y para personas que desarrollan solas, que mantienen aplicaciones web con un backlog en una herramienta de seguimiento, como Jira.

DALIA: ¿Y qué le aporta a esa persona?

JORGE: Dos cosas. Trazabilidad: cada historia de usuario deja una cadena de evidencia, con la especificación, los casos de prueba y el criterio del que deriva cada uno, los paquetes de trabajo, el Pull Request con su revisión y el informe de pruebas de humo. Y control: las compuertas de ejecución impiden avanzar sobre código que no compila o que no pasa sus pruebas. Desde el lado académico, el aporte es un marco reproducible, con su herramienta funcionando, que somete a medición una idea concreta.

DALIA: El objetivo general se baja a objetivos específicos. ¿Cuántos son?

JORGE: Once. Los primeros cuatro son de diseño: el modelo de configuración del proyecto y la lectura del backlog, el análisis de la historia para generar casos de prueba, el diagnóstico de lo que ya existe, y el diseño de arquitectura con la descomposición en paquetes. Del cinco al siete son de implementación: la generación de código con su Pull Request, la revisión con su ciclo de correcciones, y la ejecución de casos de prueba con Playwright. El ocho es el paso de un fallo a un paquete de corrección. El nueve pedía solo diseñar, sin desplegar, la indexación de varios repositorios. El diez es validar en dos o tres proyectos de dominios distintos. Y el once, medir por historia de usuario.

DALIA: ¿Y la tesis delimita qué queda fuera?

JORGE: Sí, en el alcance y las limitaciones. El trabajo cubre aplicaciones web; las historias se leen de Jira o de archivos Markdown; el código vive en GitHub; todo corre en una sola máquina; y la comparación entre proveedores quedó fuera del alcance final.

DALIA: Para cerrar este episodio, dame la idea en una frase.

JORGE: Las herramientas de IA automatizan tramos sueltos; Loom propone que todas las etapas partan de la misma historia de usuario y que cada resultado se compruebe ejecutándolo. En el próximo episodio vemos los conceptos de los que parte la tesis y qué había hecho ya la literatura.
