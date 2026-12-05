# Episodio 6 · Conclusiones, objetivos y las preguntas difíciles

DALIA: Último episodio. Vamos a cerrar con las conclusiones, el cumplimiento de los objetivos, las recomendaciones, el trabajo futuro y, al final, un ensayo de preguntas difíciles. Primero, la conclusión en una frase.

JORGE: El sistema se implementó y completó el ciclo de punta a punta en dos proyectos distintos, y las comprobaciones por ejecución resultaron indispensables. Lo que queda pendiente es de medición: más proyectos, la calificación de una persona y la comparación entre proveedores.

DALIA: ¿Se cumplieron los objetivos específicos?

JORGE: La mayoría. Las skills de los objetivos dos al ocho están implementadas. El nueve pedía solo diseñar la indexación de varios repositorios, sin desplegarla, y quedó en diseño, que es lo que pedía. Tres se cumplieron en parte. El uno, porque la lectura de historias funciona con Jira y con Markdown, pero no con GitHub. El diez, porque se validó en dos proyectos, los dos nuevos y los dos con Jira, y el objetivo pedía uno con avance previo y variar la fuente. Y el once, porque hay métricas por skill y por paquete, pero no agregadas por historia de usuario.

DALIA: ¿Y lo que se hizo de más?

JORGE: La plataforma suma capacidades que los objetivos no preveían: despliegue a Google Cloud, release automático, compuertas antes del Pull Request, corrección con el registro de la integración continua, la pantalla de decisiones sobre supuestos y procesos concurrentes.

DALIA: ¿Qué recomienda la tesis a quien quiera hacer algo parecido?

JORGE: Las principales son: compilar y probar en un contenedor aislado antes de abrir el Pull Request; no fusionar con la integración continua en un estado distinto de verde; poner un filtro entre la revisión automática y la corrección, porque dos de cada tres observaciones fueron ruido o falsas; reportar por separado los criterios explícitos y los inferidos; correr pruebas de humo contra un ambiente desplegado; sembrar cuentas y datos de prueba antes de esas pruebas, porque casi todos los bloqueados dependían de algo que el ambiente no tenía; congelar el modelo y la plataforma antes de medir; prever el límite de uso del proveedor; declarar cada intervención de la persona; y adaptar las pruebas y la infraestructura a la forma del código generado.

DALIA: ¿Y el trabajo futuro?

JORGE: Cuatro cosas principales. Que una persona califique a ciegas las ciento setenta y siete observaciones y aplique la rúbrica de suficiencia de los casos. Repetir las corridas con las APIs de Claude y de Gemini, con el modelo fijado, para responder PI cuatro. Probar Loom sobre un proyecto con código previo, para ejercitar el diagnóstico de avance que ya está implementado. Y que la compuerta encuentre el proyecto de cada capa aunque no esté en la raíz del repositorio. Las corridas faltantes ya están configuradas en la plataforma.

DALIA: Para la defensa se hizo además una estimación de esfuerzo humano. ¿Qué dice?

JORGE: Primero, que es posterior a la tesis, no parte de ella. Se usó COCOMO dos punto dos mil sobre las líneas reales de código de producción. En el escenario más favorable a la persona, un equipo experto, el código del primer proyecto equivale a unas doscientas ochenta y siete horas, siete semanas, y el del segundo a unas seiscientas cinco horas, quince semanas. Loom lo produjo en uno punto nueve y cuatro punto siete horas de proceso, más la supervisión de la persona, que no se midió.

DALIA: ¿Qué salvedades hay que decir?

JORGE: Que COCOMO tiende a dar cifras altas en aplicaciones pequeñas, que el código generado por IA puede ser más extenso que el de una persona, y que el código de Loom también tuvo omisiones, dos y nueve casos fallidos. Por eso nunca se dice que Loom es tantas veces más rápido.

DALIA: Ahora, el ensayo. Voy a hacer de jurado. ¿Por qué su tesis no tiene hipótesis?

JORGE: Porque es ciencia del diseño: se construye un artefacto y se evalúa su utilidad con preguntas de investigación. Las hipótesis de la versión anterior repetían las preguntas y no podían comprobarse; la guía del Tecnológico las marca como si es pertinente.

DALIA: La pregunta general habla de distintos proveedores y PI cuatro no tiene respuesta. ¿No se cumplió?

JORGE: El cambio de proveedor funciona por configuración y se probó con Claude por API, por CLI y con Gemini. Lo que falta es la comparación formal de calidad y costo, que no se pudo correr por saldo y facturación. Es el punto más débil y lo reconozco.

DALIA: ¿No es circular que una IA califique a otra IA?

JORGE: Sí, es el límite principal, y por eso PI dos es preliminar. Calificó otro modelo, a ciegas y con una rúbrica escrita antes. Lo que sí es robusto es que solo con contexto aparecen incumplimientos de criterios de aceptación, y que diecinueve de veintiocho hallazgos de cada revisión no aparecen en la otra.

DALIA: Usted cita a Arcuri y Briand, pero tiene una sola corrida por proyecto.

JORGE: Correcto, y está declarado: la variabilidad entre corridas no está medida. Por eso a las cifras de las corridas no se les aplican pruebas estadísticas. Las pautas de Arcuri y Briand se aplicaron al experimento de control, con datos pareados y la prueba de Wilcoxon. Repetir las corridas es trabajo futuro.

DALIA: ¿Dos proyectos alcanzan para generalizar?

JORGE: Alcanzan para mostrar que el flujo es viable en dos dominios y dos stacks. Para generalizar, no, y la tesis lo dice. Un tercer proyecto de otro dominio ampliaría la validez externa.

DALIA: ¿Qué tan autónomo es Loom?

JORGE: La persona está en los puntos de decisión a propósito. En la primera corrida hubo nueve intervenciones, seis desde Loom y tres fuera, y ninguna consistió en editar el código generado.

DALIA: ¿Por qué cambió el modelo entre las dos corridas?

JORGE: Porque Loom no fijaba el modelo del CLI y tomó el predeterminado en cada fecha. Eso limita la comparación entre corridas, está declarado, y de ahí sale la recomendación de fijar el modelo.

DALIA: ¿Qué aporta Loom frente a usar Copilot o Claude Code directamente?

JORGE: Esas herramientas parten de una instrucción o un issue y automatizan un tramo. Loom parte de la historia de usuario y lleva el mismo contexto hasta la revisión, el despliegue y las pruebas de humo, con compuertas que no dependen del modelo.

DALIA: ¿Lo usaría en un proyecto real?

JORGE: Sí, en proyectos nuevos y pequeños, con una persona en los puntos de decisión. Antes faltaría probarlo sobre código existente, sembrar datos y cuentas automáticamente y cerrar el supuesto abierto de la compuerta.

DALIA: Y si le preguntan algo que no sabe.

JORGE: Lo digo: no lo medí, y para responderlo haría falta esto. Es mucho mejor que improvisar una cifra.

DALIA: Para terminar, la frase de cierre de la defensa.

JORGE: Una historia de usuario como contexto común, y cada resultado comprobado ejecutándolo. Mucho éxito en la defensa.
