import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from access_control import is_allowed, require


def test_admin_can_update():
    assert is_allowed("admin", "update") is True


def test_admin_can_rollback():
    assert is_allowed("admin", "rollback") is True


def test_agent_can_read():
    assert is_allowed("agent", "read") is True


def test_agent_cannot_update():
    assert is_allowed("agent", "update") is False


def test_customer_cannot_read():
    assert is_allowed("customer", "read") is False


def test_unknown_role_is_denied():
    assert is_allowed("hacker", "read") is False


def test_unknown_action_is_denied():
    assert is_allowed("admin", "fly") is False


def test_require_raises_for_customer_update():
    with pytest.raises(PermissionError):
        require("customer", "update")