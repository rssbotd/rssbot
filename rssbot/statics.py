# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "45221e4544b1f4dc4637d2da8b1825a5",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "db4ceed460e3339dc00cede32c03a8aa",
    "configs": "cd319642c4cc5771a3645c75c3240181",
    "defines": "e73e12b4686554e94cea3c415a04338f",
    "display": "f004cbeea76e35189c8bf96cad125da4",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "0ee7651225deb149cb16bbe16ec429ad",
    "message": "e781619e567aef7a6cff5dd22ba22fa9",
    "objects": "f6ccee3578a0fc4c288f4a45323fc665",
    "package": "f8a53f21aab034b267c10f6959e93896",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "1c9ffd4e8303b81c02fea0bb30096bdd",
    "repeats": "ef7553f20b0c6eeda90c9927792e7e21",
    "runtime": "b68efbba381ed39163e0c608e781f28e",
    "threads": "654ba8125c29884cc79c9cec2edaa0a8",
    "utility": "38bd4d6fbd6360dbd58a2827a617f770"
}


MODULES = {
    "adm": "8101831b36183abe3fce8b8727c9a805",
    "cfg": "93e06c6528d2d8f53d726b8e86f6a80e",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "701d5303c0977066c85da8638d5cece8",
    "rss": "2e17ff1fcab3807aa577807a5739c27a",
    "thr": "81c2388e770e388ab84c27ff87e78132",
    "upt": "582b5feccfc18b982e91b9626b5885ac",
    "ver": "d9b88951562db970960d795f3ca46ca5"
}


NAMES = {
    "atr": "rss",
    "cfg": "cfg",
    "dpl": "rss",
    "exp": "rss",
    "fnd": "fnd",
    "imp": "rss",
    "nme": "rss",
    "pwd": "irc",
    "rem": "rss",
    "res": "rss",
    "rss": "rss",
    "srv": "adm",
    "syn": "rss",
    "tbl": "adm",
    "thr": "thr",
    "upt": "upt",
    "ver": "ver"
}


def __dir__():
    return (
        'CORE',
        'MODULES',
        'NAMES'
    )
