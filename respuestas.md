# Respuestas – Laboratorio SW505

## Ejercicio 1

¿Por qué v0.1.0 y no v1.0.0?
Porque el 0 indica que el proyecto está en desarrollo y aún no es estable. v1.0.0 se usa para la primera versión estable y lista para producción.

## Ejercicio 2

Se creó la rama feature/suma, se implementó suma, se hizo commit y se integró a main con merge.

## Ejercicio 3

Merge
- Antes: main y feature/resta tienen commits separados.
- Después: las dos ramas se unen con un commit de merge y se ve la bifurcación.

Rebase
- Antes: main y feature/division tienen commits separados.
- Después: los commits de feature/division quedan encima de main, en una sola línea.

¿Cuál conserva mejor la historia real? Merge.

¿Cuál deja el historial más lineal? Rebase.

## Ejercicio 4

¿Por qué bisect es más eficiente?
Porque en cada paso descarta la mitad de los commits. Con 1000 commits bastan unas 10 pruebas.

## Ejercicio 5

¿Qué aporta blame al mantenimiento?
Muestra quién cambió cada línea, cuándo y en qué commit. Eso ayuda a entender por qué está ese código y a encontrar dónde apareció un error.

## Ejercicio 6

Las pruebas se ejecutaron con pytest -v (10 pasaron) y se automatizaron en build.sh.

## Ejercicio 7

Pseudopipeline
```
1. instalar:   pip install -r requirements.txt
2. probar:     pytest
3. analizar:   pylint src, flake8 src
4. documentar: pdoc src/calculadora.py -o docs/api
```

¿Qué falla primero si una prueba no pasa? La etapa 2 (probar). Ahí se detiene el pipeline y las demás etapas no se ejecutan.

## Ejercicio 8

¿Qué ocurre si b = 0? Se lanza ZeroDivisionError y el programa se cae.

¿Cómo lo resolverías? Validando el divisor antes de dividir:
```python
def division(a, b):
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b
```

## Ejercicio 9

¿Tiene complejidad innecesaria? Sí: tiene if anidados y else que no hacen falta.

Refactorización
```python
def calcular(x):
    if x <= 0:
        return 0
    if x > 10:
        return x * 2
    return x + 1
```

Observaciones del analizador (código original, nota 5.00/10):
- R1705: else innecesario después de return.
- C0116 / C0114: faltan docstrings.
- C901 (flake8): complejidad 3.

Después de refactorizar, la nota es 10.00/10.

## Ejercicio 10

Advertencia discutible: pylint dice que no puede importar src.calculadora en las pruebas, pero el import sí funciona. Es un falso positivo, así que se ignora.

¿Cuándo suprimir una advertencia y cuándo no? Se suprime cuando es un falso positivo o la regla no aplica en ese caso. No se suprime cuando señala un error real.

## Ejercicio 11

Se agregaron docstrings a todas las funciones de calculadora.py.

## Ejercicio 12

Párrafo de diseño:
La calculadora está formada por funciones simples e independientes, lo que facilita probarlas por separado. Los errores, como dividir entre cero, se manejan con excepciones para no devolver resultados falsos. El build sigue el orden instalar, probar, analizar y documentar.

¿Por qué lo escribe una persona? Porque la herramienta solo documenta qué hace el código. El porqué de las decisiones lo sabe quien diseñó el sistema.

## Ejercicio 13

Orden correcto: crear rama → implementar → agregar pruebas → ejecutar build → revisar análisis → actualizar documentación → commit → etiquetar.

¿Qué pasaría si omites las pruebas? Los errores podrían llegar a la versión final sin que nadie lo note.

## Ejercicio 14

¿Cómo reducen estas herramientas el costo del defecto?
Las pruebas detectan el error rápido, bisect encuentra el commit culpable en pocos pasos y el pipeline evita que el error avance a la versión final.

## Preguntas de cierre

1. ¿Qué diferencia práctica hay entre merge y rebase?
Merge une las ramas y conserva la historia como ocurrió. Rebase reescribe los commits y deja la historia en línea recta.

2. ¿Por qué bisect es más eficiente que revisar el historial manualmente?
Porque hace una búsqueda binaria: cada prueba descarta la mitad de los commits.

3. ¿Qué ventaja tiene integrar análisis estático en el pipeline?
Detecta errores y malas prácticas automáticamente en cada cambio, sin ejecutar el programa.

4. ¿Qué parte de la documentación sí puede automatizarse y cuál no?
Se puede automatizar la documentación de funciones (parámetros y retornos). No se puede automatizar la de diseño (decisiones y su porqué).

5. ¿Por qué la automatización no reemplaza el criterio del constructor?
Porque las herramientas solo revisan lo que se les indica. Decidir qué probar, qué advertencias importan y cómo diseñar el sistema sigue dependiendo de una persona.
