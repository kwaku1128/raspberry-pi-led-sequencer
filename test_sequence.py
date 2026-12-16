import unittest
from led_sequence import sequence


class SequenceTests(unittest.TestCase):
    def test_full_pattern(self):
        events = []
        sequence(lambda *event: events.append(event), events.append)
        expected = [(7, True), .5, (7, False), (11, True), .5, (11, False),
                    (13, True), .5, (13, False)]
        self.assertEqual(events, expected * 7)

    def test_interrupt_turns_off_active_led(self):
        events = []

        def interrupt(seconds):
            raise KeyboardInterrupt

        with self.assertRaises(KeyboardInterrupt):
            sequence(lambda *event: events.append(event), interrupt)
        self.assertEqual(events, [(7, True), (7, False)])


if __name__ == "__main__":
    unittest.main()
