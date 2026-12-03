#!/bin/sh
# Recorta las capturas de E1c para el video y tapa lo que no es público
# (usuario de GitHub, URL del repositorio, URL del ambiente con el número de proyecto de GCP).
set -e
C=../../tesis/evidencia/corrida-E1c-2026-09-21/capturas
O=assets/capturas
r(){ ffmpeg -v error -y -i "$C/$2" -vf "$3" "$O/$1.png"; }
r s1a 01-proyecto-limpio-ruta-del-proyecto.png null
r s1b 02-fase1-seleccion-de-3-hus.png null
r s2a 03-fase1-en-ejecucion-panel-actividad.png null
r s2b 06b-HU-001-especificacion.png null
r s2c 07b-HU-001-casos-de-prueba.png null
r s3a 10-documento-de-arquitectura.png "drawbox=x=255:y=404:w=920:h=19:color=0x050d1a:t=fill"
r s3b 11-arquitectura-aprobada.png null
r s3c 14b-HU-001-paquetes-de-trabajo.png null
r s4a 27a-HU-001-PT-01-generar-codigo-en-ejecucion.png null
r s4b 27c-HU-001-PT-01-resultado-de-la-revision.png "crop=1210:600:230:0"
r s4c 27d-HU-001-PT-01-observaciones.png "crop=960:900:340:0"
r s5a 34-HU-003-PT-02-con-observaciones-y-ci-rojo.png "crop=1210:550:230:0"
r s5b 34b-HU-003-PT-02-corrigiendo-por-ci-rojo-y-observaciones.png "crop=1210:550:230:0"
r s5c 34e-HU-003-PT-02-tras-la-correccion.png "crop=1210:530:230:0"
r s5d 35c-HU-003-PT-02-fusionado.png "crop=1210:525:230:0"
r s6a 41-ruta-tras-el-release.png null
r s6b 42b-HU-001-smoke-en-ejecucion.png null
r s6c 42f-HU-001-resultado-del-smoke-testing-completo.png "drawbox=x=310:y=416:w=520:h=28:color=0x0a1a30:t=fill,crop=1115:660:265:340"
