from rest_framework import viewsets
from .models import Warga, Pengaduan
from .serializers import WargaSerializer, PengaduanSerializer

class WargaViewSet(viewsets.ModelViewSet):
    queryset = Warga.objects.all().order_by('-tanggal_registrasi')
    serializer_class = WargaSerializer

class PengaduanViewSet(viewsets.ModelViewSet):
    queryset = Pengaduan.objects.all().order_by('-tanggal')
    serializer_class = PengaduanSerializer
