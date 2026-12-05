# Episodio 3 · Loom por dentro

DALIA: Ya sabemos qué problema ataca la tesis y qué había antes. Hoy abrimos la caja: cómo funciona Loom. ¿Cuál es la idea que lo organiza todo?

JORGE: Dos ideas. La primera: todas las etapas parten de la misma historia de usuario. La historia, sus criterios de aceptación, sus casos de prueba y la arquitectura aprobada llegan como contexto explícito al código, a la revisión y a las pruebas de humo. La segunda: cada resultado se comprueba ejecutándolo, con mecanismos que no dependen del modelo, como compilar, correr las pruebas unitarias, la integración continua y la ejecución contra un ambiente real.

DALIA: ¿Y la persona dónde queda?

JORGE: En los puntos que requieren criterio. Aprueba la arquitectura, confirma los supuestos de cada historia, valora la relevancia de las observaciones, decide si se fusiona un Pull Request con observaciones abiertas, y puede cancelar o relanzar procesos.

DALIA: Loom es una aplicación web. Descríbela.

JORGE: Lleva cada historia por cuatro fases: requerimientos, diseño, desarrollo e implementación. El backend está hecho con FastAPI y MongoDB; el frontend, con Angular y PrimeNG. El código generado vive en GitHub y la aplicación se despliega en Google Cloud Run. Y el proveedor de IA es intercambiable por configuración: Claude por API, Gemini por API o el CLI de Claude Code. Las skills no saben cuál proveedor está activo.

DALIA: Hablemos de las skills. ¿Qué es una skill, en una frase?

JORGE: Un conjunto de instrucciones empaquetadas que el modelo sigue para una tarea concreta: especificar, generar casos, generar código, revisar, probar. Loom tiene diez, encadenadas, y la salida de una es el contexto de la siguiente. Las que analizan devuelven salida estructurada; las que escriben código trabajan como agentes sobre una copia del repositorio.

DALIA: Recórrelas en orden.

JORGE: La uno lee la historia desde Jira o desde Markdown y escribe la especificación, marcando los supuestos que la historia dejó abiertos. La dos genera los casos de prueba, cada uno con el criterio del que deriva. La tres hace el diagnóstico de lo que ya existe: ejecuta esos casos contra el ambiente antes de diseñar, para distinguir lo que ya funciona de lo que falta. La cuatro diseña la arquitectura, que una persona aprueba. La cinco descompone la historia en paquetes de trabajo. La seis genera el código de cada paquete en una rama y abre su Pull Request. La siete revisa con la historia, los casos y la arquitectura. La ocho corre las pruebas de humo con Playwright y guarda evidencia. La nueve convierte los casos fallidos en paquetes de corrección. Y la diez genera el release y lo despliega en Google Cloud.

DALIA: ¿Cuándo se puede empezar a generar un paquete?

JORGE: Cuando está pendiente, la arquitectura está aprobada y todas sus dependencias ya están fusionadas, tanto las de otros paquetes como las de las historias de las que depende. La generación trabaja sobre un worktree de la rama del paquete. Con la API, el agente tiene cuatro herramientas: listar un directorio, leer un archivo, escribir un archivo y terminar. No ejecuta comandos ni tiene red, y tiene límites, por ejemplo cuarenta turnos y sesenta archivos por paquete. Con el CLI, usa las herramientas del propio CLI con permisos acotados por ruta.

DALIA: ¿Y cómo se asegura que el código tenga pruebas?

JORGE: La generación sigue el desarrollo dirigido por pruebas. Loom no puede ver en qué orden escribe el agente los archivos, pero sí exige el resultado: rechaza el paquete si no trae pruebas o si faltan archivos obligatorios, como un README o el archivo de composición de contenedores.

DALIA: Ahora la parte de las compuertas, que es central.

JORGE: Antes de subir el código, una compuerta lo ejecuta dentro de un contenedor de Docker aislado: instala dependencias, compila, corre el análisis estático y las pruebas unitarias, con los mismos comandos que usa la integración continua del proyecto. Esa compuerta nació de un hallazgo de las primeras corridas: el agente no ejecutaba nada por sí solo, y la revisión lee el diff sin compilarlo. Sin la compuerta, un error de compilación solo aparecía al esperar la integración continua de GitHub.

DALIA: Después viene la revisión.

JORGE: La revisión recibe el Pull Request con el contexto completo: especificación, casos de prueba, arquitectura aprobada y el resumen de la implementación. Cada observación lleva una fuente, que puede ser criterio de aceptación, arquitectura, buenas prácticas, pruebas o seguridad; una severidad, que puede ser bloqueante, mayor o menor; y cuando aplica, archivo y línea. Se publica como comentario en el Pull Request.

DALIA: ¿Y qué pasa con los supuestos de la historia?

JORGE: Si una historia tiene supuestos sin confirmar, el sistema agrega una observación bloqueante hasta que una persona registre su decisión en la pantalla de decisiones. Así lo que la historia dejaba abierto queda decidido y a la vista de una persona, en lugar de inventarse en silencio.

DALIA: ¿Cómo se corrige?

JORGE: La corrección aplica las observaciones sobre la misma rama, responde cada comentario y marca las conversaciones resueltas. Cada ronda se guarda con su resultado y con el diff que se revisó. Además, bajo demanda, otro modelo puede dar una segunda opinión sobre las observaciones, incluso de un proveedor distinto, para orientar a la persona.

DALIA: ¿Y la fusión?

JORGE: Exige que las comprobaciones de la integración continua estén en verde, y no procede mientras sigan corriendo. Si alguna falla, Loom lee el registro del trabajo fallido, toma las líneas previas al error y se las devuelve al agente como observación bloqueante, con hasta dos correcciones por paquete. Si sigue en rojo, el avance se detiene y el Pull Request queda abierto. Así la integración continua funciona como un juez externo que el modelo no controla.

DALIA: Cuando todos los paquetes de las historias están fusionados, ¿qué sigue?

JORGE: La skill diez genera el release: una versión etiquetada de la aplicación que se despliega en Google Cloud Run. Y luego la skill ocho corre las pruebas de humo contra esa aplicación desplegada: un guion de navegador con Playwright por cada caso de prueba, con capturas como evidencia. Cada caso termina aprobado, fallido o bloqueado.

DALIA: ¿Qué es un caso bloqueado?

JORGE: Uno que no se pudo ejecutar, normalmente porque el ambiente no tenía una cuenta, un dato o un estado que el caso necesitaba. Eso va a importar mucho en los resultados.

DALIA: ¿Y con los fallidos?

JORGE: La skill nueve diagnostica el fallo y lo convierte en un paquete de corrección, que vuelve a entrar al ciclo de generación, compuertas y revisión hasta que el caso pasa.

DALIA: ¿Qué tan terminada quedó la plataforma?

JORGE: Las skills de los objetivos dos al ocho están implementadas, y el diagnóstico de lo que ya existe también, aunque en las corridas no se ejercitó porque los dos proyectos partieron de cero. La indexación de varios repositorios quedó en diseño, como pedía su objetivo. Y la plataforma sumó cosas que los objetivos no preveían: el despliegue a Google Cloud, el release automático, las compuertas antes del Pull Request, la corrección con el registro de la integración continua, la pantalla de decisiones sobre supuestos y procesos que corren en paralelo.

DALIA: Resúmelo para el examen.

JORGE: Diez skills encadenadas sobre una aplicación web. Mismo contexto en todas las etapas, comprobaciones por ejecución en cada paso y una persona en los puntos de criterio. En el próximo episodio vemos cómo se validó y qué pasó en las dos corridas.
