import os


def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        abs_path_wd = os.path.abspath(working_directory)
        abs_path_full = os.path.abspath(full_path)
        if not abs_path_full.startswith(abs_path_wd):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if  not os.path.isdir(abs_path_full):
            return f'Error: "{directory}" is not a directory'

        contents = os.listdir(abs_path_full)
        list_of_files = []
        for content in contents:
            item_full_path = os.path.join(abs_path_full,content)
            file_size = os.path.getsize(item_full_path)
            is_dir = os.path.isdir(item_full_path)
            list_of_files.append(f"- {content}: file_size={file_size} bytes, is_dir={is_dir}")
        final_string = "\n".join(list_of_files)
        return final_string
    except Exception as e:
        return f"Error: {str(e)}"

