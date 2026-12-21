from django.contrib import admin
from .models import Service, Box, Order


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration')


@admin.register(Box)
class BoxAdmin(admin.ModelAdmin):
    list_display = ('name', 'kind')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('client', 'phone', 'start', 'box', 'service')
    list_select_related = ('box', 'service')
