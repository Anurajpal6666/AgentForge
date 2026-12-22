import os

def get_files_info(working_directory, directory=None):
    abs_working_dir=os.path.abspath(working_directory)
    if directory is None:
        directory="."
    abs_dir=os.path.abspath(os.path.join(abs_working_dir,directory))
    try:
        within_working_dir=os.path.commonpath([abs_working_dir,abs_dir])
    except ValueError:
        within_working_dir=False

    if not within_working_dir:
        return f"can't list {directory} as it is outside the parmitated woring directory"
    if not os.path.isdir(abs_dir):
        return f"{directory} is not a directory."
    final_response=""


    contents=os.listdir(abs_dir)
    for content in contents:
        content_path=os.path.join(abs_dir, content)
        is_dir=os.path.isdir(content_path)
        size=os.path.getsize(content_path)
        final_response+=f"{content}, file size= {size} bytes, is_dir={is_dir}\n"
    return final_response

    
        