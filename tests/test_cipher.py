"""실행: 저장소 최상위에서 `python3 -m unittest`"""
import contextlib
import io
import unittest
from unittest import mock

import decryption
import encryption
from cipher import (
    ROUNDS, bytes_to_grid, decrypt, derive_key, encrypt, grid_to_bytes,
    permute, shift_key, unpermute,
)
from hexadoku import BOX, SIZE, make_box, make_table, shift_table

# 리팩터링 전 v1.1 코드(fd4d7a7)로 만든 (평문, 키, 암호문).
# 이 값이 바뀌면 기존 암호문을 풀 수 없게 된 것이다.
GOLDEN = [
    ('안녕하세요!!!', 'This is Key!',
     '5c8f6b36c00d567e4734858e4a37592d7da0f020293ba32fb14d71cdd933d693'),
    ('', 'key0',
     ''),
    ('A' * 32, 'key3',
     '3dc44a6a134a0af2cd6b80df9d397513f65a770d7d44d3b70c6f133058b3a6dd'),
    ('A' * 33, 'key8',
     '0a55b74da8d6722c3c975f2306ab0511712cca3ff9d6ec018e7a4f298a096b13'
     '283c674dadd5763c5c8b17418eaa090170a6a267ebf6a8090ef36da906697a17'),
    ('헥사도쿠에서 아이디어를 얻은 암호 알고리즘입니다. 여러 블록을 확인합니다.', 'key10',
     '115bda6158ae1b84f9202e03ef81c5a7fc4a39fecc40653fd85ca38ce3a40302'
     'beedecf1f16593f454a32a6ee503efb4f5301e71428441b95a6d0adb65fc23d1'
     'cd6a8862eaba3d93f9240ea7bfc1c5d7d8fe3322a8916842c6213086c56325de'
     '09c255037683f232ea3fa6842048feedda528ec9ffa465bf8ff90537f5bf787d'),
    ('🔐 Hexa Encryption 🔐 테스트 ' * 3, 'key18',
     '43c8eb9ca5aaa82fc3c9b72aea3102e34f6f909fef69ff5949b54592d75e061c'
     '1781667e71bba75f5836a261cb11720e6b01b5c9635d1c5947906a42d666e54d'
     '50dd7170ecace03d6251f87670f59303548975c13646a8558db16b56d563e929'
     '18f756a0254fda5c129551b7edd145327c5be592471b6e34bcf1d360f016ccbf'),
    ('The quick brown fox jumps over the lazy dog. 0123456789 !@#$%^&*()', 'key20',
     '9118a5fe78c01e22c43e2aeffd75d10ebc51c9589b5e273485534439127939d4'
     'b707a4b978cd391d908d8803b5b2d15c891fcd878315870c0f872f0c97fdb09e'
     'd343fc31ff88f51f503d033a0477ca1c4b07fdb9024711d42ea3040f5adbc67c'),
    ('a\tb\nc', 'key22',
     'acb0c707cf08e7f681cf615db38da2aba93f3d4b45ac2bba85f04cdc0f66c4c9'),
    ('zero\x00inside\x00bytes', 'key24',
     'd923d813dd8d6d150489fef561572de51df24695b33bcc4a724dc06c4bd8f2db'),
    (''.join(chr(32 + (i * 37) % 95) for i in range(100)), 'key28',
     'ecfbfca6625eb7a9318a463a6f80e061cf0b697f8da0eef37aa4a19eba3586ca'
     'aa5b0ebb54693f1ea890c466383654ae4e67c564b0f230918f46a80f519ee8af'
     '6dfdff864dbda03912a10b49a03f7f5eee49217eaf6ee67b2938384584e072ff'
     '115d5c32612aac86248bc01cf0db58f2cf071602380cf613bbd496523b7e0431'),
    ('same block same block same blockSAME BLOCK', 'This is Key!',
     '8ffcf6803cb7f587560717c483bfce76c457390d4df1bf5fc53220d91e80426e'
     'af7de6901cb74521473585844abe59277ea0f90022eba75dc14d21dd11334693'),
]


class CompatibilityTest(unittest.TestCase):
    def test_encrypt_matches_v1_1(self):
        for plaintext, password, ciphertext in GOLDEN:
            with self.subTest(plaintext=plaintext[:20], password=password):
                self.assertEqual(encrypt(plaintext, password), ciphertext)

    def test_decrypt_restores_plaintext(self):
        for plaintext, password, ciphertext in GOLDEN:
            with self.subTest(plaintext=plaintext[:20], password=password):
                self.assertEqual(decrypt(ciphertext, password), plaintext.encode('utf-8'))


class DecryptInputTest(unittest.TestCase):
    def test_accepts_uppercase_and_surrounding_spaces(self):
        _, password, ciphertext = GOLDEN[0]
        self.assertEqual(decrypt(f'  {ciphertext.upper()}\n', password), '안녕하세요!!!'.encode())

    def test_rejects_non_hex(self):
        with self.assertRaises(ValueError):
            decrypt('zz', 'key')

    def test_rejects_partial_block(self):
        with self.assertRaises(ValueError):
            decrypt('00' * 31, 'key')


class HexadokuTest(unittest.TestCase):
    def setUp(self):
        self.box = make_box(derive_key('This is Key!'))
        self.table = make_table(self.box)

    def test_box_is_permutation_of_0_to_f(self):
        self.assertEqual(sorted(self.box), list(range(SIZE)))
        # 2·8·9·11·12·14·15번 행의 값은 앞에서 이미 나와, 남은 값 1·2·3·5·8·a·d가 차례로 들어간다.
        self.assertEqual(self.box, [14, 7, 1, 11, 15, 12, 9, 0, 2, 3, 4, 5, 8, 6, 10, 13])

    def test_table_is_valid_hexadoku(self):
        values = set(range(SIZE))
        for i in range(SIZE):
            self.assertEqual(set(self.table[i]), values)
            self.assertEqual({row[i] for row in self.table}, values)
            r0, c0 = i // BOX * BOX, i % BOX * BOX
            self.assertEqual({self.table[r0 + y][c0 + x]
                              for y in range(BOX) for x in range(BOX)}, values)

    def test_box_sits_top_left(self):
        top_left = [self.table[r][c] for r in range(BOX) for c in range(BOX)]
        self.assertEqual(top_left, self.box)

    def test_table_and_key_return_after_all_rounds(self):
        # 라운드 표·키를 한 번만 계산해 모든 블록에 쓰려면 이 조건이 필요하다.
        table, key = self.table, derive_key('This is Key!')
        for round_no in range(ROUNDS):
            table, key = shift_table(table, round_no), shift_key(key)
        self.assertEqual(table, self.table)
        self.assertEqual(key, derive_key('This is Key!'))


class BlockTest(unittest.TestCase):
    def test_grid_round_trip(self):
        block = bytes(range(32))
        self.assertEqual(grid_to_bytes(bytes_to_grid(block)), block)

    def test_unpermute_inverts_permute(self):
        table = make_table(make_box(derive_key('This is Key!')))
        state = bytes_to_grid(bytes(range(100, 132)))
        self.assertEqual(unpermute(permute(state, table), table), state)


class CliTest(unittest.TestCase):
    def run_cli(self, module, *answers):
        """main()을 실행하고 (출력, 종료 코드)를 돌려준다. 정상 종료면 코드는 None."""
        output = io.StringIO()
        exit_code = None
        with mock.patch('builtins.input', side_effect=answers), \
                contextlib.redirect_stdout(output):
            try:
                module.main()
            except SystemExit as exit_:
                exit_code = exit_.code
        return output.getvalue(), exit_code

    def test_encryption_prints_ciphertext(self):
        plaintext, password, ciphertext = GOLDEN[0]
        output, exit_code = self.run_cli(encryption, plaintext, password)
        self.assertIn(ciphertext + '\n', output)
        self.assertIsNone(exit_code)

    def test_decryption_prints_plaintext(self):
        plaintext, password, ciphertext = GOLDEN[0]
        output, exit_code = self.run_cli(decryption, ciphertext, password)
        self.assertIn(plaintext + '\n', output)
        self.assertIsNone(exit_code)

    def test_decryption_reports_bad_input(self):
        output, exit_code = self.run_cli(decryption, 'not hex', 'key')
        self.assertIn('복호화할 수 없습니다', output)
        self.assertEqual(exit_code, 1)


if __name__ == '__main__':
    unittest.main()
