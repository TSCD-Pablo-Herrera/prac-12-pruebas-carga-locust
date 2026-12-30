# Parámetros de ejecución

Herramienta: Locust 2.47.0 (Python 3.12.10), un solo proceso, en el mismo equipo que el servicio (Windows 11).

| Prueba | Fichero | Servicio | Usuarios | Spawn rate (usuarios/s) | Duración | Host |
|---|---|---|---:|---:|---:|---|
| Base con localhost | `locustfile.py` | original | 10 | 2 | 60 s | `http://localhost:5000` |
| Base | `locustfile.py` | original | 10 | 2 | 60 s | `http://127.0.0.1:5000` |
| Estrés | `locustfile.py` | original | 500 | 50 | 60 s | `http://127.0.0.1:5000` |
| R1 base | `locustfile_r1.py` | original | 10 | 2 | 60 s | `http://127.0.0.1:5000` |
| R1 estrés | `locustfile_r1.py` | original | 500 | 50 | 60 s | `http://127.0.0.1:5000` |
| R1 extrema | `locustfile_r1.py` | original | 1500 | 150 | 60 s | `http://127.0.0.1:5000` |
| R3 estrés | `locustfile_r1.py` | R3 | 500 | 50 | 60 s | `http://127.0.0.1:5000` |
| R3 extrema | `locustfile_r1.py` | R3 | 1500 | 150 | 60 s | `http://127.0.0.1:5000` |

- Los valores de base (10 usuarios, 2/s) y estrés (500 usuarios, 50/s) son los del enunciado. La duración no la fija el enunciado: se eligieron 60 s.
- Se usa `127.0.0.1` porque con `localhost` cada petición tardaba unos 2 s en este equipo.
- Espera entre tareas de cada usuario: `between(1, 3)` segundos en los dos ficheros.
- `locustfile_r1.py` define dos tipos de usuario:
  - `ConsultaLigera`, peso 3: factoriales de 1 a 10.
  - `CalculoPesado`, peso 1: factoriales de 500 a 1500 (tarea con peso 4) y entrada inválida `number=abc` (tarea con peso 1).
- Servicio R3: validación de la entrada (HTTP 400), caché `lru_cache` y HTTP/1.1 con keep-alive.
- Antes de cada prueba extrema se espera a que `netstat -an | grep -c TIME_WAIT` baje de 300.

## Cómo repetir una prueba

Con el servicio factorial en el puerto 5000:

```bash
pip install locust
locust                        # parte guiada (locustfile.py)
locust -f locustfile_r1.py    # R1, extrema y R3
```

En `http://localhost:8089` se introducen usuarios, ramp up, host y, en las opciones avanzadas, la duración. En la práctica se inició cada prueba con la petición que envía ese formulario:

```bash
curl -s -X POST http://localhost:8089/swarm -d "user_count=500&spawn_rate=50&host=http://127.0.0.1:5000&run_time=60s"
```
