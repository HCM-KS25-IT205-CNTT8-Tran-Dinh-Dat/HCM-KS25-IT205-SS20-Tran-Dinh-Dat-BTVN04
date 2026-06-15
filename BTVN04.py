import unittest
from main import calculate_actual_pay


class TestCalculateActualPay(unittest.TestCase):

    def test_active_player(self):
        """
        Test Case 1:
        Tuyển thủ Active nhận 100% lương.
        """
        player = {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        }

        expected = 5000.0
        actual = calculate_actual_pay(player)

        self.assertEqual(expected, actual)

    def test_benched_player(self):
        """
        Test Case 2:
        Tuyển thủ Benched nhận 50% lương.
        """
        player = {
            "player_id": "P02",
            "name": "Gumayusi",
            "role": "ADC",
            "salary": 4000.0,
            "status": "Benched"
        }

        expected = 2000.0
        actual = calculate_actual_pay(player)

        self.assertEqual(expected, actual)


if __name__ == "__main__":
    unittest.main()