from core.paths import PROJECT_ROOT

PROMPT_PATH = PROJECT_ROOT / "prompts" / "system.md"


def load_system_prompt():

    return PROMPT_PATH.read_text(
        encoding="utf-8"
    )