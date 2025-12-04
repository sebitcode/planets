from django.contrib import admin
from django.contrib import messages
from django.shortcuts import redirect
from django.urls import path
from django.utils.translation import gettext_lazy as _

from planets.locations.models import Climate
from planets.locations.models import Planet
from planets.locations.models import Terrain
from planets.locations.tasks import load_planets

# -----------------------
# Inlines M2M
# -----------------------

class PlanetTerrainInline(admin.TabularInline):
    model = Planet.terrains.through
    extra = 0
    verbose_name = _("Terrain")
    verbose_name_plural = _("Terrains")


class PlanetClimateInline(admin.TabularInline):
    model = Planet.climates.through
    extra = 0
    verbose_name = _("Climate")
    verbose_name_plural = _("Climates")


# -----------------------
# Admin principal
# -----------------------

@admin.register(Planet)
class PlanetAdmin(admin.ModelAdmin):
    list_display = ("name", "population", "created_at", "updated_at")
    change_list_template = "admin/planets/planet_changelist.html"
    inlines = [PlanetTerrainInline, PlanetClimateInline]

    # Para evitar mostrar el campo M2M repetido en el formulario
    exclude = ("terrains", "climates")

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("load-planets/", self.admin_site.admin_view(self.load_planets_action),
                 name="load-planets"),
        ]
        return custom_urls + urls

    def load_planets_action(self, request):
        load_planets()  # 👈 ejecuta la tarea Celery
        messages.success(request, "Planeta cargados.")
        return redirect("..")


@admin.register(Climate)
class ClimateAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")


@admin.register(Terrain)
class TerrainAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")
