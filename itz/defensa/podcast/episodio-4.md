# Episodio 4 · Cómo se validó y qué pasó en las dos corridas

DALIA: Ya conocemos Loom por dentro. Hoy vemos cómo se puso a prueba y qué pasó. ¿Cuál era el plan original de validación?

JORGE: Una matriz de cuatro escenarios, E uno a E cuatro: dos proyectos por dos proveedores, Claude y Gemini, corridos con la API de cada uno para obtener tokens, tiempos y costos comparables. Ninguno se ejecutó, porque la API de Anthropic no tenía saldo y la de Gemini tenía la facturación bloqueada.

DALIA: ¿Y entonces qué se hizo?

JORGE: Dos corridas piloto completas, una por proyecto, con el CLI de Claude Code sobre una suscripción, y un experimento de control sobre la revisión. En la revisión de la versión cuatro, la directora decidió con el autor cerrar la validación con eso, y quedó en el registro de decisión cero cero noventa y dos. La matriz se conserva descrita para quien quiera correrla después.

DALIA: ¿Cómo se eligieron las historias de usuario?

JORGE: No se escogieron a mano. Se tomaron las tres primeras historias del sprint, en el orden de prioridad del tablero. Y cada corrida dejó evidencia: la exportación de la base de datos, un repositorio de control, capturas y registros.

DALIA: Vamos con la primera corrida, E uno ce.

JORGE: Fue el veintiuno de septiembre de dos mil veintiséis, sobre un proyecto de control de inventarios con su backlog en Jira. El stack que se generó fue Java con Spring Boot en el backend y Angular en el frontend, y el modelo fue claude-sonnet-5.

DALIA: ¿Qué produjo?

JORGE: De tres historias salieron cuarenta y cuatro casos de prueba, catorce, catorce y dieciséis; cinco entidades en la arquitectura; y doce paquetes de trabajo. Cinco de ellos eran del esqueleto: entorno de desarrollo, base del backend, seguridad, base del frontend y despliegue. Los otros siete eran de las historias. Los doce se fusionaron, cada uno con su Pull Request.

DALIA: ¿Y el tiempo?

JORGE: Especificar, generar casos, diseñar y descomponer tomó siete punto tres minutos. Generar el código de los doce paquetes, setenta punto siete minutos. Revisar y corregir, doce punto ocho. Y desplegar y probar, veintidós punto dos. En total, cerca de una hora y cincuenta minutos de proceso.

DALIA: ¿Y la revisión qué encontró?

JORGE: Las doce revisiones dejaron sesenta y seis observaciones: dos bloqueantes, veinticuatro mayores y cuarenta menores. Hubo una corrección, y un paquete tuvo la integración continua en rojo.

DALIA: ¿Cómo salieron las pruebas de humo?

JORGE: Treinta y seis de cuarenta y cuatro casos aprobados, es decir, ochenta y dos por ciento. Dos fallaron, los dos sobre la bitácora de auditoría, y seis quedaron bloqueados.

DALIA: ¿Y cuánto costó?

JORGE: Ciento veintiocho llamadas al modelo, con un costo nocional de dieciséis dólares con sesenta y siete centavos. Nocional quiere decir que es lo que habría costado por API según el propio CLI; no es una factura, porque se usó una suscripción.

DALIA: ¿Fue completamente automático?

JORGE: No, y la tesis lo cuenta. Hubo nueve intervenciones de la persona: seis con acciones de Loom, como reintentar una descomposición que falló a la primera o confirmar supuestos, y tres fuera de Loom: fusionar el Pull Request de despliegue, recrear la base de datos y sembrar cuentas de prueba. Ninguna consistió en editar el código generado. Y el despliegue no salió al primer intento: hubo un lanzamiento automático fallido y dos manuales.

DALIA: Pasemos al segundo proyecto, E tres ce.

JORGE: Fue el veintiséis y veintisiete de septiembre, sobre la agenda de un taller mecánico, también con backlog en Jira. Aquí el stack generado fue otro: Node con NestJS y Prisma en el backend y React con Vite en el frontend. Y el modelo fue claude-opus-5-5. Lo importante: no se cambió ninguna skill.

DALIA: ¿Qué produjo?

JORGE: Ciento un casos de prueba y diecisiete paquetes fusionados con su Pull Request. En la primera ronda de revisión, siete paquetes se aprobaron y diez quedaron con observaciones: cincuenta y nueve en total, ninguna bloqueante y diez mayores. La integración continua detuvo dos paquetes.

DALIA: ¿Y el despliegue?

JORGE: Fue lo más difícil. El despliegue automático falló cuatro veces y salió al tercer lanzamiento manual. Las pruebas de humo dieron sesenta y ocho de ciento un casos aprobados, sesenta y siete por ciento, con nueve fallidos y veinticuatro bloqueados.

DALIA: El costo fue mucho mayor.

JORGE: Quinientas treinta y dos llamadas, con un costo nocional de ciento veinte dólares con noventa y nueve centavos. La diferencia se explica sobre todo por el modelo, porque Opus es más caro, y porque las pruebas de humo de una historia se repitieron tres veces. La infraestructura en la nube, en cambio, costó poco: sesenta y nueve pesos con noventa y dos centavos del uno de septiembre al tres de octubre, casi todo por la base de datos en Cloud SQL.

DALIA: ¿Cómo se comparan las dos corridas?

JORGE: Las dos completaron el ciclo y aprobaron la mayoría de los casos: ochenta y dos y sesenta y siete por ciento. Ninguna desplegó al primer intento, y los bloqueados subieron de catorce a veinticuatro por ciento en el segundo proyecto.

DALIA: ¿Se puede decir que la primera corrida fue mejor?

JORGE: No, y esto hay que decirlo con cuidado ante el jurado. La comparación sirve para ver la forma de cada corrida, no para comparar calidad, porque entre una y otra cambió el modelo y cambió la versión de la plataforma. Loom no fijaba el modelo del CLI, y este tomó el predeterminado de Claude Code en cada fecha. Por eso una de las recomendaciones de la tesis es fijar el modelo y congelar la plataforma antes de medir.

DALIA: ¿Qué rasgos se repitieron en las dos?

JORGE: Tres. Lo que la revisión no ve aparece al ejecutar. El despliegue es la etapa más frágil. Y los casos bloqueados vienen de datos o cuentas que el ambiente no tenía preparados.

DALIA: ¿Y las limitaciones de estas corridas?

JORGE: Cada proyecto tiene una sola corrida, con un solo evaluador, así que la variabilidad entre corridas no está medida. Por eso a esas cifras no se les aplican pruebas estadísticas: se reportan como conteos, proporciones y totales. La prueba estadística se reserva para el experimento de control, que es el tema del próximo episodio, junto con las respuestas a las preguntas de investigación.
