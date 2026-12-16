import unittest

from study import average_minutes, format_duration, summary, total_minutes


class StudyTests(unittest.TestCase):
    def test_empty_day(self):
        self.assertEqual(total_minutes([]), 0)

    def test_several_sessions(self):
        self.assertEqual(total_minutes([25, 15, 30]), 70)

    def test_less_than_hour(self):
        self.assertEqual(format_duration(59), "0 ч 59 мин")

    def test_full_hour(self):
        self.assertEqual(format_duration(60), "1 ч 0 мин")

    def test_hour_and_minutes(self):
        self.assertEqual(format_duration(70), "1 ч 10 мин")

    def test_average(self):
        self.assertEqual(average_minutes([25, 15, 20]), 20)

    def test_no_sessions(self):
        self.assertEqual(average_minutes([]), 0)
        self.assertIn("Занятий: 0", summary([]))

    def test_daily_summary(self):
        self.assertEqual(
            summary([25, 15, 30]),
            "Учебное время за день: 1 ч 10 мин\nЗанятий: 3\nВ среднем: 23.3 мин",
        )
