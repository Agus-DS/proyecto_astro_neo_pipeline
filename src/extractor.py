import os 
import requests
from dotenv import load_dotenv
from typing import Dict, Any, Optional
from pathlib import Path 

env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

API_KEY : Optional [str] = os.getenv("NASA_API_KEY")
BASE_URL: str = "https://api.nasa.gov/neo/rest/v1/feed"

def fetch_asteroids_data(start_date: str, end_date: str) -> Dict[str,Any]:
    """
    Obtiene los datos de los asteroides en un rango de fechas.

    Args:
        start_date: Fecha de inicio (YYYY-MM-DD)
        end_date: Fecha de fin (YYYY-MM-DD)
    Return:
        Un diccionario con la respuesta JSON de la API.
    """

    params: Dict[str, str] = {
        "start_date" : start_date,
        "end_date": end_date,
        "api_key": API_KEY if API_KEY else "DEMO_KEY"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        # Levantamos el error si la respuesta no es 200 (OK)
        # Evitamos 'if response.status_code == 200' para no anidar código
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.HTTPError as e:
        if response.status_code == 403:
            print("Error 403: La API Key es inválida. Revisá el archivo .env")
        elif response.status_code == 429:
            print("Error 429: Te pasaste del límite de pedidos (Rate Limit).")
        else:
            print(f"Error HTTP: {e}")
        return {}
    except Exception as e:
        print(f"Error inesperado: {e}")
        return {}