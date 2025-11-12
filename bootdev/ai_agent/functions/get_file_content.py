import os
from config_dd  import  MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        abs_path_wd = os.path.abspath(working_directory)
        abs_path_file = os.path.abspath(os.path.join(abs_path_wd, file_path))
        print(f"{file_path}\n{abs_path_wd}\n{abs_path_file}")

        if not abs_path_file.startswith(abs_path_wd + os.sep):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if  not os.path.isfile(abs_path_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(abs_path_file,"r") as f:
            chunk = f.read(MAX_CHARS + 1)
        if len(chunk) > MAX_CHARS:
            return chunk[:MAX_CHARS] + f'[...File "{file_path}" truncated at 10000 characters]'
        else:
            return chunk

    except Exception as e:
        return f"Error: {str(e)}"
