from typing import Iterator
from django.http import HttpRequest
from myapp.models import Products
from watchlist.conf import app_settings


class SessionWatchlist:
    """
    A simple session-backed watchlist for KursPage instances.
    """

    def __init__(self, request: HttpRequest) -> None:
        self.session = request.session
        self.key = app_settings.WATCHLIST_SESSION_ID
        self.watchlist: list[int] = self.session.get(self.key, [])

    def save(self) -> None:
        """
        Save the current watchlist list to the session.
        """
        self.session[self.key] = self.watchlist
        self.session.modified = True

    def add(self, kurs: Products) -> None:
        """
        Add a KursPage to the watchlist. Prevent duplicates.
        """
        kurs_id = kurs.id
        if kurs_id not in self.watchlist:
            self.watchlist.append(kurs_id)
            self.save()

    def remove(self, kurs: Products) -> None:
        """
        Remove a KursPage from the watchlist, if present.
        """
        kurs_id = kurs.id
        if kurs_id in self.watchlist:
            self.watchlist.remove(kurs_id)
            self.save()

    def __iter__(self) -> Iterator[dict[str, Products]]:
        """
        Iterate over the watchlist and yield dictionaries containing the KursPage.
        """
        kurs_qs = Products.objects.filter(id__in=self.watchlist)
        kurs_map = {k.id: k for k in kurs_qs}
        for kurs_id in self.watchlist:
            kurs = kurs_map.get(kurs_id)
            if kurs:
                yield {"kurs": kurs}

    def __len__(self) -> int:
        """
        Return the number of courses in the watchlist.
        """
        return len(self.watchlist)

    def clear(self) -> None:
        """
        Empty the watchlist completely.
        """
        self.watchlist = []
        self.save()

    @property
    def empty(self) -> bool:
        """
        True if there are no courses saved in the watchlist.
        """
        return not bool(self.watchlist)
