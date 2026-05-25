



import yt_dlp, os

def download_audio(link):

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'Shrutiq_Downloads/%(title)s.%(ext)s',
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {
                'key': 'FFmpegMetadata',  # Adds metadata like title, artist, etc.
            },
            {
                'key': 'EmbedThumbnail',  # Optional: embeds thumbnail as cover art
            },
        ],
        'writethumbnail': True,  # Needed if you want the thumbnail
        'quiet': False,
    }


    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
    except ValueError:
        print(f"Incorrect URL......")
    except Exception as e:
        print(f"An error occurred: {e}")

while True:
    print(f"\n\nShrutiq: Music downloader")
    print(f"====================================")
    print(f"Options: ")
    print(f"1. Standerd Download")
    print(f"2. Exit")



    try:
        user_inp = int(input(f"\nYour option: "))
    except ValueError:
        print("\nPlease enter one of the option number...")
        continue
    except Exception as e:
        print(f"\nAn error occured: {e}")

    match(user_inp):
        case 1:
            link = input("\nPaste Your link here (ctrl+shift+v): ")
            download_audio(link)
        case 2:
            print("\nExiting Application...")
            break