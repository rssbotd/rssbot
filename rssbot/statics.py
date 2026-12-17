# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "12699fb5ef9160eacf4a1da2b2b00515",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "85c108bee1a690a0d38719357584b072",
    "defines": "afa2758008145eb7c97d0d603b418935",
    "display": "f004cbeea76e35189c8bf96cad125da4",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "5d55a1d7b5937865de3ec4de80fb049f",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "f9912a5f441b7fe2878baa76206e35c0",
    "package": "d74fce61702f31b5502181300b01ae2d",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "bd4e6d32b98904fa231da52156e4c2f9",
    "repeats": "0f778e3df9ede7b0752d223645d37816",
    "runtime": "6c4c3d81339abec134e170fac8676384",
    "threads": "654ba8125c29884cc79c9cec2edaa0a8",
    "utility": "24248042423434cbfd029cab7c37aa13"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "05325b63a6046dc239da25f601c9e910",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "cfd8a8f2521961acbee241cc7bafa344",
    "rss": "6c470c8b654ba47268e1b67f39cca6e2",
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
