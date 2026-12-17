# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "12699fb5ef9160eacf4a1da2b2b00515",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "85c108bee1a690a0d38719357584b072",
    "defines": "865df03822ce0f7d96133398c1f1b482",
    "display": "a9d272b4e5d91d7bef7a5b8edb431e41",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "1941880408c280d129cb93123567a4a0",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "f9912a5f441b7fe2878baa76206e35c0",
    "package": "2117d894cb09205002a706b41914ccca",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "226325425a6e0ddaf7f1db6741d22d0a",
    "runtime": "6c4c3d81339abec134e170fac8676384",
    "threads": "654ba8125c29884cc79c9cec2edaa0a8",
    "utility": "b6f2c45383a7b5fad92be0c86642b359",
    "watcher": "4f876a873e3b90aa8ea9cd77bb77d80c"
}


MODULES = {
    "adm": "7c6e0d7287003c0076a069aac3cca250",
    "cfg": "7bdfd5f75ce39bdcb846eef4330da2a6",
    "fnd": "6960b0d041f1aea229c838a5a39e941e",
    "irc": "c1bdf81a24938b33b8fb015ebf157538",
    "rss": "fb1db963b9725b4ef0c34c207e690089",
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
