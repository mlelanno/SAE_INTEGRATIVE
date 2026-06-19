from django.shortcuts import render
from django.http import HttpResponse
from .models import Capteurs, Mesures
import csv

def tableau_bord(request):
    mesures = Mesures.objects.select_related('id_capteur').order_by('-timestamp_mesure')

    filtre_id = request.GET.get('filtre_id')
    date_debut = request.GET.get('date_debut')
    date_fin = request.GET.get('date_fin')

    if filtre_id:
        mesures = mesures.filter(id_capteur__id_capteur__icontains=filtre_id)
    if date_debut:
        mesures = mesures.filter(timestamp_mesure__gte=date_debut)
    if date_fin:
        mesures = mesures.filter(timestamp_mesure__lte=date_fin)

    if 'exporter_csv' in request.GET:
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="historique_temperatures.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['ID Capteur', 'Nom', 'Pièce', 'Date et Heure', 'Température (°C)'])
        
        for m in mesures:
            writer.writerow([m.id_capteur.id_capteur, m.id_capteur.nom_capteur, m.id_capteur.piece, m.timestamp_mesure, m.temperature])
            
        return response

    context = {
        'mesures': mesures,
    }
    return render(request, 'dashboard/index.html', context)