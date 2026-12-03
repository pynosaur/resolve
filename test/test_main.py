#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.lookup import forward, is_address, reverse


class TestResolve(unittest.TestCase):

    def test_is_address(self):
        self.assertTrue(is_address("127.0.0.1"))
        self.assertTrue(is_address("::1"))
        self.assertFalse(is_address("localhost"))
        self.assertFalse(is_address("999.1.1.1"))

    def test_localhost_resolves_to_loopback(self):
        self.assertIn(("A", "127.0.0.1"), forward("localhost", "4"))

    def test_family_filter(self):
        for kind, _ in forward("localhost", "4"):
            self.assertEqual(kind, "A")

    def test_records_do_not_repeat(self):
        records = forward("localhost")
        self.assertEqual(len(records), len(set(records)))

    def test_literal_address_resolves_to_itself(self):
        self.assertEqual(forward("127.0.0.1"), [("A", "127.0.0.1")])

    def test_unknown_name_raises(self):
        # .invalid is reserved by RFC 2606 and never resolves.
        with self.assertRaises(LookupError):
            forward("pynosaur-does-not-exist.invalid")

    def test_reverse_loopback_returns_a_name(self):
        self.assertTrue(reverse("127.0.0.1"))


if __name__ == "__main__":
    unittest.main()
