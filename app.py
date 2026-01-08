import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from gui.main_window import MainWindow


def main():
    try:
        app = MainWindow()
        app.mainloop()
        
    except Exception as e:
        print(f"Initialization error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()