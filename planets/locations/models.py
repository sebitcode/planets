from django.db import models

from planets.utils.models import BaseModel


class Climate(BaseModel):
    name = models.CharField(max_length=100, default="")

    def __str__(self):
        return self.name or ""

class Terrain(BaseModel):
    name = models.CharField(max_length=100, default="")

    def __str__(self):
        return self.name or ""

class Planet(BaseModel):
    name = models.CharField(max_length=100, default="")
    population = models.PositiveIntegerField(null=True, blank=True)
    terrains = models.ManyToManyField(Terrain, related_name="planets")
    climates = models.ManyToManyField(Climate, related_name="planets")
