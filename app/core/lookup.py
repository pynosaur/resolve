#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Name resolution through the operating system's resolver."""

import ipaddress
import socket
from typing import List, Tuple

FAMILIES = {"any": 0, "4": socket.AF_INET, "6": socket.AF_INET6}


def is_address(text: str) -> bool:
    """True when the text is an IPv4 or IPv6 address, not a name."""
    try:
        ipaddress.ip_address(text)
    except ValueError:
        return False
    return True


def forward(host: str, family: str = "any") -> List[Tuple[str, str]]:
    """Resolve a name to (record type, address) pairs, without repeats."""
    try:
        answers = socket.getaddrinfo(
            host, None, FAMILIES[family], socket.SOCK_STREAM,
        )
    except (socket.gaierror, UnicodeError):
        raise LookupError(f"cannot resolve '{host}'") from None
    records = []
    for answer_family, _, _, _, sockaddr in answers:
        kind = "AAAA" if answer_family == socket.AF_INET6 else "A"
        record = (kind, sockaddr[0])
        if record not in records:
            records.append(record)
    return records


def reverse(address: str) -> str:
    """Resolve an address back to its hostname (PTR record)."""
    try:
        return socket.gethostbyaddr(address)[0]
    except (socket.herror, socket.gaierror):
        raise LookupError(f"no hostname for {address}") from None
