from core.tool_manager import ToolManager
from tools.filesystem import FileSystemTool
fs = FileSystemTool()

print(fs.list_files())

print(fs.read_file("hello.txt"))