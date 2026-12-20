# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "bae1f11a434d4e199c252504c6f5cc0a",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "clients": "209776673a1e6211aff4992cfa7367b8",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "4a3a56b990f3b7894cba68cf4c3e7985",
    "defines": "cfe9cbb44c4d736a563fd8a87610078a",
    "display": "63d3beafd2f9205be17198b1ff03a77c",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "engines": "3e9483bfe91327429e32a2cf561562a0",
    "handler": "4234ad0a7b3962ca07de1b064333f0f3",
    "loggers": "9037c06c0202d58f829117d99f14d78b",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "f9a380b60586c012e84ed35b99ed1bbe",
    "package": "462f4d0413ed894b7ccbf867d64e318a",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "cb5ab98f17c42548b83f925cc39ae353",
    "repeats": "9874a2d06a51b8ff2678ac48d7de8a88",
    "runners": "2fde9a3d19ffa9f662e5cc580c7ca016",
    "runtime": "829e1a3d8a00f8e7a032d8f6e6935dc8",
    "sources": "16177e21de95d025cd7d869e1fac51a3",
    "threads": "30c0420ed70c113856e1fd606ee68977",
    "timings": "3bd762300e9ebf6766d55712659a1377",
    "utility": "0de7df04d1c461dd2c6fd16727df83af"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "33c98c27f54384743d38d889523c6782",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "063c57a7fab853ceba9d74353862decf",
    "rss": "e621cd099f2ca821e2a0b7739fbf47da",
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
