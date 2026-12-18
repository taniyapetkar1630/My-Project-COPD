#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'copd_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    if 'runserver' in sys.argv:
        # Check if we are in the main reloader process (to avoid opening twice)
        if os.environ.get('RUN_MAIN') == 'true':
            import threading
            import time
            import webbrowser
            def open_browser():
                time.sleep(2) # Wait for server to start
                print("\n" + "="*50)
                print("🚀 Opening: http://127.0.0.1:8000/")
                print("="*50 + "\n")
                webbrowser.open('http://127.0.0.1:8000/')
            t = threading.Thread(target=open_browser)
            t.daemon = True
            t.start()

    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
