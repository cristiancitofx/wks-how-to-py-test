<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/snsi-horizontal-oscuro.png">
    <img src="assets/snsi-horizontal-color.png" alt="SNSI – San Nicolás Servicios de Ingeniería" width="360">
  </picture>
</p>

# Testea como un profesional: pytest de cero a agentes con LLM

***Con TDD y SDD: escribe primero el test, deja que la especificación guíe el código***

¿Te ha pasado que cambias una línea de código y algo se rompe en otro lado
sin que te des cuenta? ¿O que tu agente con LLM funciona en la demo
y falla frente a un usuario real?

Los tests son la red de seguridad que te permite cambiar código **sin miedo**.
Esta guía te enseña a construirla paso a paso, escribiendo código real desde
el primer minuto.

## Así se ve un test

```python
def test_dividir_por_cero_lanza_error():
    with pytest.raises(ValueError, match="dividir por cero"):
        dividir(10, 0)
```

```text
$ pytest
======== 17 passed, 1 skipped in 0.12s ========
```

Diecisiete comprobaciones en una fracción de segundo. Cada vez que cambies
tu código, sabrás al instante si algo se rompió.

## Lo que serás capaz de hacer

- ✅ Escribir tests claros con `assert`, `pytest.raises`, `parametrize` y fixtures.
- 🔴🟢♻️ Trabajar con el ciclo **Rojo → Verde → Refactor**: primero el test, después el código.
- 📋 Convertir los criterios de aceptación de una especificación en tests.
- 🤖 Probar código que usa LLM **sin gastar un peso en la API** y sin depender del azar.

## Tu recorrido

| Paso | Qué haces                                                                  |
| ---- | -------------------------------------------------------------------------- |
| 1️⃣   | **Aprende** con la guía [*Testea como un profesional*](guia-testing-pytest.md) |
| 2️⃣   | **Practica** en [`ejercicio/`](ejercicio/): 14 tests te esperan en rojo 🔴 |
| 3️⃣   | **Llévalos a verde** 🟢 y compara con la [solución](ejemplo/)              |

## Empieza ahora

Solo necesitas Python 3.10 o superior y git.

**1. Consigue tu copia del repositorio.** Elige un camino:

| Camino                         | Para quién                                                     | Cómo                                                                                  |
| ------------------------------ | -------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| **Plantilla** (recomendado)    | Tienes cuenta en GitHub y quieres guardar tu progreso en la nube | Pulsa **Use this template → Create a new repository** y luego clona tu copia          |
| **Clonar directamente**        | Solo quieres practicar en tu computador                        | `git clone https://github.com/cristiancitofx/wks-how-to-py-test.git`                                                 |

**2. Prepara el ejercicio y crea tu rama de trabajo:**

```bash
cd ejercicio
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
git switch -c mi-solucion
pytest
```

Verás todo en rojo. Tu misión: ponerlo en verde. 🟢

El [README del ejercicio](ejercicio/README.md) explica cómo avanzar test a test, guardar tu progreso con commits y comparar con la solución.

## Licencia

Este proyecto se distribuye bajo la [licencia MIT](LICENSE): puedes usarlo, copiarlo y adaptarlo libremente, incluso en tus propios cursos, siempre que mantengas el aviso de autoría.
