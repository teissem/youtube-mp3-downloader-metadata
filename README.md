# Youtube Downloader

## Usage

```shell
usage: downloader.py [-h] --link LINK --title TITLE --album ALBUM --artist ARTIST --album_artist ALBUM_ARTIST --destination DESTINATION

Youtube Downloader to MP3 with Metadata

options:
  -h, --help            show this help message and exit
  --link LINK           youtube link
  --title TITLE         music title
  --album ALBUM         music album
  --artist ARTIST       music artist
  --album_artist ALBUM_ARTIST
                        music album artist
  --destination DESTINATION
                        destination folder to create author and album folder, and save file
```

## Example

```shell
python3 downloader.py --link "https://www.youtube.com/watch?v=g_ffLVMcGhE" --title "Happy Children" --artist "P. Lion" --album "Happy Children" --album_artist "P.Lion" --destination "."
python3 downloader.py --link "https://www.youtube.com/watch?v=XEjLoHdbVeE&list=RDg_ffLVMcGhE&index=7" --title "Gimme\! Gimme\! Gimme\! TEST" --artist "ABBA" --album "Voulez-Vous2" --album_artist "ABBA" --destination "."
```
