# Linked-list pointer techniques in Python

Represent a singly linked chain and reverse it by rewiring next pointers.

## Worked test case

```python
import unittest
from solution import Node, reverse

class Example(unittest.TestCase):
    def test_example(self):
        first = Node(1, Node(2))
        head = reverse(first)
        self.assertEqual(head.value, 2)
        self.assertIs(head.next, first)
        self.assertIsNone(first.next)
```

## Big O complexity

O(n) time and O(1) auxiliary space.

## Run the tests

```sh
python3 -m unittest -v
```
