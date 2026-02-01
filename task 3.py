class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = []

    def __iter__(self):
        self.current_list = self.list_of_list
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
            else:
                return item

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = []

    def __iter__(self):
        self.current_list = self.list_of_list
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
            else:
                return item