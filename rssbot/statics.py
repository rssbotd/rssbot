# This file is placed in the Public Domain.


"tables"


CORE = {
    "brokers": "24c26efdb75f8a90d253249289f6f7ae",
    "command": "e0e1efc984af7ba198d7d1c712abc964",
    "defines": "2d4e94361e7e919d8ee4880e0b77d4df",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "filesys": "cfb7d252fef1b66479e229dec5373415",
    "generic": "2df9d830a0690c8bd67d2835de877a99",
    "handler": "3997dcf69171643aec2f4bedb9cb6fa2",
    "kernels": "d10a1ba8a9848338608776c4b6a7bf61",
    "loggers": "6527e486acce6e3887f72e6e33cfef75",
    "objects": "f9a380b60586c012e84ed35b99ed1bbe",
    "package": "94885959dd87e1276366999bcec94abb",
    "queuety": "9b6bb956dc3180e4a6a126644fcfdf38",
    "runtime": "dd11f4ee300ff98b6f1ca7001f836a03",
    "threads": "35577f4bd94174f99842ede823b7a7ca",
    "utility": "97f9aafab9acc6178682087ef3eb4553",
    "verbose": "4ce0f8f8db577b8dcf41720acc660d3f",
    "workers": "b1e9fd727f9257ce16e80ccb7f2d3f77"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "33c98c27f54384743d38d889523c6782",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "063c57a7fab853ceba9d74353862decf",
    "rss": "89be5300e0657e182fbd770e84caff52",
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
