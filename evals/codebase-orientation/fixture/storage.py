"""In-memory parcel status storage."""


def save_status(statuses, parcel_id, status):
    statuses[parcel_id] = status
