<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/snsi-horizontal-oscuro.png">
    <img src="../assets/snsi-horizontal-color.png" alt="SNSI – San Nicolás Servicios de Ingeniería" width="240">
  </picture>
</p>

# Solución: los tests en verde 🟢

Código completo de los ejemplos de la guía [*Testea como un profesional*](../guia-testing-pytest.md), listo para ejecutar. Es la **solución** del ejercicio de [`../ejercicio/`](../ejercicio/): úsala para comparar cuando termines o si te quedas atascado.

## Ejecutar

Desde esta carpeta (`ejemplo/`):

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt

pytest                        # todos los tests
pytest -m "not integracion"   # solo los rápidos
```

Resultado esperado: **17 passed, 1 skipped**. El test de integración se salta porque no hay `API_KEY` ni un SDK real configurado en `resumidor.crear_cliente()`.

## Qué archivo corresponde a cada sección

| Archivo                              | Sección de la guía                  |
| ------------------------------------ | ----------------------------------- |
| `pytest.ini`                         | 2.3, 4.3 y 9.6 – Configuración      |
| `tests/test_calculadora.py`          | 3, 5, 6 y 7 – Fundamentos y TDD     |
| `tests/test_fixtures.py`             | 8 – Fixtures                        |
| `tests/conftest.py`                  | 9.3 y 9.6 – LLM falso y `llm_real`  |
| `tests/test_agente.py`               | 9.4 – Un test por criterio          |
| `tests/test_resumidor.py`            | 9.5 – `monkeypatch` y `patch`       |
| `tests/integracion/test_llm_real.py` | 9.6 – Integración con el LLM real   |

## Practicar el ciclo Rojo → Verde

Para ver la fase roja de la sección 5, borra `dividir` de `src/calculadora.py` y ejecuta `pytest`: obtendrás el `ImportError` que muestra la guía. Vuelve a escribirla y los tests pasarán a verde.
