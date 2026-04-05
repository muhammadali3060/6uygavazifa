from django.shortcuts import render
from django.http import HttpRequest,HttpResponse
from .models import Companiya,Bino


def home(request:HttpRequest):
    companies=Companiya.objects.all()
    binos=Bino.objects.all()
    context={
        'companies':companies,
        'binos':binos
    }
    return render(request,'main/index.html',context)


def get_detail_bino(request,bino_id):
    bino=Bino.objects.get(id=bino_id)
    context={
        'bino':bino
    }
    return render(request,'main/detail.html',context)


def company_by_bino(request,company_id):
    company = Companiya.objects.get(id=company_id)
    bino=Bino.objects.filter(companiya_id=company_id)

    context={
        'company':company,
        'bino':bino
    }
    return render(request,'main/detail.html',context)


