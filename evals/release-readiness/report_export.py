"""Fictional report export used for a read-only review."""


def export_report(actor, report, render):
    if actor is None:
        return 401, None
    return 200, render(report)
