from django.urls import path
from . import views

app_name = 'phones'

urlpatterns = [
    path('catalog/', views.catalog_view, name='catalog'),
    path('catalog/<slug:slug>/', views.phone_detail_view, name='phone_detail'),
]