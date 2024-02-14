from admin.models import *

def new_orders_count(request):
    new_orders_count = Invoices.objects.filter(invoice_status__in=['En attente de ramassage', 'En attente d\'expédition']).count()
    return {'new_orders_count': new_orders_count}