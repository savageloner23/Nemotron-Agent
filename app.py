from core.agent import Agent
from core.context import load_system_prompt
from core.project import project_manager
from core.banner import show_banner
from core.cli import CLI


def main():

    agent = Agent()
    cli = CLI()

    print(f"ACTIVE PROJECT: {project_manager.get_project()}")

    messages = [
        {
            "role": "system",
            "content": load_system_prompt()
        }
    ]

    show_banner()

    while True:

        user = cli.input().strip()

        if not user:
            continue

        if user.lower() in ("exit", "quit"):
            print("\nGoodbye!\n")
            break

        messages.append(
            {
                "role": "user",
                "content": user
            }
        )

        answer = agent.run(messages)

        if not isinstance(answer, str):
            answer = str(answer)

        answer = (
            answer.replace("<think>", "")
                  .replace("</think>", "")
                  .strip()
        )

        cli.output(answer)

        messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )


if __name__ == "__main__":
    main()