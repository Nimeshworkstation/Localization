from django.shortcuts import render
from django.utils import timezone
from django.utils.translation import gettext as _

from myapp.models import Products


def my_view(request):
    context = {
        "greeting": _("Welcome to our localization project!"),
        "from_user": "Nimesh Ghimire",
        "address": _("Lalbandi"),
        "time": timezone.now(),
    }
    return render(request, "myapp/index.html", context)


def get_all_products(request):
    products = Products.objects.all()
    context = {"products": products}
    return render(request, "myapp/kurs.html", context)
