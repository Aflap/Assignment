from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import TopupOrder

@admin.register(TopupOrder)
class TopupOrderAdmin(admin.ModelAdmin):
    list_display = ['game_uid', 'amount','payment_utr','payment_screenshot', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['game_uid', 'payment_utr']
