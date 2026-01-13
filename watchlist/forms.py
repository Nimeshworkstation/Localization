from django import forms
from django.utils.translation import gettext_lazy as _


class CustomCharField(forms.CharField):
    def widget_attrs(self, widget):
        attrs = super().widget_attrs(widget)
        attrs["placeholder"] = self.label
        return attrs


class CustomEmailField(CustomCharField, forms.EmailField):
    pass


class WatchlistForm(forms.Form):
    REQUEST_CHOICES = [
        (
            "interessent",
            _("Ich möchte mich unverbindlich als Interessent/-in vormerken lassen"),
        ),
        (
            "telefonberatung",
            _("Ich möchte mich gerne telefonisch beraten lassen"),
        ),
        (
            "printmaterial",
            _(
                "Ich möchte die als Download zur Verfügung gestellten "
                "Informationsmaterialien als Print-Version zugesandt bekommen"
            ),
        ),
    ]

    REQUEST_THROUGH = [
        ("interessent/-in", _("Interessent/-in")),
        ("kostenträger", _("Kostenträger")),
    ]

    anfrage_durch = forms.ChoiceField(
        label=_("Anfrage erfolgt durch"),
        label_suffix="",
        choices=REQUEST_THROUGH,
        required=True,
    )
    anfrage_art = forms.MultipleChoiceField(
        label=_("Ihre Anfrage"),
        label_suffix="",
        choices=REQUEST_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=True,
    )

    ANREDE_CHOICES = [
        ("Herr", _("Herr")),
        ("Frau", _("Frau")),
    ]

    anrede = forms.ChoiceField(
        label=_("Anrede"),
        label_suffix="",
        choices=ANREDE_CHOICES,
        widget=forms.RadioSelect,
        required=True,
    )

    firma = CustomCharField(
        label=_("Firma/Organisation"),
        label_suffix="",
        required=True,
        max_length=128,
        help_text="Enter your Organisation",
    )
    vorname = CustomCharField(
        label=_("Vorname"),
        label_suffix="",
        required=True,
        max_length=64,
    )
    nachname = CustomCharField(
        label_suffix="",
        label=_("Nachname"),
        required=True,
        max_length=64,
    )
    strasse = CustomCharField(
        label=_("Straße"),
        label_suffix="",
        required=True,
        max_length=128,
    )
    plz = CustomCharField(
        label=_("PLZ"),
        label_suffix="",
        required=True,
        max_length=10,
    )
    ort = CustomCharField(
        label=_("Ort"),
        label_suffix="",
        required=True,
        max_length=64,
    )
    land = CustomCharField(
        label=_("Land"),
        label_suffix="",
        required=True,
        max_length=64,
    )
    telefon = CustomCharField(
        label=_("Telefon"),
        label_suffix="",
        required=True,
        max_length=32,
    )
    email = CustomEmailField(
        label=_("E-Mail-Adresse"),
        label_suffix="",
        required=True,
    )
