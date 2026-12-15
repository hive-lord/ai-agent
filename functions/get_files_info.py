#imports
import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    # Get the absolute paths for the working directory and target directory.
    working_dir_abs: str = os.path.abspath(working_directory)
    target_dir: str = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Check whether the target is inside the working directory.
    def is_valid_target_dir(path: str = target_dir) -> bool:
        try:
            return os.path.commonpath([working_dir_abs, path]) == working_dir_abs
        except Exception:
            return False

    # Check whether the target path is a directory.
    def is_valid_dir(path: str = target_dir) -> bool:
        try:
            return os.path.isdir(path)
        except Exception:
            return False

    # Return an error if the target path is invalid.
    def check_target_dir(path: str = target_dir) -> str:
        if not is_valid_target_dir(path):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not is_valid_dir(path):
            return f'Error: "{directory}" is not a directory'
        return f'Success: "{directory}" is within the working directory'
        


    return check_target_dir()
    
