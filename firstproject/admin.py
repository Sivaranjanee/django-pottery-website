from django.contrib import admin

# Register your models here.
from .models import Register, Subscriber

admin.site.register(Register)
admin.site.register(Subscriber)