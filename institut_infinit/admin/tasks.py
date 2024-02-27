from datetime import datetime
from django.conf import settings
from django.core.mail import send_mail
from .models import *

from django_q.tasks import async_task

def schedule_promotion_emails(promotion_id):
    promotion = Promotions.objects.get(promo_id=promotion_id)
    maintenant = datetime.now()

    # Vérifier si la date de début de la promotion est dépassée
    if promotion.promo_datestart <= maintenant.date():
        async_task('send_promotion_emails', promotion_id)

def send_promotion_emails(promotion_id):
    promotion = Promotions.objects.get(promo_id=promotion_id)
    clients = ProductsNotifications.objects.all()
    for client in clients:
        send_mail(
            'Nouvelle promotion !',
            'Cher client, une nouvelle promotion est maintenant active.',
            settings.EMAIL_HOST_USER,
            [client.email],
            fail_silently=False,
        )