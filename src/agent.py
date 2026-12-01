# src/agent.py (updated)
"""Base Agent module with a simple LangChain prototype.

The :class:`BaseAgent` is an abstract scaffold.  Below we provide a concrete
implementation ``LangChainEchoAgent`` that uses LangChain's ``ChatOpenAI``
to echo the supplied user message.  If an OpenAI API key is not available in
the environment, the agent falls back to a deterministic local echo – this
keeps the example runnable without external credentials.

To customise, replace the ``run`` body with any LangChain chain, tool set, or
retrieval‑augmented workflow you need.
"""

from __future__ import annotations

import abc
import os
from typing import Any, Dict

# Optional LangChain import – only required when an OpenAI key is present.
# Import lazily to avoid import errors if the package is not installed.
try:
    from langchain_openai import ChatOpenAI
except Exception:  # pragma: no cover
    ChatOpenAI = None  # type: ignore[misc]


class BaseAgent(abc.ABC):
    """Abstract base class for an AI Agent.

    Subclass this and implement :meth:`run` to define the agent's behaviour.
    """

    def __init__(self, **config: Any) -> None:
        self.config: Dict[str, Any] = config

    @abc.abstractmethod
    def run(self, *args: Any, **kwargs: Any) -> Any:
        """Execute the agent.

        Return whatever the agent produces – a string, a response object, etc.
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(config={self.config})"


class LangChainEchoAgent(BaseAgent):
    """A minimal concrete agent using LangChain.

    * If ``OPENAI_API_KEY`` is present, it creates a ``ChatOpenAI`` instance
      (model ``gpt-4o-mini``) and sends the first positional argument as the
      user message.
    * Otherwise it simply returns ``"Echo: " + message``.
    """

    def __init__(self, model: str = "gpt-4o-mini", **config: Any) -> None:
        super().__init__(**config)
        self.model_name = model
        self._client = None
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key and ChatOpenAI:  # pragma: no cover – requires external key
            self._client = ChatOpenAI(model=self.model_name, api_key=api_key)

    def run(self, message: str, **kwargs: Any) -> str:
        """Return a response for *message*.

        When an OpenAI client is available we call the model; otherwise we fall
        back to a deterministic echo.  ``kwargs`` are ignored for this simple
        example but are kept for API compatibility with more complex agents.
        """
        if self._client:
            # LangChain expects a list of messages; we send a single user msg.
            response = self._client.invoke([{"role": "user", "content": message}])
            # ``response`` is a ``ChatMessage``; ``content`` holds the text.
            return response.content  # type: ignore[no-any-return]
        # Fallback local behaviour
        return f"Echo: {message}"

# Example usage (executed when the module is run directly)
if __name__ == "__main__":  # pragma: no cover
    agent = LangChainEchoAgent()
    print(agent.run("Hello, world!"))
