from django.contrib import admin
from .models import Current_Balance,TrackingHistory,RequestLogs
# Register your models here.

admin.site.register(Current_Balance)
admin.site.register(TrackingHistory)
admin.site.register(RequestLogs)