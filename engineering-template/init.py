"""Compatibility entry point for users running the generator from the repo."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).parent / "ai-native-engineering/scripts/init.py"),
                   run_name="__main__")
