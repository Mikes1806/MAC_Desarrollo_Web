import requests
import os
from dotenv import load_dotenv

load_dotenv()

class GameAPI:

    def __init__(self):
        self.api_key = os.getenv("RAWG_API_KEY")

    def buscar_portada(self, nombre_juego):

        url = "https://api.rawg.io/api/games"

        params = {
            "key": self.api_key,
            "search": nombre_juego
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:

            data = response.json()

            resultados = data.get("results")

            if resultados:
                return resultados[0]["background_image"]

        return None