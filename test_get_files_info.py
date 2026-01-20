import os
from functions.get_files_info import get_files_info

if __name__ == "__main__":
    # Get the current working directory (project root)
    project_root = os.getcwd()
    
    # Test 1: List files in calculator directory (should show tests.py, main.py, and a directory)
    get_files_info(project_root, "calculator")
    
    # Test 2: List files in calculator/pkg subdirectory (should show render.py, calculator.py)
    get_files_info(project_root, "calculator/pkg")
    
    # Test 3: Test with invalid directory (should show Error:)
    get_files_info(project_root, "nonexistent_directory")
