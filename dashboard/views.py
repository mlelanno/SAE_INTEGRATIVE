from django.shortcuts import render
from django.http import HttpResponse
from .models import Capteurs, Mesures
from django.shortcuts import render, redirect
import csv
import json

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

    dates_graph = [m.timestamp_mesure.strftime("%d/%m %H:%M") for m in mesures][::-1]
    temps_graph = [m.temperature for m in mesures][::-1]

    context = {
        'mesures': mesures,
        'dates_graph': json.dumps(dates_graph),
        'temps_graph': json.dumps(temps_graph),
    }
    return render(request, 'dashboard/index.html', context)

def supprimer_capteur(request, id):
    Capteurs.objects.filter(id_capteur=id).delete()
    return redirect('accueil')

def modifier_capteur(request, id):
    capteur = Capteurs.objects.get(id_capteur=id)
    if request.method == 'POST':
        capteur.nom_capteur = request.POST.get('nom_capteur')
        capteur.piece = request.POST.get('piece')
        capteur.save()
        return redirect('accueil')
    return render(request, 'dashboard/modifier.html', {'capteur': capteur})