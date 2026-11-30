# tests/test_agent.py
"""Basic tests for the BaseAgent scaffold."""

import pytest
from src.agent import BaseAgent

class DummyAgent(BaseAgent):
    def run(self, *args, **kwargs):
        return "dummy"

def test_dummy_agent_runs():
    agent = DummyAgent()
    assert agent.run() == "dummy"
    assert isinstance(agent, BaseAgent)
