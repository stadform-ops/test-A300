import os


def list_files_with_relative_paths(root_dir='.'):
    """
    输出指定目录下所有文件的相对路径

    Args:
        root_dir: 根目录，默认为当前目录
    """
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            # 获取文件相对于根目录的路径
            file_path = os.path.join(root, file)
            rel_path = os.path.relpath(file_path, root_dir)
            print(rel_path)


if __name__ == "__main__":
    # 使用当前目录
    list_files_with_relative_paths()

    # 或者指定其他目录
    # list_files_with_relative_paths('/path/to/your/directory')