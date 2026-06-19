from django.db import models

class Capteurs(models.Model):
    id_capteur = models.CharField(primary_key=True, max_length=50)
    nom_capteur = models.CharField(max_length=50, blank=True, null=True)
    piece = models.CharField(max_length=50, blank=True, null=True)
    emplacement = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'capteurs'
        app_label = 'dashboard'

class Mesures(models.Model):
    id_mesure = models.AutoField(primary_key=True)
    id_capteur = models.ForeignKey(Capteurs, models.DO_NOTHING, db_column='id_capteur', blank=True, null=True)
    timestamp_mesure = models.DateTimeField(blank=True, null=True)
    temperature = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'mesures'
        app_label = 'dashboard'