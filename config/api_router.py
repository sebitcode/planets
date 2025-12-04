from django.conf import settings
from rest_framework.routers import DefaultRouter
from rest_framework.routers import SimpleRouter

from planets.locations.api.views import ClimateViewSet
from planets.locations.api.views import PlanetViewSet
from planets.locations.api.views import TerrainViewSet
from planets.users.api.views import UserViewSet

router = DefaultRouter() if settings.DEBUG else SimpleRouter()

router.register("users", UserViewSet)
router.register("planets", PlanetViewSet, basename="planet")
router.register("climates", ClimateViewSet, basename="climate")
router.register("terrains", TerrainViewSet, basename="terrain")


app_name = "api"
urlpatterns = router.urls
