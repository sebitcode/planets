from rest_framework import serializers

from planets.locations.models import Climate
from planets.locations.models import Planet
from planets.locations.models import Terrain


class ClimateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Climate
        fields = ["id", "name", "created_at", "updated_at"]


class TerrainSerializer(serializers.ModelSerializer):
    class Meta:
        model = Terrain
        fields = ["id", "name", "created_at", "updated_at"]


class PlanetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Planet
        fields = [
            "id",
            "name",
            "population",
            "terrains",
            "climates",
            "created_at",
            "updated_at",
        ]
