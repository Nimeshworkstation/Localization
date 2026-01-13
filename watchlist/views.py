from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.views import View
from django.views.generic import TemplateView
from django.views.generic.detail import SingleObjectMixin
from django_htmx.http import trigger_client_event

from myapp.models import Products
from watchlist.forms import WatchlistForm


class AddToWatchlistView(SingleObjectMixin, TemplateView):
    template_name = "watchlist/watchlist_success.html"
    queryset = Products.objects.all()

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        request.watchlist.add(self.object)
        context = self.get_context_data(product=self.object)
        resp = self.render_to_response(context)
        return trigger_client_event(resp, "watchlistChanged")



class WatchlistTemplateMixin(View):
    watchlist_form = WatchlistForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = self.watchlist_form
        return context

    template_name = "watchlist/watchlist.html"


class RemoveFromWatchlistView(WatchlistTemplateMixin, SingleObjectMixin, TemplateView):
    queryset = Products.objects.all()

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        request.watchlist.remove(self.object)
        context = self.get_context_data(product=self.object)
        return self.render_to_response(context)


class GetWatchlistView(WatchlistTemplateMixin, TemplateView):

    def get_template_names(self) -> list[str]:
        if self.request.htmx:
            return super().get_template_names()
        return ["watchlist/index.html"]

    def post(self, request, *args, **kwargs):
        form = self.watchlist_form(request.POST)
        context = self.get_context_data(**kwargs)

        if form.is_valid():
            data = form.cleaned_data

            # Email to bfz
            # self.send_mail(
            #     "emails/text/content/success_bfz.txt",
            #     "emails/mjml/content/success_bfz.html",
            #     recipient_list=[settings.SERVER_EMAIL],
            #     context={"form_data": data, "watchlist": request.watchlist},
            # )
            # Email to Customer
            self.send_mail(
                template_txt="emails/text/content/success_customer.txt",
                template_html="emails/mjml/content/success_customer.html",
                recipient_list=[data["email"]],
                context={"form_data": data, "watchlist": request.watchlist},
            )
            request.watchlist.clear()
            return self.render_to_response(context)

        context["form"] = form
        return self.render_to_response(context)

    def send_mail(
        self,
        template_txt: str,
        template_html: str,
        recipient_list: list,
        context: dict,
    ) -> None:
        """
        Sends an email using the given text and HTML templates and context.
        """
        text_content = render_to_string(
            template_txt,
            context,
        )

        # Secondly, render the HTML content.
        html_content = render_to_string(
            template_html,
            context,
        )
        send_mail(
            subject="subject",
            message=text_content,
            html_message=html_content,
            from_email=settings.SERVER_EMAIL,
            recipient_list=recipient_list,
        )
