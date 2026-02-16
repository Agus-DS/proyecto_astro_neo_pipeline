from src.extractor import fetch_asteroids_data
from src.transform import process_all_asteroids 
from typing import List, Dict, Any
import json

def run_pipeline() -> None:
    print("Iniciando pedido a la NASA...")
    
    # 1. Extracción (RANGO MÁXIMO 7 DÍAS)
    data: Dict[str, Any] = fetch_asteroids_data("2025-01-01", "2025-01-02")
    
    if not data:
        print("No se recibieron datos. Revisá tu API Key en el .env")
        return 

    print("¡Datos recibidos con éxito!")
    # Imprimimos solo un poco  para verificar
    print(json.dumps(data, indent=2)[:500]) 

    # 2. Trasnformamos los datos
    data_transformed: List[Dict[str,Any]] = process_all_asteroids(data)

    print(f"¡Transformación completada! Se procesaron {len(data_transformed)} asteroides.")
    
    # Imprimimos los primeros 4 para verificar la limpieza
    for ast in data_transformed[:4]:
        print(f"Asteroide: {ast['name']} | Vel: {ast['velocity_kilometers_h']} km/h | ¿Es peligroso?: {ast["is_hazardous"]} ")


if __name__ == "__main__":
    run_pipeline()