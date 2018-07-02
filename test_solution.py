import unittest

from solution import Node, reverse


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        first = Node(1, Node(2))
        head = reverse(first)
        self.assertEqual(head.value, 2)
        self.assertIs(head.next, first)
        self.assertIsNone(first.next)

    def test_case_2(self):
        self.assertIsNone(reverse(None))


if __name__ == "__main__":
    unittest.main()
