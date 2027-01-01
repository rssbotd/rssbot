# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "78ede05f9ea376502599365bfd5220ee",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "clients": "adee1ae1935875147f5aa5926c6adb06",
    "command": "c87df9132508c9e5c43202e6f679705b",
    "configs": "2df9d830a0690c8bd67d2835de877a99",
    "defines": "362ae55a3b5bf86344b47334f62e6153",
    "display": "e53661a642e099e6f19222feb9ee5f0e",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "excepts": "e27b9b1fc1274c63e5d3e7914dfcd817",
    "handler": "93e2f4b297b5a4a7209ef8e6e41c175e",
    "loggers": "133fcf2950e74c3050d39447f84bb5ad",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "72bc3548897580278c1be5cde741ce35",
    "package": "62729f1b6beb53e3516c8c64c276f5bf",
    "parsers": "d27c96dc4ea44052705f14e78b8256b0",
    "persist": "1847d7c20323b0278e275b0ae6228442",
    "repeats": "52e59c2d5ec496cc0c9673ebd1b58ba1",
    "runtime": "abfb93595090fa46aa16d167528c454c",
    "sources": "437eed97994ecb7f5d43e0af74405071",
    "threads": "84e1a80a078684c19bc20e009863dbdd",
    "timings": "cbcaacae66e6bac0e68829e00e7fc042",
    "utility": "d526093b13db5661dc93f76171edaa30",
    "workers": "b4d0f069a71db59b9bc96b7c2aff5065"
}


MODULES = {
    "cfg": "33c98c27f54384743d38d889523c6782",
    "dbg": "5126de7a0e1637ad0a85e56770b5134c",
    "fnd": "655052c5cfb3edd8ce4b9971d7f97746",
    "irc": "e1089ee8f704f9c325be2babd7eb96e6",
    "rss": "07a3bb126619b41fe697ed7615959057",
    "srv": "35ea670bc25638964f67b8649d5fea6e",
    "thr": "05272d764f8b6780fd2e1cf6d8b66dae",
    "upt": "582b5feccfc18b982e91b9626b5885ac",
    "ver": "0b1719d1c1e26f0a67fda44b010a2c17"
}


NAMES = {
    "atr": "rss",
    "cfg": "cfg",
    "dbg": "dbg",
    "dpl": "rss",
    "exp": "rss",
    "fnd": "fnd",
    "imp": "rss",
    "nme": "rss",
    "pwd": "irc",
    "rem": "rss",
    "res": "rss",
    "rss": "rss",
    "srv": "srv",
    "syn": "rss",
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
