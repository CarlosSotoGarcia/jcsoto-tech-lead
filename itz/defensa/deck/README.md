# Deck de la defensa (Claude Artifacts · Slides)

Fuente del deck publicado en https://claude.ai/artifact/YNHCpJBrMyJB446PPfNnoC (privado del autor).

- `slides_orig/` — las diapositivas tal como se escriben, sin íconos ni notas al pie. **Se edita aquí.**
- `generar_deck.py` — lee `slides_orig/` y escribe `project/slides/`: añade a las notas del orador las definiciones de
  los términos del glosario que aparecen en cada diapositiva. Las marcas ⁱ y la nota al pie con definiciones cortas
  están desactivadas (`PIE_DE_GLOSARIO = False`) desde el 2026-12-09, por observación del codirector: recargaban las
  diapositivas. Las diapositivas `glosario-1` y `glosario-2` se copian tal cual.
- Estilo: títulos nominales con el nombre de la sección de la tesis («Justificación», «PI1: cobertura…») y el capítulo
  en el rótulo superior; nada de frases-tesis como título, etiquetas de folleto («Para quién», «Qué aporta») ni
  construcciones del tipo «no es X, es Y». Redacción formal e impersonal, tomada de la tesis.
- `project/` — lo que se publica: `deck.css`, `deck.json` (orden y secciones) y `slides/`. Se publica con `publish_files`
  (modo patch, `as` = `project/...`).
- `revisar_deck.py` — renderiza cada diapositiva imitando el visor y avisa de textos encimados o desbordados. Necesita
  Playwright: `PYTHONIOENCODING=utf-8 loom/backend/.venv/Scripts/python.exe revisar_deck.py [ids]`.
  Las imágenes `/_blob/...` se sustituyen por su archivo local (tabla `BLOBS`); las capturas viven en
  `itz/tesis/evidencia/` (fuera de git), así que el render completo solo sale en esta máquina.

El visor de Slides no tiene hover: los tooltips no funcionan, por eso las definiciones van en la nota al pie.
El video de la demo es `../video/demo-loom-e1c-deck.mp4`, subido como asset del artifact.
