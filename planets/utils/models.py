from django.db.models import DateTimeField
from django.db.models import Model
from django.utils import timezone


class BaseModel(Model):
    created_at = DateTimeField(default=timezone.now, editable=False)
    updated_at = DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["-created_at"]  # Orden por defecto
        get_latest_by = "created_at" # Devuelve el mas reciente
