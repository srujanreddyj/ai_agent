import os
from functions.get_file_content import get_file_content

if __name__ == "__main__":
    # Get the current working directory (project root)
    project_root = os.getcwd()

    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))