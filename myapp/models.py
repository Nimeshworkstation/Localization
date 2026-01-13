from django.db import models
from django.utils.translation import gettext_lazy as _


# Create your models here.
class Products(models.Model):
    name = models.CharField(_("Product Name"), max_length=255)
    price = models.IntegerField(_("Product Price"))
