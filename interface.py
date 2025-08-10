from importlib import import_module
from typing import Optional

from modules.lrclib.lrclib_api import LRCLib
from utils.models import LyricsInfo, ModuleInformation, ModuleController, ModuleModes, ManualEnum, DownloadTypeEnum,\
    TrackInfo, SearchResult

module_information = ModuleInformation(
    service_name="LRCLib",
    module_supported_modes=ModuleModes.lyrics,
    login_behaviour=ManualEnum.manual
)

class ModuleInterface:
    def __init__(self, module_controller: ModuleController):
        self.module_controller = module_controller
        self.lrclib = LRCLib(module_controller.module_error, module_controller.printer_controller.oprint)
        self.last_used_module = 'self'

    def search(self, query_type: DownloadTypeEnum, query: str, track_info: TrackInfo = None, limit: int = 10):
        if query_type != DownloadTypeEnum.track:
            raise self.lrclib.exception("LRCLib only supports track search queries.")
        if not track_info:
            raise self.lrclib.exception("Track information must be provided for LRCLib search queries.")

        title = track_info.name
        artist = ', '.join(track_info.artists)
        album = track_info.album
        duration = track_info.duration
        if not title or not artist or not album or not duration:
            raise self.lrclib.exception("Track information must include title, artist, album, and duration.")

        result = self.lrclib.get_lyrics(title, artist, album, duration)
        if not result:
            return []

        return [SearchResult(
            result_id=result.get('id', ''),
            extra_kwargs={'synced': result.get('syncedLyrics', None), 'plain': result.get('plainLyrics', None)}
        )]

    def get_track_lyrics(self, lyrics_id: str, **kwargs) -> Optional[LyricsInfo]:
        if self.last_used_module != 'self':
            # If the last used module was not LRCLib, pass through to the used module
            module = import_module(f'modules.{self.last_used_module}.interface')
            if hasattr(module, 'ModuleInterface'):
                next_module_interface = module.ModuleInterface(self.module_controller)
                return next_module_interface.get_track_lyrics(lyrics_id, **kwargs)

        if not kwargs.get('synced', None) and not kwargs.get('plain', None):
            raise self.lrclib.exception("At least one of synced or plain lyrics must be provided.")

        return LyricsInfo(embedded=kwargs.get('plain', None), synced=kwargs.get('synced', None))
