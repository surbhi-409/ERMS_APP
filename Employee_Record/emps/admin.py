from django.contrib import admin
from .models import Employee

# admin.site.register(Employee)
@admin.register(Employee)
class Empadmin(admin.ModelAdmin):
    list_display=('employee_id','name','email','phone','department','designation','salary',
    'joining_date','address','is_active')
    search_fields=('employee_id','name','email','phone','department','designation','salary',
    'joining_date','address')
# Register your models here.
