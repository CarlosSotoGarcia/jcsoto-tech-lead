# Preguntas probables del jurado y cómo responderlas

Para repasar antes de la defensa (11 de diciembre de 2026). Cada respuesta cita el apartado de la tesis v05 que la
respalda. La regla: responder con lo que dice la tesis, reconocer el límite sin rodeos y decir qué haría falta para
cerrarlo.

## 1. ¿Por qué la tesis no tiene hipótesis?

**Respuesta corta:** porque es una investigación de ciencia del diseño. Se construye un artefacto y se evalúa su
utilidad con preguntas de investigación; no se contrasta una hipótesis.

- El enfoque está en el apartado 4.1.1 (Hevner et al.). La guía del ITZ marca hipótesis y variables (1.6 y 1.7) como
  «si es pertinente».
- Hasta la v04 hubo tres hipótesis, pero repetían tres de las preguntas y ninguna podía comprobarse con la evidencia
  reunida. Se quitaron en la v05 a sugerencia de la directora (ADR-0093).
- El análisis estadístico del experimento C (Wilcoxon, prueba de signos, nivel de 0.05) se mantuvo como forma de
  responder PI2.

## 2. La pregunta general habla de «distintos proveedores de IA» y PI4 no tiene respuesta. ¿Entonces no se cumplió?

**Respuesta corta:** la arquitectura lo permite y se demostró que funciona; lo que falta es la comparación formal de
calidad y costo.

- La misma plataforma ejecutó corridas con Claude por API, Claude por CLI y Gemini sin cambiar ninguna skill, solo la
  configuración del Proyecto (6.1.1, PI4).
- La comparación en condiciones equivalentes (E3 con la API de Claude y E4 con la de Gemini) quedó configurada pero no se
  ejecutó: al momento de las corridas, la API de Anthropic no tenía saldo y la de Gemini tenía la facturación bloqueada
  (Tabla 5.1). Es trabajo futuro (6.3).
- No conviene minimizarlo: es el punto más débil y se reconoce así en 6.1.1.

## 3. ¿Quién calificó las observaciones del experimento C? ¿No es circular que una IA califique a otra?

**Respuesta corta:** sí, es el límite principal, y por eso PI2 se reporta como preliminar.

- Calificó `claude-opus-5-5`, a ciegas respecto de la condición y con una rúbrica de cuatro categorías escrita antes de
  evaluar (5.2.14, 4.1.7).
- Es de la misma familia que el revisor, con los sesgos que describe 2.10; no hay todavía una calificación humana para
  medir el acuerdo (4.1.9).
- La calificación por una persona, y por una segunda persona para medir el acuerdo, queda como trabajo futuro (6.3).
- Lo que sí es robusto: solo la revisión con contexto señaló incumplimientos de criterios de aceptación, y las dos
  revisiones encuentran hallazgos distintos (19 de 28 sin equivalente).

## 4. Dos proyectos y seis HUs, ¿alcanzan para generalizar?

**Respuesta corta:** alcanzan para mostrar que el flujo es viable de punta a punta en dos dominios y dos stacks; no
alcanzan para generalizar, y la tesis lo dice.

- La validez externa está declarada como limitada; un tercer proyecto de otro dominio la ampliaría (4.1.9).
- 5.2.16 enumera lo que las corridas no permiten concluir.

## 5. ¿Qué tan autónomo es Loom si una persona tuvo que intervenir?

**Respuesta corta:** la persona está en los puntos de decisión a propósito (arquitectura, supuestos, fusión). En E1c hubo
nueve intervenciones y **ninguna consistió en editar el código generado**.

- Seis se hicieron con acciones de Loom y tres fuera: fusionar el PR de despliegue, recrear la base de datos y sembrar
  cuentas de prueba (5.2.7, Tabla 5.5).
- Las tres de fuera tienen causa identificada y son corregibles en la plataforma.

## 6. Si el 70 % de los criterios los infirió el sistema, ¿no se está evaluando contra sí mismo?

**Respuesta corta:** es un riesgo real y está declarado. La cobertura del 100 % es nominal: dice que cada criterio tiene
un caso, no que los casos sean suficientes.

- 77 de los 110 criterios fueron inferidos (5.2.15).
- Las especificaciones marcan los supuestos y Loom bloquea la revisión hasta que una persona los confirma (anexo C).
- Recomendación de la tesis: separar criterios explícitos e inferidos, y que los inferidos pasen por una persona (6.2).
- La rúbrica de suficiencia de los casos queda como trabajo futuro.

## 7. ¿Cuánto tiempo y dinero ahorra frente a una persona?

**Respuesta corta:** la tesis no lo midió. Para la defensa se hizo una estimación posterior con COCOMO II sobre el código
real generado (ver [estimacion-esfuerzo-humano.md](estimacion-esfuerzo-humano.md)).

- Aun en el escenario más favorable a la persona, el código de E1c equivale a unas 287 horas (7 semanas) de un
  desarrollador experto y el de E3c a unas 605 horas (15 semanas). Loom lo produjo en 1.9 y 4.7 horas de proceso, más la
  supervisión de una persona, que no se midió.
- Aclarar siempre que es una estimación posterior a la tesis, con sus supuestos.

## 8. ¿Por qué cambió el modelo entre E1c y E3c? ¿No invalida la comparación?

**Respuesta corta:** sí limita la comparación, y la tesis lo reconoce. E1c corrió con `claude-sonnet-5` y E3c con
`claude-opus-5-5`; las diferencias en casos, paquetes y costo no se atribuyen solo al proyecto (5.1.4, 5.2.13).

## 9. ¿Qué pasa con la seguridad del código generado?

**Respuesta corta:** la revisión tiene una categoría de seguridad y sus observaciones se calificaron en el experimento C
(Tabla 5.15: 5 de 5 relevantes con contexto y 12 de 20 solo con el *diff*). No se hizo un análisis de seguridad dedicado,
como un escaneo estático o una prueba de penetración; sería trabajo futuro.

## 10. ¿Por qué no se ejecutó la compuerta de compilación en E3c?

**Respuesta corta:** la compuerta suponía que cada capa vive en la raíz del repositorio, y en E3c no era así. Es el
supuesto que sigue abierto (6.1.1, PI3).

## 11. ¿Qué aporta Loom frente a usar Copilot o Claude Code directamente?

**Respuesta corta:** esas herramientas parten de una instrucción o un issue y automatizan un tramo. Loom parte de la
historia de usuario y lleva el mismo contexto hasta la revisión, el despliegue y las pruebas de humo, con compuertas que no
dependen del modelo (Tabla 3.1).

## 12. ¿Se cumplieron los objetivos específicos?

**Respuesta corta:** la mayoría sí. Tres se cumplieron en parte y están declarados (6.1.2).

- Las skills de los objetivos 2 a 8 están implementadas.
- El 9 pedía solo diseñar la indexación multi-repositorio, sin desplegarla, y quedó en diseño.
- Cumplidos en parte:
  - el 1: fuente de HUs para Jira y Markdown, no para GitHub;
  - el 10: dos proyectos, los dos nuevos y con Jira;
  - el 11: métricas por skill y por paquete, no agregadas por HU.
- La plataforma suma capacidades que los objetivos no preveían: despliegue a Google Cloud, release automático, compuertas
  antes del Pull Request, corrección con el registro del CI y la pantalla de decisiones sobre supuestos.

## 13. ¿Lo usaría en un proyecto real? ¿Qué falta?

**Respuesta corta:** sí para proyectos nuevos y pequeños, con una persona en los puntos de decisión. Falta:

- probarlo sobre código existente;
- sembrar datos y cuentas de prueba automáticamente;
- cerrar el supuesto de la compuerta;
- la calificación humana de la revisión (6.3).
