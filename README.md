# OrpheusDL - LRCLib Lyrics Downloader

An [LRCLib](https://lrclib.net/) module for the OrpheusDL modular archival music program.

## Installation
1. Go to your `orpheusdl/` directory and run:
   ```sh
   git clone https://github.com/rayun56/orpheusdl-lrclib.git modules/lrclib
   ```
2. In your `settings.json` file, under 'module_defaults', set the 'lyrics' module to 'lrclib':
   ```json
   "module_defaults": {
       "lyrics": "lrclib",
       ...
   }
   ```
   
That's it! There are no special settings required for this module, as the LRCLib API is very plug-n-play.
