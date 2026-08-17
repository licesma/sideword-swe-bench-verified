def foo(file_path):
    with open(file_path, "rwx") as file:
        contents = file.read()
