# Prompts used

## 1. Fix the three failing tests
Prompt:
<paste the exact fix prompt you sent to the agent>

What I got: three separate commits, pytest -q gives 3 passed.
What I did myself: I diagnosed the root causes by reading feed.py and the tests, then had the agent apply the fixes.
Caveat: the agent had to set PYTHONPATH to import jobfeed in its environment. <say what you found when you tried plain `pytest -q`>