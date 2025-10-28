import os

def get_files_info(working_directory, directory="."):
    directory = os.path.join(working_directory, directory)
    #if os.path.abspath(working_directory) not in os.path.abspath(directory):
    if not (os.path.abspath(directory)).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(directory):
        return f'Error: "{directory}" is not a directory'
    directory_contents = os.listdir(directory)
    file_info = []
    for item in directory_contents:
        item_path = os.path.join(directory, item)
        file_info.append(f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}")
    return "\n".join(file_info)