"""Small application for the verified first-change walkthrough."""

import argparse
import json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("values", nargs="*", type=int)
    values = parser.parse_args().values
    print(json.dumps({"count": len(values), "mean": sum(values) / len(values) if values else None}))


if __name__ == "__main__":
    main()
