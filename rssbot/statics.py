# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "12699fb5ef9160eacf4a1da2b2b00515",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "85c108bee1a690a0d38719357584b072",
    "defines": "6fbb847770508571f8590788656dcaf3",
    "display": "f004cbeea76e35189c8bf96cad125da4",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "5d55a1d7b5937865de3ec4de80fb049f",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "a15d2904f5bdb34b9c7220d0d2dade8d",
    "package": "1d117074c8f3c551fba6ee01d0e666c5",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "88ec863108e1dc8f8e1a27cbe95d68b9",
    "repeats": "ef7553f20b0c6eeda90c9927792e7e21",
    "runtime": "03155253e8c2a7f4d13ec8de8e4133b0",
    "threads": "654ba8125c29884cc79c9cec2edaa0a8",
    "utility": "38bd4d6fbd6360dbd58a2827a617f770"
}


MODULES = {
    "adm": "8101831b36183abe3fce8b8727c9a805",
    "cfg": "93e06c6528d2d8f53d726b8e86f6a80e",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "36fa41ac355ac114043106ea628589f8",
    "rss": "d4d393bae48e45c40a815d5264d143db",
    "thr": "05272d764f8b6780fd2e1cf6d8b66dae",
    "upt": "582b5feccfc18b982e91b9626b5885ac",
    "ver": "0b1719d1c1e26f0a67fda44b010a2c17"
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
