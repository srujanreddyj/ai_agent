import os, argparse
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory = os.path.abspath(working_directory)                                   
        abs_file_path = os.path.normpath(os.path.join(working_directory, file_path))                 
        abs_file_path = os.path.abspath(abs_file_path)      

        valid = os.path.commonpath([working_directory, abs_file_path]) == working_directory
        if not valid:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not abs_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_file_path]
        if args:                                                                                 
            command = command + args

        result = subprocess.run(command, capture_output=True, text=True, timeout=30)

        output_string = ""

        # Check if process exited with non-zero code
        if result.returncode != 0:
            output_string += f"Process exited with code {result.returncode}\n"
        
        #Check if both stdout and stderr are empty
        if not result.stdout and not result.stderr:
            output_string += "NO output produced"
        else:
            # Include stdout if it has content                                                   
            if result.stdout:                                                                    
                output_string += f"STDOUT:\n{result.stdout}"                                     
                                                                                                
            # Include stderr if it has content                                                   
            if result.stderr:                                                                    
                output_string += f"STDERR:\n{result.stderr}"
        
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Running a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list files"
            )
        }
    )
)
    

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Checking')
    parser.add_argument("--working_directory", type=str, required=True, help="the directory to search")
    parser.add_argument("--file_path", type=str, default=".")

    args = parser.parse_args()

    print(run_python_file(args.working_directory, args.file_path))

