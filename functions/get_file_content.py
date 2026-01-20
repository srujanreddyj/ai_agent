import os

from google.genai import types

MAX_CHARS = 10000
def get_file_content(working_directory, file_path):
    working_directory = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory, file_path))
    file_path = os.path.abspath(file_path)

    # if file path is outside the working directory
    try:
        relative_path = os.path.relpath(file_path, working_directory)
        if relative_path.startswith('..'):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        try: 
            
            with open(file_path, 'r') as f:
                content = f.read(MAX_CHARS)
                # After reading the first MAX_CHARS...
                if f.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        except Exception as e:
            return f'Error raised: {e}'

        return content

    except:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'


schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the contents of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path from, relative to the working directory"
            )
        }
    )
)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Display information about the files in a directory")
    parser.add_argument("--working_directory", type=str, required=True, help="the directory to search")
    parser.add_argument("--file_path", type=str, default=".")

    args = parser.parse_args()
    print(get_file_content(args.working_directory, args.file_path))