from rest_framework import viewsets
from .models import Assignment, Employee
from .serializers import AssignmentSerializer, EmployeeSerializer
from .permissions import IsAdminOrReadOnly


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAdminOrReadOnly]


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.select_related('employee').all()
    serializer_class = AssignmentSerializer
    permission_classes = [IsAdminOrReadOnly]