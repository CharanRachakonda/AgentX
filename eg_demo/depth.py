"""Standalone Python fixture for the ExecutionGuard demo. No app dependencies."""


def stage_and_marker(messages):
    if messages >= 10:
        return 2, 100
    if messages >= 4:
        return 1, 50
    return 0, 10
