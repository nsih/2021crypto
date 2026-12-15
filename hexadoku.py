"""
헥사도쿠(16x16 스도쿠) 표를 만들고, 라운드마다 표를 민다.

- make_box   : 키에서 0~f 순열 16개(4x4 박스)를 만든다.
- make_table : 박스를 왼쪽 위에 놓고 나머지 칸을 채워 헥사도쿠 표를 만든다.
- shift_table: 한 라운드가 끝날 때마다 표를 민다.
"""
from __future__ import annotations

from typing import List, Optional

Grid = List[List[int]]

SIZE = 16  # 표 한 변의 칸 수, 표에 들어가는 값의 개수(0~f)
BOX = 4    # 박스 한 변의 칸 수
_ALL_VALUES = (1 << SIZE) - 1


def make_box(key: Grid) -> List[int]:
    """키 격자의 각 행 마지막 4비트로 0~f 순열 16개를 만든다.

    이미 나온 값이 또 나오면 그 자리를 비워 두었다가,
    아직 쓰이지 않은 값을 작은 것부터 앞자리에 채운다.
    """
    box: List[Optional[int]] = []
    for row in key:
        value = int(''.join(map(str, row[-4:])), 2)
        box.append(None if value in box else value)

    unused = iter([v for v in range(SIZE) if v not in box])
    return [next(unused) if v is None else v for v in box]


def make_table(box: List[int]) -> Grid:
    """박스를 표의 왼쪽 위 4x4에 두고 나머지 칸을 채운 헥사도쿠 표를 만든다.

    빈 칸을 행 순서대로 돌며 작은 값부터 넣어 보는 백트래킹으로 찾은 첫 번째 해를 쓴다.
    탐색 순서가 달라지면 다른 표가 나와 기존 암호문을 풀 수 없으므로 순서를 바꾸면 안 된다.
    """
    table: List[List[Optional[int]]] = [[None] * SIZE for _ in range(SIZE)]
    for i, value in enumerate(box):
        table[i // BOX][i % BOX] = value

    if not _fill(table):
        raise ValueError('헥사도쿠 표를 완성할 수 없습니다. 박스는 0~f 순열이어야 합니다.')
    return table  # type: ignore[return-value]


def _box_index(r: int, c: int) -> int:
    return (r // BOX) * BOX + c // BOX


def _fill(table: List[List[Optional[int]]]) -> bool:
    """빈 칸(None)을 채운다. 행·열·박스마다 이미 쓴 값을 비트마스크로 기억한다."""
    used_in_row = [0] * SIZE
    used_in_col = [0] * SIZE
    used_in_box = [0] * SIZE
    empty = []

    for r in range(SIZE):
        for c in range(SIZE):
            value = table[r][c]
            if value is None:
                empty.append((r, c, _box_index(r, c)))
            else:
                bit = 1 << value
                used_in_row[r] |= bit
                used_in_col[c] |= bit
                used_in_box[_box_index(r, c)] |= bit

    def fill_from(k: int) -> bool:
        if k == len(empty):
            return True

        r, c, b = empty[k]
        candidates = ~(used_in_row[r] | used_in_col[c] | used_in_box[b]) & _ALL_VALUES
        while candidates:
            bit = candidates & -candidates  # 가장 작은 값부터 시도
            candidates ^= bit

            table[r][c] = bit.bit_length() - 1
            used_in_row[r] |= bit
            used_in_col[c] |= bit
            used_in_box[b] |= bit

            if fill_from(k + 1):
                return True

            used_in_row[r] ^= bit
            used_in_col[c] ^= bit
            used_in_box[b] ^= bit

        table[r][c] = None
        return False

    return fill_from(0)


def _shifted(i: int, step: int) -> int:
    """행(또는 열) 번호 i를 박스 안에서 step칸, 박스 단위로도 step칸 민 위치."""
    box, cell = divmod(i, BOX)
    return (box + step) % BOX * BOX + (cell + step) % BOX


def shift_table(table: Grid, round_no: int) -> Grid:
    """round_no 라운드가 끝난 뒤의 표를 돌려준다.

    짝수 라운드는 열을 오른쪽으로, 홀수 라운드는 행을 아래로 민다.
    한 번 밀 때마다 각 박스 안에서 한 칸, 박스 자체도 한 칸(4칸) 움직이고,
    끝을 넘어간 줄은 반대편으로 돌아온다.
    """
    shifted = [[0] * SIZE for _ in range(SIZE)]
    for r in range(SIZE):
        for c in range(SIZE):
            if round_no % 2 == 0:
                shifted[r][_shifted(c, 1)] = table[r][c]
            else:
                shifted[_shifted(r, 1)][c] = table[r][c]
    return shifted
