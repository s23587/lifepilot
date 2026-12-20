LifePilot – Evaluation
Current Testing Status

The backend is tested using Pytest.

Test Coverage

Current automated tests cover:

Task creation
Task listing
Single task retrieval
Task updates
Task deletion
Invalid task data
Invalid priority and status
Missing task title
Negative estimated execution time
Basic task ownership isolation
Test Results

The latest full test run reported:

15 passed, 1 warning.

Known Limitations

The current tests do not yet evaluate:

AI extraction accuracy
Date recognition accuracy
Schedule conflict rate
Tool calling accuracy
RAG groundedness
AI latency
Cost per request

These metrics will be evaluated after implementing the corresponding AI modules.