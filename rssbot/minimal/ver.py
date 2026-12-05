# This file is placed in the Public Domain.


"show version"


from rssbot.defines import MD5
from rssbot.defines import Main


def ver(msg):
    "show verson."
    msg.reply(f"{Main.name.upper()} {MD5.core()}")
