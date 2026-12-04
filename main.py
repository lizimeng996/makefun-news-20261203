"""Copy the bundled news.png to /output/entry.png."""

import shutil
from pathlib import Path


source_path = Path(__file__).resolve().parent / "news.png"
output_directory = Path("/output")
output_path = output_directory / "entry.png"


def main():
    output_directory.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source_path, output_path)


if __name__ == "__main__":
    main()
