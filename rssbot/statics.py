# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "010d3fcf5c671dcb10df5cc14f4e9625",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "15db832bb198b5e780ab36ab313f2a21",
    "configs": "cd319642c4cc5771a3645c75c3240181",
    "defines": "76579b90ca82f4f5bd9a9c6f55c09491",
    "display": "f004cbeea76e35189c8bf96cad125da4",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "0ee7651225deb149cb16bbe16ec429ad",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "f6ccee3578a0fc4c288f4a45323fc665",
    "package": "f8a53f21aab034b267c10f6959e93896",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "1c9ffd4e8303b81c02fea0bb30096bdd",
    "repeats": "ef7553f20b0c6eeda90c9927792e7e21",
    "runtime": "13ac2ac00edad82c91a2fd7ac6ee9c07",
    "threads": "654ba8125c29884cc79c9cec2edaa0a8",
    "utility": "38bd4d6fbd6360dbd58a2827a617f770"
}


MODULES = {
    "adm": "8101831b36183abe3fce8b8727c9a805",
    "cfg": "93e06c6528d2d8f53d726b8e86f6a80e",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "701d5303c0977066c85da8638d5cece8",
    "rss": "1f5218668a0534535f60f8a00e674ed9",
    "thr": "cb5408e4477a2ed80e617f1e31e09e9f",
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
