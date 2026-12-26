# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "ed087383fac458bc7679c36098dd5b10",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "clients": "f2a470cf633780f283bcda41dfd8069f",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "2df9d830a0690c8bd67d2835de877a99",
    "defines": "56ee274bbab1083b5eec7f5ccd9e2de4",
    "display": "4ce0f8f8db577b8dcf41720acc660d3f",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "excepts": "ab3ded6da4cfe068ca3b487b03680c45",
    "handler": "b22691f1d85e7197a77057f1ea16d395",
    "loggers": "d8b441558e60c170b8bb641caa96b2a4",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "99ae1d522b7b134d376ed0ab78011aac",
    "package": "91f9b9e95d7c1862a489dea89af30d02",
    "parsers": "539ba22fc192441bcbbf7e9ba0b1f0e9",
    "persist": "d6bae216e93129bf4395545186be12a7",
    "repeats": "52e59c2d5ec496cc0c9673ebd1b58ba1",
    "runtime": "ad2c851d628e280c4a1e8fe8ed056089",
    "sources": "6b64de1fbb7104e5dc552d5c1a853669",
    "threads": "59ef8507cce7e0fb1c9fdf5972369d0c",
    "timings": "e4067daabe26ab093c77e0cd94c56fda",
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
