from basic_alg.binary_search.solution import binary_search


def test_binary_search():
    #判断空值
    assert binary_search([], 5) == -1
    #判断
    assert binary_search([1, 2, 3, 4, 5], 3) == 2
    assert binary_search([1, 2, 3, 4, 5], 1) == 0
    assert binary_search([1, 2, 3, 4, 5], 5) == 4
    assert binary_search([1, 2, 3, 4, 5], 0) == -1
    assert binary_search([1, 2, 3, 4, 5], 6) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1
    assert binary_search([-5, -2, 0, 3, 8], -2) == 1

if __name__ == "__main__":
    test_binary_search()