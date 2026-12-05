#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

echo "== [1/4] Instalar dependencias"
[ -d .venv ] || python3 -m venv .venv
source .venv/bin/activate
pip install -q -r requirements.txt

echo "== [2/4] Ejecutar pruebas"
pytest -v

echo "== [3/4] Análisis estático"
mkdir -p evidencia
pylint src | tee evidencia/pylint.txt
flake8 --max-complexity=5 src | tee evidencia/flake8.txt

echo "== [4/4] Generar documentación"
pdoc src/calculadora.py -o docs/api

echo "== Build OK"
