# Preparación editorial: soporte y divergencia KL

**Autor del proyecto:** Andrés Germán García. Esta nota y la copia propuesta se preparan para revisión; los archivos originales se conservan.

## Hallazgo reproducible

En `src/diagnostico_logs.py`, el tratamiento de `D_KL(D_N || D_F)` devuelve infinito si el corte es mayor que μ−3σ, pero para cortes menores o iguales calcula una integral parcial y la limita inferiormente a cero. Para una normal no degenerada y cualquier corte finito, la distribución natural tiene masa positiva por debajo del corte, donde la distribución truncada tiene densidad cero. Por ello la divergencia dirigida `D_KL(D_N || D_F)` es infinita para todo corte finito, independientemente de cuán pequeña sea la masa excluida.

Comprobación de la versión base: μ=0, σ=1 y cortes −4 y −3 devolvieron 0, mientras que corte −2 devolvió infinito. La copia `diagnostico_logs_corregido.py` rechaza parámetros no finitos y devuelve infinito para todo corte finito con supervivencia positiva; no cambia el archivo original. Para curvas finitas pueden considerarse otras cantidades, pero no deben etiquetarse como esta divergencia dirigida sin definirlas y justificarlas.

Ejecutar `python -m unittest -v preparacion_publicacion.test_soporte` desde la raíz. Para el script completo se requieren NumPy, pandas y Pillow. La prueba verifica esta propiedad y el dominio; no valida las demás aplicaciones ni la simulación de control.

## Siguientes revisiones

- Precisar qué representa R en `I(R;F)>0`: que un filtro sea informativo sobre R no demuestra por sí mismo dependencia entre dos componentes de R.
- Comparar las afirmaciones del README con la evidencia para cada dominio, sin presentar una simulación sintética como validación forense o regulatoria.
- Completar citas y condiciones de atribución en el borrador `master_paper/DRAFT.md`.
- Revisar resultados extremos y estabilidad numérica de la normal truncada.

Base consultada: commit `e13885bcf77c97aca01bcfbef7d5a060e0bc7673`; original `src/diagnostico_logs.py`, blob `dcb6a32b2cc86e9b694f1ac4b46e132106fde22e`.
