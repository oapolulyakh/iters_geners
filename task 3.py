class FlatIterator:

    def __init__(self, list_of_lists):
        self.list_of_lists = list_of_lists

    def __iter__(self):
        self.current_list = self.list_of_lists
        self.index = 0
        self.stack = []
        return self

    def __next__(self):
        while True:
            if self.index >= len(self.current_list):
                if not self.stack:
                    raise StopIteration
                self.current_list, self.index = self.stack.pop()
                continue

            item = self.current_list[self.index]
            self.index += 1

            if isinstance(item, list):
                self.stack.append((self.current_list, self.index))
                self.current_list = item
                self.index = 0
                continue

            return item

def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()