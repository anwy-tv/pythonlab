# Выравнивание списка (pytest)
def flatten_list(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

def test_flat():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]

def test_nested():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]

def test_deep():
    assert flatten_list([[[[[1]]]], 2]) == [1, 2]

def test_empty_sublists():
    assert flatten_list([[], 1, [[], []], 2]) == [1, 2]

def test_empty():
    assert flatten_list([]) == []