from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# User's home directory
HOME = Path.home()

# Main Nemotron folder
NEMOTRON_HOME = HOME / ".nemotron"

# Application folders
MEMORY_DIR = NEMOTRON_HOME / "memory"
LOG_DIR = NEMOTRON_HOME / "logs"
WORKSPACE_DIR = NEMOTRON_HOME / "workspace"
PLUGIN_DIR = NEMOTRON_HOME / "plugins"
CACHE_DIR = NEMOTRON_HOME / "cache"

# Create them automatically
for folder in (
    NEMOTRON_HOME,
    MEMORY_DIR,
    LOG_DIR,
    WORKSPACE_DIR,
    PLUGIN_DIR,
    CACHE_DIR,
):
    folder.mkdir(parents=True, exist_ok=True)