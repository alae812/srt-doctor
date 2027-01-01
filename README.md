# srt-doctor

Comprueba y repara archivos de subtítulos **SRT**: solapes, tiempos imposibles, líneas demasiado largas y lectura demasiado rápida. Python sin dependencias, MIT.

> English: checks and repairs SRT subtitles — overlaps, impossible timings, long lines and too-fast reading speed. Dependency-free Python, MIT.

## Uso

```bash
PYTHONPATH=src python3 -m srtdoctor examples/ejemplo.srt
PYTHONPATH=src python3 -m srtdoctor examples/ejemplo.srt --fix > reparado.srt
```

## Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Licencia

MIT — ver [LICENSE](LICENSE).
