"""Kiểm tra các trường hợp nghiệp vụ của van_don.py."""

import random
import time

from van_don import (
    has_duplicate_v1,
    has_duplicate_v2,
    print_check_message,
)


def check_both(codes, expected):
    assert has_duplicate_v1(codes) is expected
    assert has_duplicate_v2(codes) is expected


def test_batch_without_duplicates():
    codes = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    check_both(codes, False)
    assert print_check_message(codes) == "Không có mã trùng, in 5 vận đơn."


def test_normalized_duplicates():
    codes = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    check_both(codes, True)
    assert print_check_message(codes) == "Phát hiện mã vận đơn trùng, dừng in."


def test_duplicate_at_both_ends():
    codes = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    check_both(codes, True)
    assert print_check_message(codes) == "Phát hiện mã vận đơn trùng, dừng in."


def test_input_is_not_modified():
    codes = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    original = codes.copy()
    has_duplicate_v1(codes)
    assert codes == original
    has_duplicate_v2(codes)
    assert codes == original


def test_empty_batch():
    check_both([], False)
    assert print_check_message([]) == "Chưa có vận đơn để in."


def test_single_shipment():
    codes = ["SPX0001"]
    check_both(codes, False)
    assert print_check_message(codes) == "Không có mã trùng, in 1 vận đơn."


def test_large_batch_finishes_within_three_seconds():
    codes = [f"SPX{number:06d}" for number in range(100_000)]
    random.Random(1).shuffle(codes)
    start = time.perf_counter()
    assert print_check_message(codes) == (
        "Không có mã trùng, in 100000 vận đơn."
    )
    assert time.perf_counter() - start < 3


if __name__ == "__main__":
    tests = [
        test_batch_without_duplicates,
        test_normalized_duplicates,
        test_duplicate_at_both_ends,
        test_input_is_not_modified,
        test_empty_batch,
        test_single_shipment,
        test_large_batch_finishes_within_three_seconds,
    ]
    for test in tests:
        test()
    print(f"{len(tests)}/{len(tests)} tests passed.")
