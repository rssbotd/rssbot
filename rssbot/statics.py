# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "11f359702bc1857104bf8c257b3a6c6f",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "a89070cf51d22f18b8df51e56f0a0a48",
    "configs": "2df9d830a0690c8bd67d2835de877a99",
    "defines": "efe19ee7a0294f099aba965ca903998c",
    "display": "4ce0f8f8db577b8dcf41720acc660d3f",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "3a2bbf027d905687eb190925505d74a6",
    "irc": "287f3dfe5fa12aa4c7b0857aafec7cb2",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "99ae1d522b7b134d376ed0ab78011aac",
    "package": "8de9311587a4bfb1502d41a711ec3f7a",
    "persist": "fbad272629236be516b6a89fc41d74fe",
    "repeats": "52e59c2d5ec496cc0c9673ebd1b58ba1",
    "rss": "0a9062528d1c156c67f68f9971cd54dd",
    "runtime": "7a86a09259af692c756ef309e21b6d69",
    "threads": "0d89fb8c1f02cd8af7d2b451c0b1e8b7",
    "utility": "a0c2e74297b62163c1dbff16777e7e13",
    "workers": "57bc53ea37893d656df6d212b14d2ebe"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "33c98c27f54384743d38d889523c6782",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "063c57a7fab853ceba9d74353862decf",
    "rss": "355c0c37ab49a50727886203ba4d4b19",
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
