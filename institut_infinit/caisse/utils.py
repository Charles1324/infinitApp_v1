import string
import random
from .models import *
from datetime import datetime
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.http import HttpResponse


def generate_giftcode(giftcard_balance):
    charset = string.ascii_uppercase + string.digits
    giftcard_code = ''.join(random.choice(charset) for _ in range(6))
    creation_date = datetime.now()  
    
    while Giftcards.objects.filter(gift_code=giftcard_code).exists():
        giftcard_code = ''.join(random.choice(charset) for _ in range(6))

   
    giftcard = Giftcards.objects.create(gift_code=giftcard_code, gift_balance=giftcard_balance, gift_creationdate=creation_date)



    return giftcard_code, giftcard_balance, creation_date

@require_http_methods(["POST"])
def use_giftcard(request):
    giftcard_code = request.POST.get("gift_code")
    giftcard_amount = request.POST.get("gift_amount") 

    try:
        purchase_amount = float(purchase_amount)
    except ValueError:
        return JsonResponse({"error": "Invalid purchase amount"}, status=400)

    try:
        giftcard = Giftcards.objects.get(gift_code=giftcard_code)
        if giftcard.gift_balance < purchase_amount:
            return JsonResponse({"error": "Insufficient gift card balance"}, status=400)
        
    

        giftcard.gift_balance -= purchase_amount
        giftcard.save()

        return JsonResponse({"message": "Gift card used successfully", "remaining_balance": giftcard.gift_balance})

    except Giftcards.DoesNotExist:
        return JsonResponse({"error": "Gift card not found"}, status=404)