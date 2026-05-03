from django.db import models


class Employee(models.Model):
    fio = models.CharField(max_length=255)

    def __str__(self):
        return self.fio

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"


class Assignment(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="assignments")
    address = models.CharField(max_length=255)
    order_number = models.CharField(max_length=50, unique=True)
    start_date = models.DateField()
    end_date = models.DateField()
    cabinet = models.CharField(max_length=10, blank=True, null=True)
    organization = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.fio} — {self.address}"

    class Meta:
        verbose_name = "Расстановка"
        verbose_name_plural = "Расстановки"