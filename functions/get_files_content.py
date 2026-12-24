import os

MAX_CHAR=10000

def get_files_content(working_dir,file_path):
    abs_working_dir=os.path.abspath(working_dir)
    abs_file_path=os.path.abspath(os.path.join(working_dir,file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f"{file_path} is not in working directory"

    try:

        with open(abs_file_path,"r") as f:
            file_content_string=f.read(MAX_CHAR)
            if len(file_content_string) >= MAX_CHAR:
                file_content_string+=(f"[..file {file_path} truntrated at {MAX_CHAR} char]")
        return file_content_string
    except Exception as e:
        return f"Exception reading file {e}"