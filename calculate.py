def fence_length(sides, driveways, separate_wickets):
    if not sides or any(v < 0 for v in [*sides, *driveways, *separate_wickets]):
        raise ValueError('Проверьте длины')
    length = sum(sides) - sum(driveways) - sum(separate_wickets)
    if length < 0:
        raise ValueError('Проёмы превышают общую длину')
    return round(length, 3)


if __name__ == '__main__':
    assert fence_length([35], [4], [1]) == 30
    assert fence_length([35], [4], []) == 31
    assert fence_length([15, 15], [], []) == 30
    assert fence_length([0.1, 0.2], [], []) == 0.3
    print('Проверено 4 примера')
