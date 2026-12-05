# Episodio 5 · Las preguntas de investigación, una por una

DALIA: Llegamos al corazón de la tesis: las respuestas. Vamos pregunta por pregunta. Empecemos por PI uno: ¿los casos de prueba cubren los criterios de aceptación?

JORGE: Sí, todos. En las seis historias de los dos proyectos hay ciento diez criterios, y los ciento diez tienen al menos un caso de prueba. Además, ninguno de los ciento cuarenta y cinco casos apunta a un criterio que no exista, y la referencia reproduce el texto del criterio de forma exacta.

DALIA: Suena perfecto. ¿Dónde está el pero?

JORGE: En dos lugares. Primero: setenta y siete de esos ciento diez criterios, el setenta por ciento, no venían en la fuente; los infirió la skill. Segundo: cubrir un criterio no es verificarlo. De los ciento cuarenta y cinco casos, ciento cuatro se aprobaron, once fallaron y treinta quedaron bloqueados. Además, la cobertura completa no la obliga Loom: la skill pide al menos un caso por criterio, pero no lo comprueba después.

DALIA: Si el sistema inventa la mayoría de los criterios, ¿no se está evaluando contra sí mismo?

JORGE: Es un riesgo real, y está declarado. La cobertura del cien por ciento es nominal. Lo que mitiga el riesgo es que Loom marca los supuestos y no deja avanzar la revisión hasta que una persona los confirma. Y la recomendación de la tesis es reportar por separado los criterios explícitos y los inferidos, y que los inferidos pasen por una persona. Por eso PI uno se califica como respuesta parcial.

DALIA: Vamos a PI dos, la del experimento. ¿Cómo se diseñó?

JORGE: Se tomaron los veintinueve Pull Requests de las dos corridas y cada uno se revisó dos veces con el mismo modelo, claude-sonnet-5: una vez con la historia, sus casos y la arquitectura, y otra solo con el diff. Eso da cincuenta y ocho revisiones y ciento setenta y siete observaciones: ochenta y cinco con contexto y noventa y dos solo con el diff.

DALIA: ¿Quién decidió si una observación era buena?

JORGE: Un segundo modelo, claude-opus-5-5, distinto del revisor. Calificó a ciegas, sin saber de qué condición venía cada observación, con una rúbrica de cuatro categorías escrita antes: relevante y correcta, relevante pero mal sustentada, ruido o falsa.

DALIA: ¿Hubo algún problema en la ejecución?

JORGE: Uno, y habla bien del rigor. La primera ejecución con contexto se descartó porque tomó de la base de datos un paquete que ya traía las observaciones de la revisión original. Se detectó al armar la hoja de calificación, antes de calificar, y la condición se repitió con el paquete reconstruido desde el historial del repositorio de control.

DALIA: ¿Y el resultado?

JORGE: El contexto no aumentó la relevancia. Con contexto, el treinta y dos punto nueve por ciento de las observaciones fueron relevantes; solo con el diff, el treinta punto cuatro. La prueba de Wilcoxon dio p igual a uno. Con el criterio estricto, contando solo las relevantes y correctas, fue veintiocho punto dos contra veintidós punto ocho por ciento, con p igual a cero punto cuarenta y siete. No hay diferencia significativa.

DALIA: Pero hay más observaciones relevantes con contexto, ¿no?

JORGE: No. Hubo veintiocho relevantes en cada condición. La proporción sube con contexto solo porque esa condición hizo menos observaciones. Comparando Pull Request por Pull Request, con contexto salió mejor en siete, peor en siete e igual en quince. Y hay un dato duro: cerca de dos de cada tres observaciones fueron ruido o falsas, con contexto y sin él.

DALIA: Entonces, ¿el contexto no sirve?

JORGE: Sirve, pero de otra manera: cambia qué encuentra la revisión. Solo con contexto la revisión puede comprobar el cambio contra los criterios de aceptación: hubo trece observaciones de ese tipo y seis fueron relevantes. Sin contexto, cero, porque el diff no contiene los criterios. Además, entre las dos revisiones hubo cuarenta y siete hallazgos relevantes distintos, y diecinueve de los veintiocho de cada condición no tienen equivalente en la otra. Las dos revisiones se complementan más de lo que se sustituyen.

DALIA: ¿Algo que haya salido a favor de la revisión sin contexto?

JORGE: Sí, la seguridad. Sin contexto encontró más problemas de seguridad relevantes, doce frente a cinco, aunque con más ruido: necesitó veinte observaciones para llegar a doce relevantes, mientras que las cinco de la otra condición fueron todas relevantes. La tesis no explica la causa; lo honesto es decir eso y que es otra razón para usar las dos revisiones juntas.

DALIA: ¿Y cuál es el gran límite de PI dos?

JORGE: Que calificó un modelo de la misma familia que el revisor, con los sesgos que describe el marco teórico. Por eso la respuesta es preliminar. Falta que una persona califique a ciegas las ciento setenta y siete observaciones, y que una segunda persona permita medir el acuerdo.

DALIA: Vamos a PI cinco, la exploratoria. ¿Qué defectos solo aparecen al ejecutar?

JORGE: Este es el hallazgo más sólido del trabajo. En la primera corrida, los dos fallos de las pruebas de humo pedían una bitácora de auditoría visible para el administrador, y eso no apareció en ninguna de las sesenta y seis observaciones de las doce revisiones. En la segunda, las pruebas de humo encontraron nueve omisiones, otra vez entre ellas la auditoría del administrador. Y la integración continua detuvo dos paquetes con pruebas en rojo; uno de ellos ya lo había aprobado la revisión.

DALIA: ¿Cuál es la lección?

JORGE: Que la revisión de código, por sí sola, deja pasar defectos, y que las comprobaciones por ejecución los atrapan. Leer el código, aun con contexto, no sustituye compilarlo, probarlo y ejecutarlo en un ambiente desplegado. Por eso Loom no fusiona si la integración continua no está en verde y cierra cada historia con pruebas de humo. Como es exploratoria y son dos proyectos, se presenta como respuesta parcial: no alcanza para generalizar.

DALIA: Queda PI tres: ¿generaliza a otro dominio?

JORGE: Las skills funcionaron sin cambios en el segundo proyecto, que tenía otro dominio y otro stack. Pero la plataforma tuvo que soltar cuatro supuestos que venían del primer proyecto.

DALIA: ¿Cuáles?

JORGE: Uno: que el backend y el frontend viven en la raíz del repositorio. En el segundo proyecto no era así y el release automático falló; se corrigió buscando también en carpetas como apps, packages y services. Dos: que la base de datos llega en variables sueltas y en formato JDBC; el backend no arrancó, y se corrigió pasando una variable DATABASE_URL como secreto. Tres: que el rol de un caso de prueba coincide con el nombre de una cuenta; eso bloqueó treinta y tres de treinta y cinco casos de una historia, y se corrigió creando una cuenta por actor de cada rol. Y cuatro: que la compuerta de compilación encuentra el proyecto de cada capa en la raíz; por eso la compuerta no se ejecutó en el segundo proyecto, y ese supuesto sigue abierto.

DALIA: ¿Entonces cómo se responde PI tres?

JORGE: Como respuesta parcial. El flujo completó el ciclo en otro dominio y otro stack sin cambiar ninguna skill, pero hubo que corregir tres supuestos de la plataforma y queda uno abierto. La lección es que las pruebas y la infraestructura deben adaptarse a la forma del código que se genera, y no al revés.

DALIA: ¿Y PI cuatro?

JORGE: Sin respuesta. El cambio de proveedor sí funciona por configuración, con Claude por API, Claude por CLI y Gemini, pero la comparación de calidad, tiempo y costo en condiciones equivalentes no se ejecutó. En resumen, como lo dice la tesis: PI uno, tres y cinco, parciales; PI dos, preliminar; PI cuatro, sin respuesta. En el último episodio vemos las conclusiones, los objetivos, las recomendaciones y las preguntas difíciles del jurado.
