from core.tool_manager import ToolManager

manager = ToolManager()

print(manager.execute(
    "filesystem",
    "list_files"
))

print()

print(manager.execute(
    "filesystem",
    "read_file",
    "hello.txt"
))