import argparse
import asyncio
import logging

from aiopath import AsyncPath as Path
from aioshutil import copyfile

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class ArgumentParser:
    """
    A simple argument parser to parse command line arguments.
    """
    def __init__(self) -> None:
        self.source_folder = None
        self.output_folder = None

    def parse_arguments(self) -> None:
        parser = argparse.ArgumentParser(description='Distribute files from source folder to output folder based on file format.')
        parser.add_argument('source_folder', type=str, help='The source folder containing the files to distribute.')
        parser.add_argument('output_folder', type=str, help='The output folder where the files will be distributed.')
        args = parser.parse_args()
        self.source_folder = Path(args.source_folder)
        self.output_folder = Path(args.output_folder)


async def copy_file(
    item: Path,
    source_folder: Path,
    output_folder: Path,
) -> None:
    """
    Copies a file to a subdirectory of output_folder named after the file's extension.
    """
    try:
        file_format = item.suffix[1:] or 'no_extension'
        destination_folder = output_folder / file_format
        if not await destination_folder.exists():
            logging.info(f"Creating folder for format '{file_format}' at '{destination_folder}'.")
            await destination_folder.mkdir(parents=True)
        destination_file = destination_folder / item.name
        logging.info(f"Copying file '{item}' to '{destination_file}'.")
        await copyfile(str(item), str(destination_file))
        logging.info(f"File '{item}' copied successfully to '{destination_file}'.")
    except Exception as e:
        logging.error(f"Failed to copy file '{item}': {e}")


async def validate_folders(source_folder: Path, output_folder: Path) -> bool:
    """
    Validates that source_folder exists and ensures output_folder is created if missing.
    Returns False if source_folder does not exist.
    """
    if not await source_folder.exists():
        logging.error(f"Source folder '{source_folder}' does not exist.")
        return False
    if not await output_folder.exists():
        logging.info(f"Output folder '{output_folder}' does not exist. Creating it.")
        await output_folder.mkdir(parents=True)
    return True


async def collect_files(source_folder: Path) -> list[Path]:
    """
    Recursively collects all files from source_folder and its subdirectories.
    """
    return [item async for item in source_folder.rglob('*') if await item.is_file()]


async def read_folder(source_folder: Path, output_folder: Path) -> None:
    """
    Orchestrates validation, file collection, and distribution to output_folder by extension.
    """
    if not await validate_folders(source_folder, output_folder):
        return
    files = await collect_files(source_folder)
    for file in files:
        await copy_file(file, source_folder, output_folder)


async def main() -> None:
    argument_parser = ArgumentParser()
    argument_parser.parse_arguments()
    await read_folder(argument_parser.source_folder, argument_parser.output_folder)


if __name__ == '__main__':
    asyncio.run(main())
