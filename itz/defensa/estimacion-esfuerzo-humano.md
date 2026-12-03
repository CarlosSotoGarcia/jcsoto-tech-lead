# Esfuerzo humano equivalente a lo que generó Loom (análisis posterior a la tesis)

Preparado el 2026-12-02 para la defensa. **No forma parte de la tesis** (v05, ya aprobada) y se presenta como una
estimación posterior, con sus supuestos a la vista. Responde a la pregunta «¿cuánto le habría costado a una persona hacer
lo mismo?».

## Método

1. **Tamaño real del código generado.** Se contaron las líneas de código fuente (sin comentarios ni líneas en blanco) de
   los repositorios de las corridas E1c y E3c, en el commit del despliegue de cada corrida. Se excluyen `node_modules`,
   compilados y archivos de bloqueo. Para la estimación solo cuenta el **código de producción**; las pruebas y la
   configuración se excluyen (decisión conservadora: baja la estimación humana).
2. **Esfuerzo con COCOMO II.2000, modelo Post-Architecture** (Boehm et al., USC Center for Software Engineering, Model
   Definition Manual v2.1): `PM = A · KSLOC^E · ΠEM`, con `E = B + 0.01 · ΣSF`, A = 2.94, B = 0.91 y 152 horas por
   persona-mes.
   - **Escenario nominal:** factores de escala nominales (PREC 3.72, FLEX 3.04, RESL 4.24, TEAM 3.29, PMAT 4.68; E = 1.0997)
     y multiplicadores de esfuerzo nominales (1.00).
   - **Escenario más favorable a la persona:** factores de escala en Extra High (0.00; E = 0.91) y un equipo en el
     percentil 90 con 6 años o más de experiencia y herramientas maduras: ACAP 0.71, PCAP 0.76, PCON 0.81, APEX 0.81,
     PLEX 0.85, LTEX 0.84 y TOOL 0.78 (producto 0.197). Es la cota baja que admite el modelo.
3. **Costo de la persona:** persona-mes × salario bruto mensual de un desarrollador senior en México, entre 22,009 MXN
   (Indeed México, desarrollador senior, sep-2026) y 29,100 MXN (Payscale, full stack, 2026; 349,508 MXN anuales). Solo
   salario: no incluye prestaciones, cuotas patronales ni margen de una empresa.
4. **Lado de Loom:** tiempo de proceso sumado de las tablas de etapas del capítulo 5 (Tablas de etapas de E1c y E3c) y
   costo nocional del modelo informado por el CLI (Tabla de cifras principales). Conversión a pesos con el FIX de 17.4440
   MXN/USD (DOF, 28-jul-2026; último dato encontrado).

## Tamaño del código generado

| Corrida | Producción | Pruebas | Configuración | Archivos de producción |
|---|---|---|---|---|
| E1c (Java con Spring Boot y Angular) | 3,657 líneas | 5,157 líneas | 821 líneas | 99 |
| E3c (Node con NestJS y Prisma, React) | 8,304 líneas | 13,143 líneas | 1,044 líneas | 181 |

## Resultado

| Corrida | Escenario | Esfuerzo | Semanas de 40 h | Costo en salario (MXN) |
|---|---|---|---|---|
| E1c | Nominal | 12.2 PM = 1,860 h | 46.5 | 269,000 a 356,000 |
| E1c | Más favorable a la persona | 1.9 PM = 287 h | 7.2 | 41,500 a 54,900 |
| E3c | Nominal | 30.2 PM = 4,583 h | 114.6 | 664,000 a 877,000 |
| E3c | Más favorable a la persona | 4.0 PM = 605 h | 15.1 | 87,600 a 115,800 |

| Corrida | Tiempo de proceso de Loom | Costo nocional del modelo |
|---|---|---|
| E1c | 113 min (1.9 h) | 16.67 USD ≈ 291 MXN |
| E3c | 283 min (4.7 h) | 120.99 USD ≈ 2,111 MXN |

Lectura: aun en el escenario más favorable a la persona, el trabajo equivale a **7 y 15 semanas** de un desarrollador
experto, contra **horas** de proceso de Loom más la supervisión de una persona. La diferencia es de órdenes de magnitud
aunque se ajusten los supuestos.

## Lo que esta estimación no dice

- **La supervisión humana no está medida.** El tiempo de Loom es tiempo de proceso; no incluye a la persona que aprueba
  la arquitectura, confirma supuestos, espera el CI ni las tres intervenciones fuera de Loom (apartado 5.2.7). Por eso no se
  presenta una razón del tipo «N veces más rápido».
- **COCOMO cubre todo el ciclo de diseño a integración y prueba**, y fue calibrado con proyectos industriales; para
  aplicaciones pequeñas tiende a dar cifras altas. Por eso se muestra también el escenario más favorable.
- **El código generado por IA puede ser más extenso** que el que escribiría una persona para la misma funcionalidad; eso
  inflaría la estimación. Excluir las pruebas y la configuración compensa en parte.
- **Calidad no equivalente:** el código de Loom tuvo omisiones (2 y 9 casos fallidos en las pruebas de humo); una persona
  también las tendría, pero no se midió.
- El costo nocional del CLI no es una factura: las corridas usaron una suscripción.

## Fuentes

- Boehm, B. et al. *COCOMO II Model Definition Manual*, versión 2.1, USC Center for Software Engineering, 1995–2000:
  constantes (A = 2.94, B = 0.91, C = 3.67, D = 0.28), 152 h por persona-mes, Tabla 10 (factores de escala) y Tablas 26 a 32
  (ACAP, PCAP, PCON, APEX, PLEX, LTEX, TOOL). Copia consultada:
  https://www.rose-hulman.edu/class/cs/csse372/201310/Homework/CII_modelman2000.pdf
- Indeed México, salarios de desarrollador senior (actualizado al 12-sep-2026): https://mx.indeed.com/career/senior-developer/salaries
- Payscale, Full Stack Software Developer, México (2026): https://www.payscale.com/research/MX/Job=Full_Stack_Software_Developer/Salary
- Banxico / DOF, tipo de cambio FIX: https://www.banxico.org.mx/tipcamb/llenarTiposCambioAction.do?idioma=sp
- Tesis v05: apartados 5.2.1 a 5.2.13 (tiempos y costos de E1c y E3c) y 5.2.7 (intervenciones).
- Scripts del cálculo: [herramientas/contar_loc.py](herramientas/contar_loc.py) (uso: `python contar_loc.py <repo>...`) y [herramientas/cocomo.py](herramientas/cocomo.py).
