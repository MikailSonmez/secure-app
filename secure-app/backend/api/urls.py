from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DocumentViewSet, run_algorithm

router = DefaultRouter()
router.register(r'documents', DocumentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('algorithms/', run_algorithm, name='run_algorithm'),
]