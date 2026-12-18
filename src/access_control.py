"""Access control for the knowledge base (internship task 1).

Simple role rules:
- admin: can read, update, delete and roll back the knowledge base.
- agent: can only read it.
- customer: cannot touch it at all.
- unknown role or unknown action: denied (safe default).
"""

PERMISSIONS = {
    "admin": {"read", "update", "delete", "rollback"},
    "agent": {"read"},
    "customer": set(),
}


def is_allowed(role, action):
    """Return True only if this role may do this action."""
    if not role or not action:
        return False
    allowed = PERMISSIONS.get(str(role).strip().lower())
    if allowed is None:
        return False
    return str(action).strip().lower() in allowed


def require(role, action):
    """Raise PermissionError if the role may not do the action."""
    if not is_allowed(role, action):
        raise PermissionError(f"role '{role}' is not allowed to '{action}'")
    return True