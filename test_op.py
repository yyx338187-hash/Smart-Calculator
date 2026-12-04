import unittest
import operations as cal


class TestOperations(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(
            cal.addition(5, 3),
            (True, 8)
        )


if __name__ == "__main__":
    unittest.main()