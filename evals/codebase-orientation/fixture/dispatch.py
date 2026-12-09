"""Receipt queue and independent worker."""


def enqueue_receipt(pending, parcel_id):
    pending.append(parcel_id)


def process_next(pending, receipts):
    if pending:
        receipts.append(f"Receipt for {pending.pop(0)}")
