# imports
import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    # Get the absolute paths for the working directory and target directory.
    working_dir_abs: str = os.path.abspath(working_directory)
    target_dir: str = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Check whether the target is inside the working directory.
    def is_valid_target_dir(path: str) -> tuple[str | None, bool]:
        try:
            if os.path.commonpath([working_dir_abs, path]) == working_dir_abs:
                return None, True
        except Exception:
            pass
        return (
            f'Error: Cannot list "{directory}" as it is outside the permitted working directory',
            False,
        )

    # Return early if the target is outside the working directory.
    error, valid = is_valid_target_dir(target_dir)
    if not valid:
        return error

    # Check whether the target path is a directory.
    def is_valid_dir(path: str) -> tuple[str | None, bool]:
        try:
            if os.path.isdir(path):
                return None, True
        except Exception:
            pass
        return f'Error: "{directory}" is not a directory', False

    # Check that the permitted target is a directory.
    error, valid = is_valid_dir(target_dir)
    if not valid:
        return error

    def list_directory(path: str) -> str:
        ls: list[str] = os.listdir(path)
        output = ""
        for i in ls:
            # Look up each entry inside the target directory.
            entry_path = os.path.join(path, i)
            output += f"- {i}: file_size={os.path.getsize(entry_path)} bytes, is_dir={os.path.isdir(entry_path)}\n"
        return output

    return list_directory(target_dir)
