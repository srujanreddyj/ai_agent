import os
import argparse
from google.genai import types

def write_file(working_directory, file_path, content):
    working_directory = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory, file_path))
    file_path = os.path.abspath(file_path)    

    # if file path is outside the working directory
    try:
        relative_path = os.path.relpath(file_path, working_directory)
        if relative_path.startswith('..'):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        if not os.path.dirname(file_path):
            parent_dir = os.path.dirname(file_path)
            os.makedirs(parent_dir, exist_ok=True)

        with open(file_path, 'w') as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

schema_write_file = types.FunctionDeclaration(                         
      name="write_file",                                                 
      description="Write content to a file",                             
      parameters=types.Schema(                                           
          type=types.Type.OBJECT,                                        
          properties={                                                   
              "file_path": types.Schema(                                 
                  type=types.Type.STRING,                                
                  description="File path to write to, relative to the working directory", 
              ),                                                         
              "content": types.Schema(                                   
                  type=types.Type.STRING,                                
                  description="Content to write to the file"             
              )                                                          
          }                                                              
      )                                                                  
  ) 

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Display information about the files in a directory")
    parser.add_argument("--working_directory", type=str, required=True, help="the directory to search")
    parser.add_argument("--file_path", type=str, default=".")
    parser.add_argument("--content", type=str, default='')

    args = parser.parse_args()
    print(write_file(args.working_directory, args.file_path, args.content))