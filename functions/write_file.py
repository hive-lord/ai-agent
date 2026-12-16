import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_directory_abs: str = os.path.realpath(working_directory)
    target_file: str = os.path.realpath(os.path.join(working_directory_abs, file_path))

    def is_allowed_file() -> tuple[str | None, bool]:
        try:
            if os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs:
                return None, True
        except Exception:
            pass
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory', False

    error, valid = is_allowed_file()
    if not valid:
        return error

    def is_dir():
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory', False
        else:
            return None, True

    error, valid = is_dir()
    if not valid:
        return error

    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    try:
        with open(file_path, "w") as f:
            f.write(content)
    except Exception as exc:
        return "Error: " + str(exc)
    finally:
        return f'Successfully wrote to "{target_file}" ({len(content)} characters written)'
    
