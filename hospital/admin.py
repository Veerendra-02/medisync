from django.contrib import admin
from .models import Department, Doctor, Patient, Appointment

# This makes your tables visible and editable in the admin dashboard
admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)