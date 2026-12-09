"""Parcel intake entry point."""
from dispatch import enqueue_receipt
from storage import save_status


def submit_parcel(label, pending, statuses):
    parcel_id = label.strip().upper()
    if not parcel_id:
        raise ValueError("A parcel label is required")
    save_status(statuses, parcel_id, "accepted")
    enqueue_receipt(pending, parcel_id)
    return {"parcel_id": parcel_id, "status": "accepted"}
