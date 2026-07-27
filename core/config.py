from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()


@dataclass(frozen=True)
class Settings:
    api_key: str
    tavily_api_key: str
    base_url: str
    model: str
    temperature: float
    top_p: float
    max_tokens: int
    reasoning_budget: int
    enable_thinking: bool


settings = Settings(
    api_key=os.getenv("NVIDIA_API_KEY", ""),

    tavily_api_key=os.getenv(
        "TAVILY_API_KEY",
        ""
    ),

    base_url=os.getenv(
        "BASE_URL",
        "https://integrate.api.nvidia.com/v1"
    ),

    model=os.getenv(
        "MODEL",
        "nvidia/nemotron-3-ultra-550b-a55b"
    ),

    temperature=float(
        os.getenv("TEMPERATURE", "0.2")
    ),

    top_p=float(
        os.getenv("TOP_P", "0.95")
    ),

    max_tokens=int(
        os.getenv("MAX_TOKENS", "8192")
    ),

    reasoning_budget=int(
        os.getenv("REASONING_BUDGET", "8192")
    ),

    enable_thinking=os.getenv(
        "ENABLE_THINKING",
        "true"
    ).lower() == "true",
)