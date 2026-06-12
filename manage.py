import os
import socket
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "football_site.settings")
    if "runserver" in sys.argv:
        socket.getfqdn = lambda name="": name
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django is not installed. Install it with: python -m pip install django"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
