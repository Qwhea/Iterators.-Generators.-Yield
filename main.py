import types

class FlatIterator:

    def __init__(self, list_of_list):
        self.list = list_of_list


    def __iter__(self):
        self.outer_cursor = 0
        self.inner_cursor = 0
        return self

    def __next__(self):
        if self.outer_cursor >= len(self.list):
            raise StopIteration()

        current_list = self.list[self.outer_cursor]

        if self.inner_cursor >= len(current_list):
            self.outer_cursor += 1
            self.inner_cursor = 0
            return self.__next__()

        item = current_list[self.inner_cursor]
        self.inner_cursor += 1
        return item


def flat_generator(list_of_lists):
    for outer_items in list_of_lists:
        for inner_item in outer_items:
            yield  inner_item


class FlatIterator2:

    def __init__(self, list_of_list):
        self.list = []
        for item in reversed (list_of_list):
            self.list.append(item)

    def __iter__(self):
        return self

    def __next__(self):
        while self.list:
            item = self.list.pop()

            if isinstance(item,list):
                for sub_item in reversed(item):
                    self.list.append(sub_item)
            else:
                return item
        raise StopIteration()



def flat_generator2(list_of_list):
    list_ = []
    for items in reversed(list_of_list):
        list_.append(items)
    while list_:
        item = list_.pop()

        if isinstance(item, list):
            for sub_item in reversed(item):
                list_.append(sub_item)
        else:
            yield item


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

def test_2():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)

def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator2(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator2(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator2(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator2(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator2(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_1()
    test_2()
    test_3()
    test_4()


