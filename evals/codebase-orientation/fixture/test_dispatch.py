import unittest

from dispatch import process_next
from intake import submit_parcel


class DispatchTests(unittest.TestCase):
    def test_worker_sends_receipt_after_submission(self):
        pending, receipts, statuses = [], [], {}
        result = submit_parcel(" ab12 ", pending, statuses)

        self.assertEqual(result, {"parcel_id": "AB12", "status": "accepted"})
        self.assertEqual(statuses, {"AB12": "accepted"})
        self.assertEqual(receipts, [])

        process_next(pending, receipts)
        self.assertEqual(receipts, ["Receipt for AB12"])

    def test_empty_label_is_rejected_without_changing_state(self):
        pending, statuses = [], {}
        with self.assertRaises(ValueError):
            submit_parcel(" ", pending, statuses)
        self.assertEqual((pending, statuses), ([], {}))
