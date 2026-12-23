# from functions.get_files_info import get_files_info

# def main():
#     working_dir="calculator"
#     print(get_files_info(working_dir))
#     pkg_content=get_files_info(working_dir,"pkg")
#     print(pkg_content)

    
# main()

from functions.get_files_content import get_files_content


def main():
    print(get_files_content("calculator", "lorem_ipsum.txt"))


main()