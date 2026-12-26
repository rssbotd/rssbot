# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "ed087383fac458bc7679c36098dd5b10",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "clients": "f278d976edbe80f890c1b940861096d8",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "2df9d830a0690c8bd67d2835de877a99",
    "defines": "56ee274bbab1083b5eec7f5ccd9e2de4",
    "display": "4ce0f8f8db577b8dcf41720acc660d3f",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "excepts": "a0e47ba034835a2c2ca4e6e337716692",
    "handler": "1ed598d435d4e8d15c5227a48eccfeef",
    "loggers": "abd175461997f43376a9c77b3fb7279f",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "99ae1d522b7b134d376ed0ab78011aac",
    "package": "91f9b9e95d7c1862a489dea89af30d02",
    "parsers": "d27c96dc4ea44052705f14e78b8256b0",
    "persist": "d6bae216e93129bf4395545186be12a7",
    "repeats": "52e59c2d5ec496cc0c9673ebd1b58ba1",
    "runtime": "ad2c851d628e280c4a1e8fe8ed056089",
    "sources": "0dd73a07fb3379fa387fd72aa90aedfe",
    "threads": "cc8fbdc7328f4f92d8c5e0a942d65aff",
    "timings": "8cce35fb05ce413d98946fd9866c610e",
    "utility": "a056621c5ffeed5a244e9231cbb688c6",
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
