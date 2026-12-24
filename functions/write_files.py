import os


def write_files(working_dir,file_path,content):
    abs_working_dir=os.path.abspath(working_dir)
    abs_file_path=os.path.abspath(os.path.join(working_dir,file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f"{file_path} is not in working directory"

    if not os.path.isfile(abs_file_path):
        parent_dir=os.path.dirname(abs_file_path)
        try:
            os.makedirs(parent_dir,exist_ok=True)
        except Exception as e:
            return f"Error: could not create parent directory {parent_dir}: {e}"
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f"Successfully wrote to {file_path} ({len(content)}) characters written"
    except Exception as e:
        return f"Error : file to write to {file_path} : {e}"
