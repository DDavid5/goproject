import os
def write_file(working_directory, file_path, content):
    try:
        abs_path_wd = os.path.abspath(working_directory)
        abs_path_full = os.path.abspath(os.path.join(abs_path_wd, file_path))
        file_name = os.path.split(abs_path_full)[-1]
        last_dir = os.path.split(abs_path_full)[0]
        common_path = os.path.commonpath(abs_path_full,abs_path_wd)
        print(f"File path: {file_path}\nWorking dir: {abs_path_wd}\nAbs_full_path:{abs_path_full}\nFile name: {file_name}\nLast dir: {last_dir}\nc{common_path}")
        if not abs_path_full.startswith(abs_path_wd + os.sep):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(last_dir) and last_dir :
            os.makedirs(last_dir)
        #
        # if os.path.isfile(abs_path_full):
        #     with open(abs_path_full,"w") as f:
        #         f.write(content)
        #         return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"