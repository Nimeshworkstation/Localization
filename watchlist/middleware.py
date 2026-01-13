from watchlist.session_watchlist import SessionWatchlist


def watchlist_middleware(get_response):
    # This is outer scope(executed once when middleware is loaded )
    def middleware(request):
        # Runs on each request, before  view (and any later middleware).
        request.watchlist = SessionWatchlist(request)

        # Call the next middleware or view
        response = get_response(request)

        # Runs on each request, after your view (and any earlier middleware).
        return response

    return middleware
