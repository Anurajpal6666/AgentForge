import os

MAX_CHAR=10009
def get_files_content(working_dir,file_path):
    abs_working_dir=os.path.abspath(working_dir)
    abs_file_path=os.path.abspath(os.path.join(working_dir,file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f"{file_path} is not in working directory"
    
    with open(abs_file_path,"r") as f:
        file_content_string=f.read(MAX_CHAR)
        return file_content_string