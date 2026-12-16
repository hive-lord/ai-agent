import os
import subprocess


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    working_directory_abs: str = os.path.realpath(working_directory)
    target_file: str = os.path.realpath(os.path.join(working_directory_abs, file_path))

    def is_allowed_file() -> tuple[str | None, bool]:
        try:
            if os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs:
                return None, True
        except Exception:
            pass
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory', False

    error, valid = is_allowed_file()
    if not valid:
        return error

    def is_file() -> tuple[str | None, bool]:
        if os.path.isfile(target_file):
            return None, True
        else:
            return f'Error: "{file_path}" does not exist or is not a regular file', False

    error, valid = is_file()
    if not valid:
        return error

    def is_python_file() -> tuple[str | None, bool]:
        if target_file.endswith(".py"):
            return None, True
        else:
            return f'Error: "{file_path}" is not a Python file', False

    error, valid = is_python_file()
    if not valid:
        return error


    command: list[str] = ["python", target_file]

    if args:
        command.extend(args)
    try:
        result = subprocess.run(command, cwd=working_directory_abs, capture_output=True, text=True, timeout=30)
    except Exception as e:
        return f"Error: executing Python file: {e}"

    def create_output():
        output = ""
        try:
            if result.returncode != 0:
                output += f"Process exited with code {result.returncode}"
            if not result.stdout and not result.stderr:
                output += "No output produced"
            if result.stdout:
                output += f"STDOUT:\n{result.stdout}\n"
            if result.stderr:
                output += f"STDERR:\n{result.stderr}\n"
            return output
        except Exception as e:
            return f"Error: executing Python file: {e}"
    return create_output()

    



