import re
from rest_framework import serializers
from .models import Employee, Assignment


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'


class AssignmentSerializer(serializers.ModelSerializer):
    employee_fio = serializers.CharField(source='employee.fio', read_only=True)

    class Meta:
        model = Assignment
        fields = [
            'id', 'employee', 'employee_fio', 'address',
            'order_number', 'start_date', 'end_date',
            'cabinet', 'organization', 'phone', 'created_at'
        ]
        read_only_fields = ['created_at']

    def validate_order_number(self, value):
        value = value.strip()
        if not re.match(r'^[a-zA-Zа-яА-Я0-9\-/]+$', value):
            raise serializers.ValidationError(
                "Номер приказа может содержать только буквы, цифры, дефис и дробь."
            )
        qs = Assignment.objects.filter(order_number=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError(
                "Приказ с таким номером уже существует."
            )
        return value

    def validate_cabinet(self, value):
        if value:
            value = value.strip()
            if len(value) > 10:
                raise serializers.ValidationError("Номер кабинета не более 10 символов.")
            if not re.match(r'^[a-zA-Zа-яА-Я0-9]+$', value):
                raise serializers.ValidationError("Кабинет: только буквы и цифры.")
        return value

    def validate_address(self, value):
        return value.strip()

    def validate(self, data):
        for k, v in data.items():
            if isinstance(v, str):
                data[k] = v.strip()

        start_date = data.get('start_date')
        end_date = data.get('end_date')
        employee = data.get('employee')

        if start_date and end_date:
            if start_date >= end_date:
                raise serializers.ValidationError({
                    'start_date': "Дата начала должна быть раньше даты конца. Минимум 1 день."
                })

        if employee and start_date and end_date:
            qs = Assignment.objects.filter(
                employee=employee,
                start_date__lt=end_date,
                end_date__gt=start_date,
            )
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            conflict = qs.first()
            if conflict:
                raise serializers.ValidationError({
                    'employee': (
                        f"Внимание! Сотрудник {employee.fio} уже находится на аудите "
                        f"по адресу «{conflict.address}» в этот период."
                    )
                })

        return data