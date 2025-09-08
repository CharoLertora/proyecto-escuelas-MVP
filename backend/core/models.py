from django.db import models
from django.contrib.auth.models import AbstractUser

class ZoneSchool(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name
    
class School(models.Model):
    id_school = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=255)
    zone = models.ForeignKey(ZoneSchool, on_delete=models.CASCADE, related_name="schools")

    def __str__(self):
        return self.name
    
class Operator(models.Model):
    dni = models.BigIntegerField(primary_key=True, unique=True)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Incident(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True) # Puede quedar vacío si lo dejo en blanck true
    images = models.JSONField(blank=True, null=True) # ESto hay que cambiarlo, esto permite que sea nulo y no queremos que sea nulo.
    created_at = models.DateTimeField(auto_now_add=True)
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name="incidents")
    operator = models.ForeignKey(Operator, on_delete=models.SET_NULL, null=True, blank=True, related_name="incidents") # Un incidente puede existir sin un operador asociado

    def __str__(self):
        return f"{self.title} ({self.school.name})"
    
class CustomUser(AbstractUser):
    ADMIN = 'admin'
    OPERARIO = 'operario'

    ROLE_CHOICES = [
        (ADMIN, 'Administrador'),
        (OPERARIO, 'Operario'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=OPERARIO)
    school = models.ForeignKey(School, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"