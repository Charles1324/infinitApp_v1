from boutique.models import *

def treatments(request):
    treatments = Treatments.objects.all()
    return {'treatments': treatments}