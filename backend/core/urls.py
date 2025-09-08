from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import SchoolViewSet, OperatorViewSet, IncidentViewSet

router = DefaultRouter()
router.register(r"schools", SchoolViewSet)
router.register(r"operators", OperatorViewSet)
router.register(r"incidents", IncidentViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
