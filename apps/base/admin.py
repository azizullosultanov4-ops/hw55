from django.contrib import admin
from apps.base.models import Restaurant
# Register your models here.
@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['title','description','email','phone', 'locate','logo']
