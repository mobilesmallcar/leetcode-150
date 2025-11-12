# solutions/rename_to_underscore.py

import os
import re

def add_underscore_prefix():
    """
    将当前目录（solutions）下所有以数字开头的目录和 .py 文件
    重命名为下划线开头（例如 01_array → _01_array）
    """
    current_dir = "."  # 当前目录就是 solutions/

    for root, dirs, files in os.walk(current_dir, topdown=False):
        # 跳过 tests 目录（避免处理已生成的测试文件）
        dirs[:] = [d for d in dirs if d != "tests"]

        # 重命名文件
        for file in files:
            if file.endswith('.py') and re.match(r'^\d', file) and not file.startswith('_'):
                if file == "rename_to_underscore.py" or file == "generate_tests.py":
                    continue  # 跳过脚本自身
                old_path = os.path.join(root, file)
                new_file = '_' + file
                new_path = os.path.join(root, new_file)
                os.rename(old_path, new_path)
                print(f"📄 重命名文件: {old_path} → {new_path}")

        # 重命名目录（从深到浅）
        for dir_name in dirs:
            if re.match(r'^\d', dir_name) and not dir_name.startswith('_'):
                old_dir = os.path.join(root, dir_name)
                new_dir = os.path.join(root, '_' + dir_name)
                os.rename(old_dir, new_dir)
                print(f"📁 重命名目录: {old_dir} → {new_dir}")

    print("\n✅ 所有以数字开头的目录和 .py 文件已添加 _ 前缀！")

if __name__ == "__main__":
    add_underscore_prefix()  # 修正：调用正确的函数名