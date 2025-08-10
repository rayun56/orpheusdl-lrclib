from typing import Optional
import requests

class LRCLib:
    def __init__(self, exception=None, printer=print):
        self.headers = {
            'User-Agent': 'OrpheusDL/1.0 (https://github.com/OrfiTeam/OrpheusDL)'
        }
        self.base_url = 'https://lrclib.net/api'
        self.exception = exception
        self.printer = printer

    def search_lyrics(self, title: Optional[str] = None, artist: Optional[str] = None, album: Optional[str] = None) -> list[dict]:
        """Search for lyrics by title, artist, and/or album."""
        params = {}
        if title:
            params['track_name'] = title
        if artist:
            params['artist_name'] = artist
        if album:
            params['album_name'] = album

        if not params:
            raise self.exception('At least one search parameter (title, artist, album) must be provided.')

        response = requests.get(f'{self.base_url}/search', headers=self.headers, params=params)
        if response.status_code != 200:
            raise self.exception(f'Error searching lyrics: {response.text}')

        return response.json()

    def get_lyrics(self, title: str, artist: str, album: str, duration: int) -> Optional[str]:
        """Get lyrics for a specific track."""
        params = {
            'track_name': title,
            'artist_name': artist,
            'album_name': album,
            'duration': duration
        }

        response = requests.get(f'{self.base_url}/get-cached', headers=self.headers, params=params)
        if response.status_code == 404:
            # If not found, try the uncached endpoint
            self.printer(f'Searching for lyrics from external sources...')
            response = requests.get(f'{self.base_url}/get', headers=self.headers, params=params)
        if response.status_code == 404:
            return None
        elif response.status_code != 200:
            raise self.exception(f'Error getting lyrics: {response.text}')

        return response.json()
