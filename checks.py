import subprocess
import sys
import shutil

def ensure_sudo():
    try:
        subprocess.check_call(["sudo", "-v"])
        return True
    except subprocess.CalledProcessError:
        print("Sudo authentication failed.")
        return False

def run_quiet(cmd, error_msg):
    if cmd[0] == "sudo":
        if not ensure_sudo():
            return False
        print("Please wait...")

    try:
        subprocess.check_call(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return True
    except subprocess.CalledProcessError:
        print(error_msg)
        return False

def check_python_version():
    if sys.version_info < (3, 10):
        print("Python 3.10 or higher is required.")
        print(f"Current version: {sys.version.split()[0]}")
        sys.exit(1)
    # Python upgrades must be done via OS package manager

def check_yt_dlp():
    if not shutil.which("yt-dlp"):
        print("yt-dlp is not installed.")
        choice = input("Install yt-dlp using apt? [Y/n]: ").strip().lower()
        if choice not in ("", "y", "yes"):
            return False

        if not run_quiet(
            ["sudo", "apt", "update"],
            "Failed to update package list."
        ):
            return False

        if not run_quiet(
            ["sudo", "apt", "install", "-y", "yt-dlp"],
            "Failed to install yt-dlp."
        ):
            return False

        return True

    # yt-dlp exists → optional update
    choice = input("Check for yt-dlp updates? [Y/n]: ").strip().lower()
    if choice in ("", "y", "yes"):
        run_quiet(
            ["sudo", "apt", "update"],
            "Failed to refresh package list."
        )

        run_quiet(
            ["sudo", "apt", "upgrade", "-y", "yt-dlp"],
            "yt-dlp update failed."
        )

    return True



def install_ffmpeg():
    print("Installing ffmpeg...")

    if not run_quiet(
        ["sudo", "apt", "update"],
        "Failed to update package list."
    ):
        return False

    if not run_quiet(
        ["sudo", "apt", "install", "-y", "ffmpeg"],
        "Failed to install ffmpeg."
    ):
        return False

    print("ffmpeg installed successfully.")
    return True


def check_ffmpeg():
    if shutil.which("ffmpeg"):
        return True

    print("ffmpeg is not installed.")
    print("It is required for audio conversion.")

    choice = input("Install ffmpeg using apt? [Y/n]: ").strip().lower()
    if choice not in ("", "y", "yes"):
        return False

    return install_ffmpeg()



def preflight_checks():
    check_python_version()

    if not check_yt_dlp():
        print("Cannot continue without yt-dlp.")
        sys.exit(1)

    if not check_ffmpeg():
        print("Cannot continue without ffmpeg.")
        sys.exit(1)

