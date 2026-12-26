# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "bae1f11a434d4e199c252504c6f5cc0a",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "clients": "f278d976edbe80f890c1b940861096d8",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "2df9d830a0690c8bd67d2835de877a99",
    "defines": "362ae55a3b5bf86344b47334f62e6153",
    "display": "4ce0f8f8db577b8dcf41720acc660d3f",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "excepts": "a0e47ba034835a2c2ca4e6e337716692",
    "handler": "1ed598d435d4e8d15c5227a48eccfeef",
    "loggers": "133fcf2950e74c3050d39447f84bb5ad",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "99ae1d522b7b134d376ed0ab78011aac",
    "package": "9021ed6cc0a10f6a483c06228744680c",
    "parsers": "d27c96dc4ea44052705f14e78b8256b0",
    "persist": "d169c708dd050b068d32f55b0f6cfa2e",
    "repeats": "52e59c2d5ec496cc0c9673ebd1b58ba1",
    "runtime": "8d763e571d7c2919cc6e877544ef1804",
    "sources": "1e459125579e29300b673bde60c51cd6",
    "threads": "a5767c866a43bc47e8e69bfbee63dbda",
    "timings": "cbcaacae66e6bac0e68829e00e7fc042",
    "utility": "d2412093e1df9689f5818f900b99d045",
    "workers": "bdf90f00e5ca40d42ae7e7c908f6a3f5"
}


MODULES = {
    "cfg": "33c98c27f54384743d38d889523c6782",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "063c57a7fab853ceba9d74353862decf",
    "rss": "3c9b43758ffe5f0f1da356bd73d3ba12",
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
