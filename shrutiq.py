from checks import preflight_checks
from downloader import run_menu

def main():
    preflight_checks()
    run_menu()

if __name__ == "__main__":
    main()
