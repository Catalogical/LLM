import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    file_path = os.path.join(working_directory, file_path)
    if not (os.path.abspath(file_path)).startswith(os.path.abspath(working_directory)):
        return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"
    if not os.path.isfile(file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    with open(file_path, "r") as f:
        file_content_str = str(f.read(MAX_CHARS))
        #print(file_content_str)
        if len(file_content_str) == MAX_CHARS:
            file_content_str += f' [...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content_str
        
