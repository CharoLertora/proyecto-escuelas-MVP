from django.contrib import admin
from .models import ZoneSchool, School, Operator, Incident

admin.site.register(ZoneSchool)
admin.site.register(School) 
admin.site.register(Operator)
admin.site.register(Incident)
