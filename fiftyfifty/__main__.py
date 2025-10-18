"""
Command-line interface for fiftyfifty module.
Allows running: python -m fiftyfifty
"""

from .core import ShiftProcessor


def main():
    processor = ShiftProcessor()
    original, final, _ = processor.process(verbose=True)
    print(f"\nFinal result: {final}")


if __name__ == "__main__":
    main()
