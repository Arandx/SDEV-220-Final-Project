from django.contrib import admin
from .models import Cat, Diet, Medication, MedicalHistory

# Register your models here.
admin.site.register(Cat)
admin.site.register(Diet)
admin.site.register(Medication)
admin.site.register(MedicalHistory)
