# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "12699fb5ef9160eacf4a1da2b2b00515",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "85c108bee1a690a0d38719357584b072",
    "defines": "cd718908f6474b5149211500dcbb9008",
    "display": "c066ad64b9f6df8aa21301f2ccc8b241",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "1298c5dcb98449a4968211ba732c5114",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "f9a380b60586c012e84ed35b99ed1bbe",
    "package": "2117d894cb09205002a706b41914ccca",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "98c3bf3521a79860a90865f9181f4f28",
    "repeats": "8a77ddc7f5af350a64e7a2a2e2d13703",
    "runtime": "6c4c3d81339abec134e170fac8676384",
    "threads": "1e2ccc0a0dc5d3083410f5bbe929b935",
    "utility": "b6f2c45383a7b5fad92be0c86642b359"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "33c98c27f54384743d38d889523c6782",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "063c57a7fab853ceba9d74353862decf",
    "rss": "f4fb6e4040911c12a17ca046b44145c8",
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
