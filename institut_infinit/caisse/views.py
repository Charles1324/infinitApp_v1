from django.shortcuts import render
from django.http import HttpResponse
from .utils import generate_giftcode

def giftcards(request):
    giftcard_code = generate_giftcode()
    return HttpResponse(giftcard_code)


# Create your views here.

    