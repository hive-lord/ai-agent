import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    working_directory_abs: str = os.path.realpath(working_directory)
    target_file: str = os.path.realpath(os.path.join(working_directory_abs, file_path))

    def is_allowed_file() -> tuple[str | None, bool]:
        try:
            if (
                os.path.commonpath([working_directory_abs, target_file])
                == working_directory_abs
            ):
                return None, True
        except Exception:
            pass
        return (
            f'Error: Cannot read "{file_path}" as it is outside the permitted working directory',
            False,
        )

    error, valid = is_allowed_file()
    if not valid:
        return error

    def is_file_there() -> tuple[str | None, bool]:
        try:
            if os.path.isfile(target_file):
                return None, True
        except Exception:
            pass
        return f'Error: File not found or is not a regular file: "{file_path}"', False

    error, valid = is_file_there()
    if not valid:
        return error

    try:
        with open(target_file, "r") as f:
            output = f.read(MAX_CHARS)
            if f.read(1):
                output += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return output
    except Exception as exc:
        return "Error: " + str(exc)
