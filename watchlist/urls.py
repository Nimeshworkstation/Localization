from django.urls import path

from watchlist.views import (
    AddToWatchlistView,
    GetWatchlistView,
    RemoveFromWatchlistView,
)

urlpatterns = [
    path("", GetWatchlistView.as_view(), name="get_watchlist"),
    path("add/<int:pk>/", AddToWatchlistView.as_view(), name="add_to_watchlist"),
    path(
        "remove/<int:pk>/",
        RemoveFromWatchlistView.as_view(),
        name="remove_product_from_watchlist",
    ),
]
