# from django.core.mail import send_mail
# from .models import *

# from django_q.tasks import async_task

# def send_promotion_emails(promotion_id):
#     promotion = Promotions.objects.get(promo_id=promotion_id)
#     clients = ProductsNotifications.objects.all()
#     for client in clients:
#         send_mail(
#             'Nouvelle promotion !',
#             'Cher client, une nouvelle promotion est maintenant active.',
#             'votre@email.com',
#             [client.email],
#             fail_silently=False,
#         )

# async_task('send_promotion_emails', retry=300, timeout=60)