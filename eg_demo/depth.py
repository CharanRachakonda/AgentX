"""Standalone Python fixture for the ExecutionGuard demo. No app dependencies."""


def stage_and_marker(messages):
    if messages >= 10:
        return 2, 100
    if messages >= 5:
        return 1, 55
    return 0, 10
