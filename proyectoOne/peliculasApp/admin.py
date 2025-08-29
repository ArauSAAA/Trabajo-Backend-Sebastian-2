from django.contrib import admin
from .models import Person

class PersonAdmin(admin.ModelAdmin):
    list_display = ("id","first_name", "last_name", "age")
    list_filter = ("last_name",)

# Register your models here.
admin.site.register(Person, PersonAdmin)                                  