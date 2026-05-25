import os

import subprocess

def download_audio(link):
    try:
        subprocess.check_call([
            "yt-dlp",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "192K",
            "--embed-thumbnail",
            "--add-metadata",
            "-o", "Shrutiq_Downloads/%(title)s.%(ext)s",
            link
        ])
    except subprocess.CalledProcessError as e:
        print("Download failed:", e)


def run_menu():
    os.makedirs("Shrutiq_Downloads", exist_ok=True)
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