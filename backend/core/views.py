from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Incident, Operator, School, CustomUser
from .serializers import IncidentSerializer, OperatorSerializer, SchoolSerializer, UserSerializer
from .permissions import IsAdminUserRole, IsOperarioUserRole


class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminUserRole]

class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [IsAuthenticated, IsAdminUserRole]

class OperatorViewSet(viewsets.ModelViewSet):
    queryset = Operator.objects.all()
    serializer_class = OperatorSerializer
    permission_classes = [IsAuthenticated, IsAdminUserRole]

class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    permission_classes = [IsAuthenticated]

"""  def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Incident.objects.all()
        elif user.role == 'operario':
            return Incident.objects.filter(escuela=user.escuela)
        return Incident.objects.none()
 """