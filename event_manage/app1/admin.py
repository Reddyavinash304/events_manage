# admin.py
from django.contrib import admin
from .models import *

# Register your models here.


class EventCategoryAdmin(admin.ModelAdmin):
    list_display=['name', 'description', 'image']

admin.site.register(EventCategory,EventCategoryAdmin)

admin.site.register(Organizer)
admin.site.register(Event)
admin.site.register(UserProfile)
admin.site.register(Registration)
admin.site.register(Payment)


class EventBookingAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'guests', 'event', 'booked_at']
    list_filter = ['event', 'booked_at']
    search_fields = ['full_name', 'email', 'phone']

admin.site.register(EventBooking, EventBookingAdmin)
