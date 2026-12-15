"""
Hexa Encryption 암호화/복호화.

- 블록: 평문 32바이트(256비트)를 16x16 비트 격자로 본다.
- 키  : SHA-256(비밀번호) 256비트를 같은 방식으로 16x16 격자로 본다.
- 라운드(16회): 헥사도쿠 표로 비트 자리를 바꾸고(permute), 라운드 키와 XOR 한다.
  라운드가 끝날 때마다 표(shift_table)와 키(shift_key)를 민다.

표와 키는 16라운드가 지나면 처음 상태로 돌아오므로, 라운드별 표·키를
비밀번호마다 한 번만 계산해(round_schedule) 모든 블록에 똑같이 쓴다.
"""
from __future__ import annotations

import hashlib
from typing import Iterator, List, Tuple

from hexadoku import BOX, SIZE, Grid, make_box, make_table, shift_table

BLOCK_BYTES = SIZE * SIZE // 8  # 32바이트 = 256비트
ROUNDS = 16

Schedule = List[Tuple[Grid, Grid]]  # 라운드별 (헥사도쿠 표, 키)


# ---------- 바이트 <-> 비트 격자 ----------

def bytes_to_grid(block: bytes) -> Grid:
    """32바이트를 16x16 비트 격자로 바꾼다. 앞 바이트의 상위 비트가 [0][0]이다."""
    bits = format(int.from_bytes(block, 'big'), f'0{SIZE * SIZE}b')
    return [[int(b) for b in bits[r * SIZE:(r + 1) * SIZE]] for r in range(SIZE)]


def grid_to_bytes(grid: Grid) -> bytes:
    bits = ''.join(str(b) for row in grid for b in row)
    return int(bits, 2).to_bytes(BLOCK_BYTES, 'big')


# ---------- 키 ----------

def derive_key(password: str) -> Grid:
    """비밀번호의 SHA-256 해시를 16x16 키 격자로 만든다."""
    return bytes_to_grid(hashlib.sha256(password.encode('utf-8')).digest())


def shift_key(key: Grid) -> Grid:
    """키 격자를 오른쪽 아래 대각선으로 한 칸 민다. 끝을 넘어간 칸은 반대편으로 돌아온다."""
    return [[key[(r - 1) % SIZE][(c - 1) % SIZE] for c in range(SIZE)] for r in range(SIZE)]


def round_schedule(password: str) -> Schedule:
    """라운드마다 쓸 (헥사도쿠 표, 키) 목록을 만든다."""
    key = derive_key(password)
    table = make_table(make_box(key))

    schedule = []
    for round_no in range(ROUNDS):
        schedule.append((table, key))
        table = shift_table(table, round_no)
        key = shift_key(key)
    return schedule


# ---------- 라운드 연산 ----------

def _source(table: Grid, r: int, c: int) -> Tuple[int, int]:
    """전치 후 (r, c) 칸에 들어갈 비트가 원래 있던 위치.

    표의 왼쪽 위 박스 값 table[r//4][c//4]가 가져올 4x4 원본 블록을,
    칸 값 table[r][c]가 그 블록 안의 위치를 정한다.
    """
    block = table[r // BOX][c // BOX]
    cell = table[r][c]
    return (block // BOX) * BOX + cell // BOX, (block % BOX) * BOX + cell % BOX


def permute(state: Grid, table: Grid) -> Grid:
    result = [[0] * SIZE for _ in range(SIZE)]
    for r in range(SIZE):
        for c in range(SIZE):
            sr, sc = _source(table, r, c)
            result[r][c] = state[sr][sc]
    return result


def unpermute(state: Grid, table: Grid) -> Grid:
    result = [[0] * SIZE for _ in range(SIZE)]
    for r in range(SIZE):
        for c in range(SIZE):
            sr, sc = _source(table, r, c)
            result[sr][sc] = state[r][c]
    return result


def xor(a: Grid, b: Grid) -> Grid:
    return [[x ^ y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def encrypt_block(block: bytes, schedule: Schedule) -> bytes:
    state = bytes_to_grid(block)
    for table, key in schedule:
        state = xor(permute(state, table), key)
    return grid_to_bytes(state)


def decrypt_block(block: bytes, schedule: Schedule) -> bytes:
    state = bytes_to_grid(block)
    for table, key in reversed(schedule):
        state = unpermute(xor(state, key), table)
    return grid_to_bytes(state)


# ---------- 패딩과 공개 함수 ----------

def pad(data: bytes) -> bytes:
    """32바이트의 배수가 되도록 뒤에 0x00을 채운다."""
    return data + bytes(-len(data) % BLOCK_BYTES)


def unpad(data: bytes) -> bytes:
    return data.rstrip(b'\x00')


def _blocks(data: bytes) -> Iterator[bytes]:
    for i in range(0, len(data), BLOCK_BYTES):
        yield data[i:i + BLOCK_BYTES]


def encrypt(plaintext: str, password: str) -> str:
    """평문을 암호화해 16진수 문자열로 돌려준다."""
    schedule = round_schedule(password)
    data = pad(plaintext.encode('utf-8'))
    return b''.join(encrypt_block(block, schedule) for block in _blocks(data)).hex()


def decrypt(ciphertext: str, password: str) -> bytes:
    """16진수 암호문을 복호화해 평문 바이트를 돌려준다. 뒤에 붙은 0x00 패딩은 지운다.

    암호문이 16진수가 아니거나 길이가 32바이트의 배수가 아니면 ValueError를 낸다.
    """
    try:
        data = bytes.fromhex(ciphertext)
    except ValueError:
        raise ValueError('암호문은 16진수 문자열이어야 합니다.') from None
    if len(data) % BLOCK_BYTES:
        raise ValueError(f'암호문 길이는 16진수 {BLOCK_BYTES * 2}자리의 배수여야 합니다.')

    schedule = round_schedule(password)
    return unpad(b''.join(decrypt_block(block, schedule) for block in _blocks(data)))
