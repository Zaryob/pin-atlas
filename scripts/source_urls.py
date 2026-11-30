"""Download address for a locked source document.

Raspberry Pi's datasheet hosts sit behind a CDN whose edges keep copies for
months; after a republish, runners on different edges receive different
revisions of the same URL. A one-off query parameter makes the edge fetch the
current file from the origin, so the lock is compared with what the
publisher serves now. The recorded URL itself is unchanged.
"""
import time
from urllib.parse import urlsplit

CACHE_BYPASS_HOSTS = {'datasheets.raspberrypi.com', 'pip-assets.raspberrypi.com'}


def download_url(url):
    if urlsplit(url).hostname not in CACHE_BYPASS_HOSTS:
        return url
    return url + ('&' if '?' in url else '?') + f'pin-atlas-fetch={time.time_ns()}'
