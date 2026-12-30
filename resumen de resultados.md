# Resumen de resultados

Datos de los CSV que exporta Locust al terminar cada prueba (fila `Aggregated`). Tiempos en ms; RPS es la media de toda la prueba.

| Prueba | Usuarios | Peticiones | Fallos | % fallos | p50 | p95 | p99 | Máximo | RPS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base con localhost | 10 | 146 | 0 | 0,0 | 2000 | 2100 | 2100 | 2086 | 2,4 |
| Base | 10 | 293 | 0 | 0,0 | 4 | 5 | 8 | 17 | 4,9 |
| Estrés | 500 | 13970 | 0 | 0,0 | 9 | 31 | 84 | 133 | 232,8 |
| R1 base | 10 | 290 | 16 | 5,5 | 4 | 5 | 15 | 32 | 4,9 |
| R1 estrés | 500 | 14024 | 716 | 5,1 | 10 | 40 | 90 | 130 | 233,7 |
| R1 extrema | 1500 | 28806 | 11195 | 38,9 | 64 | 4700 | 13000 | 13167 | 478,4 |
| R3 estrés | 500 | 14045 | 0 | 0,0 | 8 | 29 | 78 | 204 | 234,0 |
| R3 extrema | 1500 | 26457 | 5217 | 19,7 | 71 | 4800 | 16000 | 17144 | 438,8 |

Locust redondea los percentiles altos (2086 ms cuenta como 2100), por eso alguno supera al máximo.

## Errores observados

| Prueba | Error | Ruta | Veces |
|---|---|---|---:|
| R1 base | HTTP 500 ante entrada inválida | inválido | 16 |
| R1 estrés | HTTP 500 ante entrada inválida | inválido | 716 |
| R1 extrema | `OSError 10048` (sin puertos locales libres) | pequeño | 8136 |
| R1 extrema | `OSError 10048` | grande | 2179 |
| R1 extrema | HTTP 500 ante entrada inválida | inválido | 880 |
| R3 extrema | `OSError 10048` | pequeño | 4185 |
| R3 extrema | `OSError 10048` | grande | 1032 |

En el resto de pruebas de la tabla no hubo errores.

**Limitación.** `locustfile_r1.py` marca como correcta una petición inválida que ni siquiera llega a conectar (`status_code` 0). Por el tamaño medio de respuesta, fueron 521 en R1 extrema y 298 en R3 extrema. Contándolas, los fallos serían del 40,7 % y del 20,8 %. En las pruebas de 10 y 500 usuarios no ocurre.

## Conclusiones

- Con la carga del enunciado (500 usuarios) el servicio no se degrada: 0 fallos y p95 de 31 ms.
- La degradación aparece entre 500 y 1500 usuarios.
- Cuello de botella probable: la gestión de conexiones (una conexión TCP nueva por petición agota los puertos dinámicos de Windows), no el cálculo del factorial. Es una hipótesis: falta repetir la prueba con Locust en otra máquina.
- R3 elimina los HTTP 500 y reduce los errores 10048 de 10315 a 5217, pero no mejora la latencia en la prueba extrema.
