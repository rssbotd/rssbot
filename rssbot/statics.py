# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "c12262b801acf830bc0a317bf5f69a3e",
    "brokers": "785faa992df0add1d05dfdea3f36296d",
    "command": "a89070cf51d22f18b8df51e56f0a0a48",
    "configs": "2df9d830a0690c8bd67d2835de877a99",
    "defines": "07a1e7ccbc7192122470ab7db472acab",
    "display": "4ce0f8f8db577b8dcf41720acc660d3f",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "567c7d9b3c49c529a10266c99173b828",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "99ae1d522b7b134d376ed0ab78011aac",
    "package": "8de9311587a4bfb1502d41a711ec3f7a",
    "persist": "e42dd03a159b8e1eeea70c0b9a21827a",
    "runtime": "41b4b7d202988731772f0f7bbf1e2efb",
    "sources": "2054e5da0c7f3de2c495cc8664d962cb",
    "threads": "0d89fb8c1f02cd8af7d2b451c0b1e8b7",
    "utility": "00769a9e71d69a3e13f069a376277714",
    "workers": "8bb2b2e650eb4502bef1c9cac33241fb"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "33c98c27f54384743d38d889523c6782",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "063c57a7fab853ceba9d74353862decf",
    "rss": "52b82248336b63c98c14572b71e5e339",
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
