from django.contrib import admin
from .models import Employee, Assignment


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'fio']
    search_fields = ['fio']


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee', 'address', 'order_number', 'start_date', 'end_date']
    search_fields = ['employee__fio', 'address', 'order_number']
    list_filter = ['start_date', 'end_date']