"""Base Agent module.

This module provides a minimal scaffold for building a custom AI Agent.
You can extend the ``BaseAgent`` class with actual LangChain / LlamaIndex
logic, tools, memory, etc.
"""

from __future__ import annotations

import abc
from typing import Any, Dict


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
