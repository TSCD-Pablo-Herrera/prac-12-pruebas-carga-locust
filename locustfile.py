from locust import HttpUser, task, between
import random

class FactorialUser(HttpUser):
      wait_time = between(1, 3) # Intervalo entre tareas

      @task
      def calculate_factorial(self):

            number = random.randint(1, 10)
            response = self.client.get(f"/factorial?number={number}")
            if response.status_code == 200:

                  print(f"Solicitud exitosa: {response.json()}")
            else:

                  print(f"Error en la solicitud: {response.status_code}")
