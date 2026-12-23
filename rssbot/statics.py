# This file is placed in the Public Domain.


"tables"


CORE = {
    "brokers": "24c26efdb75f8a90d253249289f6f7ae",
    "command": "ce03ad73cc655291a54ec159e8c65042",
    "defines": "e707186dc618f3a51c103f87a19d72eb",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "filesys": "a0b70524adcd785dad2d1a2f30beeaac",
    "generic": "2df9d830a0690c8bd67d2835de877a99",
    "handler": "567c7d9b3c49c529a10266c99173b828",
    "journal": "6527e486acce6e3887f72e6e33cfef75",
    "kernels": "19a8fa8bbddcb7e9c7057207562fa6a4",
    "objects": "f9a380b60586c012e84ed35b99ed1bbe",
    "package": "0b237df537a9762cc03f87b1235ccb5a",
    "queuing": "9b6bb956dc3180e4a6a126644fcfdf38",
    "runtime": "8a0d56b41010ebf80b816c8b987477c1",
    "threads": "7287b6393417e3236cca27c490d38991",
    "utility": "39b0618ec911133a6d445fb43efd5828",
    "verbose": "4ce0f8f8db577b8dcf41720acc660d3f",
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
