from tools.filesystem import FileSystemTool
from tools.shell import ShellTool
from tools.project import ProjectTool
from tools.codebase import CodebaseTool
from tools.search import SearchTool
from tools.symbols import SymbolTool
from tools.session import SessionTool
from tools.memory_tool import MemoryTool
from tools.web_search import WebSearch
from tools.python_checker import PythonChecker
from tools.editor import EditorTool
from core.plugin_loader import PluginLoader
web_search = WebSearch()
loader = PluginLoader()
checker = PythonChecker()
filesystem = FileSystemTool()
shell = ShellTool()
project = ProjectTool()
editor = EditorTool()
search = SearchTool()
codebase = CodebaseTool()
symbols = SymbolTool()
session = SessionTool()
memory = MemoryTool()
TOOLS = {

"replace_text": {
    "function": editor.replace_text,
    "description": "Replace text inside a file.",
    "parameters": {
        "filename": "string",
        "old": "string",
        "new": "string"
    }
},

"insert_after": {
    "function": editor.insert_after,
    "description": "Insert text after another piece of text.",
    "parameters": {
        "filename": "string",
        "target": "string",
        "content": "string"
    }
},

"delete_text": {
    "function": editor.delete_text,
    "description": "Delete text from a file.",
    "parameters": {
        "filename": "string",
        "target": "string"
    }
},
    "check_python": {

    "function": checker.check,

    "description": "Check Python syntax.",

    "parameters": {
        "filename": "string"
    }

},
    "web_search": {

    "function": web_search.search,

    "description": "Search the internet for documentation, tutorials, news or technical information.",

    "parameters": {
        "query": "string"
    }

},

"todo_add": {
    "function": memory.add,
    "description": "Add a task to the todo list.",
    "parameters": {
        "text": "string"
    }
},

"todo_complete": {
    "function": memory.complete,
    "description": "Mark a todo complete.",
    "parameters": {
        "index": "integer"
    }
},

"todo_show": {
    "function": memory.show,
    "description": "Show current todos.",
    "parameters": {}
},
"remember": {

    "function": session.remember,

    "description": "Remember something.",

    "parameters": {

        "key":"string",

        "value":"string"

    }

},

"recall": {

    "function": session.recall,

    "description":"Recall memory.",

    "parameters":{

        "key":"string"

    }

},

"clear_memory":{

    "function":session.clear,

    "description":"Clear session memory.",

    "parameters":{}

},
    "list_symbols": {

    "function": symbols.symbols,

    "description": "List all classes and functions.",

    "parameters": {}

},
"index_codebase": {

    "function": codebase.index,

    "description": "Index the current project.",

    "parameters": {}

},
    "search_text": {
    "function": search.search_text,
    "description": "Search every project file for text.",
    "parameters": {
        "text": "string"
    }
},

"find_todos": {
    "function": search.find_todos,
    "description": "Find every TODO in the project.",
    "parameters": {}
},

"find_imports": {
    "function": search.find_imports,
    "description": "Find every Python import in the project.",
    "parameters": {}
},

"find_function": {
    "function": search.find_function,
    "description": "Locate a Python function by name.",
    "parameters": {
        "name": "string"
    }
},
"open_project": {
    "function": project.open_project,
    "description": "Open a project directory and make it the active workspace.",
    "parameters": {
        "path": "string"
    }
},

"current_project": {
    "function": project.current_project,
    "description": "Return the active project directory.",
    "parameters": {}
},
    "run_command": {
    "function": shell.run_command,
    "description": "Execute a terminal command inside the workspace.",
    "parameters": {
        "command": "string"
    }
},

    "read_file": {
        "function": filesystem.read_file,
        "description": "Read a file from the workspace.",
        "parameters": {
            "filename": "string"
        }
    },

    "write_file": {
        "function": filesystem.write_file,
        "description": "Write content to a file.",
        "parameters": {
            "filename": "string",
            "content": "string"
        }
    },

    "append_file": {
        "function": filesystem.append_file,
        "description": "Append content to a file.",
        "parameters": {
            "filename": "string",
            "content": "string"
        }
    },

    "delete_file": {
        "function": filesystem.delete_file,
        "description": "Delete a file.",
        "parameters": {
            "filename": "string"
        }
    },

    "exists": {
        "function": filesystem.exists,
        "description": "Check whether a file exists.",
        "parameters": {
            "filename": "string"
        }
    },

    "rename_file": {
        "function": filesystem.rename_file,
        "description": "Rename a file.",
        "parameters": {
            "old_name": "string",
            "new_name": "string"
        }
    },

    "copy_file": {
        "function": filesystem.copy_file,
        "description": "Copy a file.",
        "parameters": {
            "source": "string",
            "destination": "string"
        }
    },

    "move_file": {
        "function": filesystem.move_file,
        "description": "Move a file.",
        "parameters": {
            "source": "string",
            "destination": "string"
        }
    },

    "list_files": {
        "function": filesystem.list_files,
        "description": "List all files.",
        "parameters": {}
    },

    "tree": {
        "function": filesystem.tree,
        "description": "Show the workspace tree.",
        "parameters": {}
    },

    "make_directory": {
        "function": filesystem.make_directory,
        "description": "Create a directory.",
        "parameters": {
            "folder": "string"
        }
    },

    "read_json": {
        "function": filesystem.read_json,
        "description": "Read a JSON file.",
        "parameters": {
            "filename": "string"
        }
    },

    "write_json": {
        "function": filesystem.write_json,
        "description": "Write a JSON file.",
        "parameters": {
            "filename": "string",
            "data": "string"
        }
    }

}
loader = PluginLoader()

TOOLS.update(
    loader.load_plugins()
)