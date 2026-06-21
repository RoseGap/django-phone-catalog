from django.shortcuts import render, get_object_or_404
from .models import Phone


def catalog_view(request):
    sort_param = request.GET.get('sort', '')
    phones = Phone.objects.all()

    if sort_param == 'name':
        phones = phones.order_by('name')
    elif sort_param == 'min_price':
        phones = phones.order_by('price')
    elif sort_param == 'max_price':
        phones = phones.order_by('-price')
    else:
        phones = phones.order_by('name')

    return render(request, 'phones/catalog.html', {
        'phones': phones,
        'current_sort': sort_param,
    })


def phone_detail_view(request, slug):
    phone = get_object_or_404(Phone, slug=slug)
    return render(request, 'phones/phone_detail.html', {'phone': phone})