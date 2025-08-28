from django.db import models

class Profil(models.Model):
    ism = models.CharField(max_length=100)
    yosh = models.IntegerField()
    sana = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.ism
    class Meta:
        verbose_name = 'Profil'
        verbose_name_plural = 'Profillar'


class Kurs(models.Model):
    nom = models.CharField(max_length=200)
    daraja = models.CharField(max_length=50)
    ustoz = models.CharField(max_length=100)
    narx = models.DecimalField(max_digits=10, decimal_places=2)
    chegirma = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'


class Izoh(models.Model):
    profil = models.ForeignKey(Profil, on_delete=models.CASCADE)
    kurs = models.ForeignKey(Kurs, on_delete=models.CASCADE)
    matn = models.TextField()
    sana = models.DateTimeField(auto_now_add=True)
    baho = models.IntegerField()

    def __str__(self):
        return f"{self.profil.ism} → {self.kurs.nom}"

    class Meta:
        verbose_name = 'Izoh'
        verbose_name_plural = 'Izohlar'

class Tanlangan(models.Model):
    kurs = models.ForeignKey(Kurs, on_delete=models.CASCADE)
    profil = models.ForeignKey(Profil, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.profil.ism} tanladi {self.kurs.nom}"
    class Meta:
        verbose_name = 'Tanlangan'
        verbose_name_plural = 'Tanlangalar'

class Xarid(models.Model):
    kurs = models.ForeignKey(Kurs, on_delete=models.CASCADE)
    profil = models.ForeignKey(Profil, on_delete=models.CASCADE)
    sana = models.DateTimeField(auto_now_add=True)
    holat = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.profil.ism} – {self.kurs.nom} ({self.holat})"

    class Meta:
        verbose_name = 'Xarid'
        verbose_name_plural = 'Xaridlar'