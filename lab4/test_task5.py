# Группировка по длине (pytest)
def group_by_length(words):
    result = {}
    for word in words:
        result.setdefault(len(word), []).append(word)
    return result

def test_different_lengths():
    assert group_by_length(["a", "bb", "ccc", "dd"]) == {
        1: ["a"], 2: ["bb", "dd"], 3: ["ccc"]
    }

def test_same_length():
    assert group_by_length(["кот", "дом", "лес"]) == {3: ["кот", "дом", "лес"]}

def test_empty_list():
    assert group_by_length([]) == {}

def test_empty_strings():
    assert group_by_length(["", "a", ""]) == {0: ["", ""], 1: ["a"]}