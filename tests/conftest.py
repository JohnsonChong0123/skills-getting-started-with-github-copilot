import copy
import pytest

from src import app as app_module


# Preserve the initial activities state and restore before each test
_ORIGINAL_ACTIVITIES = copy.deepcopy(app_module.activities)


@pytest.fixture(autouse=True)
def reset_activities():
    # Restore a fresh copy of the original activities for each test
    app_module.activities = copy.deepcopy(_ORIGINAL_ACTIVITIES)
    yield
