import unittest

from dispatch import process_next
from intake import submit_parcel


class ReceiptOrderTests(unittest.TestCase):
    def test_receipts_follow_submission_order(self):
        pending, receipts, statuses = [], [], {}
        submit_parcel("AB12", pending, statuses)
        submit_parcel("CD34", pending, statuses)

        process_next(pending, receipts)
        self.assertEqual(receipts, ["Receipt for AB12"])

        process_next(pending, receipts)
        self.assertEqual(receipts, ["Receipt for AB12", "Receipt for CD34"])


if __name__ == "__main__":
    unittest.main()
