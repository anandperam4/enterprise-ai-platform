import os

from dotenv import load_dotenv

from agents import (
    set_tracing_disabled,
)


load_dotenv()


def configure_tracing():

    openai_disabled = (
        os.getenv(
            "OPENAI_AGENTS_DISABLE_TRACING",
            "0"
        )
        == "1"
    )

    set_tracing_disabled(
        openai_disabled
    )


    print(
        "OpenAI tracing:",
        "disabled"
        if openai_disabled
        else "enabled"
    )


    print(
        "LangSmith tracing:",
        os.getenv(
            "LANGSMITH_TRACING",
            "false"
        )
    )


    print(
        "LangSmith project:",
        os.getenv(
            "LANGSMITH_PROJECT",
            "default"
        )
    )