# Canal de historias reales

Kit para producir videos de historias reales en estilo papel recortado (video largo de más de 8 minutos,
miniatura, 3 Shorts y metadatos). El manual completo para Claude está en `CLAUDE.md`.

```bash
./setup.sh
python3 tools/tts.py <historia>          # voz
python3 tools/preview.py <historia> 0.7  # vista previa
python3 tools/render.py <historia>       # escenas
python3 tools/ensamblar.py <historia>    # video final + capítulos
python3 historias/<historia>/miniatura.py
python3 tools/shorts.py <historia>       # 3 Shorts verticales
```
Las historias pendientes están en `historias.md`.
