import os

def save_file(file_path, content):
    """Saves content to a file at the specified path."""
    with open(file_path, 'w') as file:
        file.write(content)

def read_file(file_path):
    """Reads content from a file at the specified path."""
    if not os.path.exists(file_path):
        return None
    with open(file_path, 'r') as file:
        return file.read()

def delete_file(file_path):
    """Deletes the file at the specified path."""
    if os.path.exists(file_path):
        os.remove(file_path)

def list_files(directory):
    """Lists all files in the specified directory."""
    return os.listdir(directory)

def file_exists(file_path):
    """Checks if a file exists at the specified path."""
    return os.path.exists(file_path)