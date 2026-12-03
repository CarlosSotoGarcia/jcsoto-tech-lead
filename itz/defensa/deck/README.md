# Deck de la defensa (Claude Artifacts · Slides)

Fuente del deck publicado en https://claude.ai/artifact/YNHCpJBrMyJB446PPfNnoC (privado del autor).

- `slides_orig/` — las diapositivas tal como se escriben, sin íconos ni notas al pie. **Se edita aquí.**
- `generar_deck.py` — lee `slides_orig/` y escribe `project/slides/`: marca con ⓘ la primera aparición de cada término del
  glosario (no en títulos, portada ni cierre), agrega la nota al pie con sus definiciones cortas (máximo unos 290
  caracteres; si no caben, quita los términos menos necesarios) y añade las definiciones largas a las notas del orador.
  Las diapositivas `glosario-1` y `glosario-2` se copian tal cual.
- `project/` — lo que se publica: `deck.css`, `deck.json` (orden y secciones) y `slides/`. Se publica con `publish_files`
  (modo patch, `as` = `project/...`).
- `revisar_deck.py` — renderiza cada diapositiva imitando el visor y avisa de textos encimados o desbordados. Necesita
  Playwright: `PYTHONIOENCODING=utf-8 loom/backend/.venv/Scripts/python.exe revisar_deck.py [ids]`. Las imágenes
  `/_blob/...` no cargan en local (se ven como barras negras).

El visor de Slides no tiene hover: los tooltips no funcionan, por eso las definiciones van en la nota al pie.
El video de la demo es `../video/demo-loom-e1c-deck.mp4`, subido como asset del artifact.
