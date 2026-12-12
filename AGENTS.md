# AGENTS.md

Instrucciones para asistentes de IA (Claude Code, GitHub Copilot y otros) que trabajen en este repositorio.

## Qué es este proyecto

Material educativo en español: la guía **"Testea como un profesional: pytest de cero a agentes con LLM"** (`guia-testing-pytest.md`), con un ejercicio práctico y su solución. Enseña pytest, el ciclo Rojo → Verde → Refactor (TDD), especificaciones con criterios de aceptación (SDD) y testing de código que usa LLM.

El repositorio es una **plantilla de GitHub**: cada lector crea su propia copia y resuelve el ejercicio en una rama `mi-solucion`.

## Estructura

| Ruta                     | Contenido                                                                 |
| ------------------------ | ------------------------------------------------------------------------- |
| `guia-testing-pytest.md` | La guía                                                                   |
| `README.md`              | Portada del repositorio, para el lector                                   |
| `ejercicio/`             | Código a probar (`src/`) y tests por escribir (`tests/`, empiezan en rojo) |
| `ejemplo/`               | La solución: mismo `src/`, tests resueltos                                |
| `assets/`                | Logos y vista previa social                                               |

`ejercicio/` y `ejemplo/` son proyectos independientes: cada uno tiene su `pytest.ini`, `requirements.txt` y `conftest.py`.

## Comandos

Ejecutar siempre desde la carpeta del proyecto correspondiente:

```bash
cd ejemplo   && python -m pytest    # esperado: 17 passed, 1 skipped
cd ejercicio && python -m pytest    # esperado al inicio: 14 failed, 1 skipped
python -m pytest -m "not integracion"   # excluye el test que llama al LLM real
```

El test de integración se salta sin `API_KEY`: es lo esperado.

## Si estás ayudando a un lector a resolver el ejercicio

- El objetivo es que **el lector aprenda a escribir tests**. Guíalo con preguntas y pistas (qué comportamiento verifica el docstring, qué herramienta de pytest usar, qué sección de la guía leer) en lugar de escribir la solución completa, salvo que la pida explícitamente.
- Cada test de `ejercicio/tests/` tiene un docstring que describe el comportamiento a verificar. El `pytest.fail("TODO: escribir este test")` se reemplaza por el test real.
- No modifiques `ejercicio/src/`: el código a probar es correcto; el ejercicio consiste en escribir los tests.
- Recuérdale ver el test fallar antes de confiar en él (ver "Comprueba que tu test detecta errores" en `ejercicio/README.md`).

## Si estás manteniendo la guía

- **Los tests de `ejercicio/tests/` son el enunciado:** no los completes. Deben seguir fallando con `pytest.fail("TODO: ...")` hasta que el lector los escriba.
- **El código debe coincidir en tres lugares:** los ejemplos de la guía, `ejemplo/` y `ejercicio/`. Si cambias uno, actualiza los otros y verifica que `ejemplo/` siga en `17 passed, 1 skipped` y `ejercicio/` en `14 failed, 1 skipped`. `ejercicio/src/` y `ejemplo/src/` deben ser idénticos.
- **Las salidas de pytest que muestra la guía deben ser reales:** si cambias un ejemplo, ejecuta el código y copia la salida verdadera.
- **Títulos consistentes:** la guía, el `README.md` principal y `assets/social-preview.png` usan el mismo título y subtítulo. Si cambian, actualiza los tres.
- Los README de `ejercicio/` y `ejemplo/` enlazan a la guía con rutas relativas (`../guia-testing-pytest.md`); si mueves archivos, corrige los enlaces.

## Estilo

- Todo en **español**: textos, nombres de funciones, variables y tests (`test_dividir_por_cero_lanza_error`), comentarios y mensajes de commit.
- Escribe para alguien que programa en Python pero es nuevo en testing: frases claras, ejemplos concretos y sin jerga innecesaria.
- Tests con nombres descriptivos y, cuando ayude, el patrón AAA (Arrange – Act – Assert).
- Python 3.10 o superior; pytest 7 o superior (se usa `pythonpath` en `pytest.ini`).
