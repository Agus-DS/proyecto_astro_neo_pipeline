from typing import List, Dict, Any


def process_single_asteroid(asteroid_data: Dict[str,Any]) -> Dict[str,Any]:


    # Obtengo los datos de acercamiento
    approaches: List = asteroid_data.get("close_approach_data",[])
    first_approach: Dict[str, Any] = approaches[0] if approaches else {}

    #obtengo la velocidad, la limpio y me aseguro de que su valor exista
    velocity_str: str = first_approach.get("relative_velocity",{}).get("kilometers_per_hour",0.0)
    velocity: float = float(velocity_str) if velocity_str else 0.0

    return {"id": asteroid_data.get("id","Unknown"),
            "name": asteroid_data.get("name","N/A"),
            "diameter_max_km":asteroid_data.get("estimated_diameter",{}).get("kilometers",{}).get("estimated_diameter_max",0.0),
            "is_hazardous": asteroid_data.get("is_potentially_hazardous_asteroid",False),
            "velocity_kilometers_h": velocity }

def process_all_asteroids(raw_data: Dict[str,Any] ) -> list[Any]:
    
    # Obtengo los asteroides y las fechas para poder iterar
    neo_data: Dict[str,Any] = raw_data.get("near_earth_objects",{})
    asteroids_dates: List[str] = list(neo_data.keys())
    asteroids: List[Any] = []

    for date in asteroids_dates:
       for asteroid in neo_data.get(date,{}):
           asteroids.append(process_single_asteroid(asteroid))
    
    return asteroids



