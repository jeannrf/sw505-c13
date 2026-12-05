# sw505-c13 – Calculadora

Proyecto del laboratorio *Herramientas de Construcción de Software* (SW505).

## Estructura

```
src/calculadora.py         Funciones: suma, resta, multiplica, division, calcular
tests/test_calculadora.py  Pruebas con pytest
build.sh                   Pipeline: instalar → probar → analizar → documentar
docs/api/                  Documentación generada con pdoc
docs/diseno.md             Documento de diseño (escrito a mano)
evidencia/                 Salidas del análisis estático
respuestas.md              Respuestas del laboratorio
```

## Uso

```bash
./build.sh
```

O paso a paso:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
pylint src
pdoc src/calculadora.py -o docs/api
```
