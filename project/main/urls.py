from django.urls import path
from .views import home,get_detail_bino,company_by_bino



urlpatterns=[
    path('',home,name='home'),
    path('bino/<int:bino_id>/',get_detail_bino,name='detail'),
    path('company/<int:company_id>/',company_by_bino,name='company_by_bino')
]