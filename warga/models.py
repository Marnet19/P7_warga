from django.db import models

class Warga(models.Model):
    nama = models.CharField(max_length=100)
    alamat = models.TextField()
    tanggal_registrasi = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nama

class Pengaduan(models.Model):
    warga = models.ForeignKey(Warga, on_delete=models.CASCADE, related_name='pengaduan')
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField()
    tanggal = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.judul
