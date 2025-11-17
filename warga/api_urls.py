from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WargaViewSet, PengaduanViewSet

router = DefaultRouter()
router.register('warga', WargaViewSet)
router.register('pengaduan', PengaduanViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
