from locust import HttpUser, task, between
import random


class ConsultaLigera(HttpUser):
    """Usuario frecuente: factoriales pequenos (1-10). Peso 3."""
    weight = 3
    wait_time = between(1, 3)

    @task
    def factorial_pequeno(self):
        number = random.randint(1, 10)
        self.client.get(f"/factorial?number={number}", name="/factorial [pequeno]")


class CalculoPesado(HttpUser):
    """Usuario menos frecuente: factoriales grandes y entradas invalidas. Peso 1."""
    weight = 1
    wait_time = between(1, 3)

    @task(4)
    def factorial_grande(self):
        number = random.randint(500, 1500)
        self.client.get(f"/factorial?number={number}", name="/factorial [grande]")

    @task(1)
    def entrada_invalida(self):
        with self.client.get("/factorial?number=abc", name="/factorial [invalido]", catch_response=True) as r:
            if r.status_code >= 500:
                r.failure(f"HTTP {r.status_code} ante entrada invalida")
            else:
                r.success()  # un 400 es la respuesta correcta a una entrada invalida
