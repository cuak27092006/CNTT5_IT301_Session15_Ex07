from flash_sale import insert_sorted


def test_empty_board():
    board = []
    pos = insert_sorted(board, 59)
    assert pos == 0
    assert board == [59]


def test_cheapest_item():
    board = [49, 79, 99]
    pos = insert_sorted(board, 29)
    assert pos == 0
    assert board == [29, 49, 79, 99]


def test_most_expensive_item():
    board = [49, 79, 99]
    pos = insert_sorted(board, 199)
    assert pos == 3
    assert board == [49, 79, 99, 199]


def test_duplicate_price_goes_after():
    board = [49, 79, 99, 99, 149]
    pos = insert_sorted(board, 99)
    assert pos == 4
    assert board == [49, 79, 99, 99, 99, 149]


def test_middle_price():
    board = [49, 79, 99, 99, 149]
    pos = insert_sorted(board, 89)
    assert pos == 2
    assert board == [49, 79, 89, 99, 99, 149]
