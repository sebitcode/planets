import requests
from celery import shared_task

from planets.locations.models import Climate
from planets.locations.models import Planet
from planets.locations.models import Terrain

SWAPI_URL = "https://swapi-graphql.netlify.app/.netlify/functions/index"


@shared_task()
def load_planets():
    """Download planets from SWAPI GraphQL and store them in DB."""

    query = """
    query {
      allPlanets {
        planets {
          name
          population
          terrains
          climates
        }
      }
    }
    """

    try:
        response = requests.post(
            SWAPI_URL,
            params={"query": query},
            timeout=10,   # 👈 esto elimina el warning S113
        )
    except requests.Timeout:
        raise Exception("Timeout while calling SWAPI")

    if response.status_code != 200:
        raise Exception(f"SWAPI error: {response.text}")

    data = response.json()["data"]["allPlanets"]["planets"]

    Planet.objects.all().delete()

    for p in data:
        planet = Planet.objects.create(
            name=p["name"],
            population=p["population"] or None,
        )

        for c in p["climates"] or []:
            climate_obj, _ = Climate.objects.get_or_create(name=c)
            planet.climates.add(climate_obj)

        for t in p["terrains"] or []:
            terrain_obj, _ = Terrain.objects.get_or_create(name=t)
            planet.terrains.add(terrain_obj)

    return True
