from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from core.models import *

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Company Info', {'fields': ('employee_id', 'department')}),
    )

# Register your models here.
admin.site.register(User, CustomUserAdmin)
admin.site.register(Department)
admin.site.register(Asset)
admin.site.register(Project)
admin.site.register(Organization)
admin.site.register(MaintenanceLog)