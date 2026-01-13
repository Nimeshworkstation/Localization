from django.conf import settings


class AppSettings:
    @property
    def WATCHLIST_SESSION_ID(self):
        return getattr(
            settings, "WATCHLIST_SESSION_ID", f"{__name__}:watchlist_session_id"
        )


app_settings = AppSettings()
