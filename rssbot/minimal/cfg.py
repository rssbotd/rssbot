# This file is placed in the Public Domain.


"configuration"


from rssbot.defines import Dicts, Disk, Main, Methods, Mods, Parser
from rssbot.defines import Paths, Workdir


def cfg(msg):
    "configure modules."
    Parser.parse(msg)
    if not msg.args:
        mods = "main," + Mods.has('Config')
        if mods and mods[-1] == ",":
            mods = mods[:-1]
        msg.iface(f"<{mods}>")
        return
    name = msg.args[0]
    path = Paths.j(Workdir.wdr, "config", name)
    if name != "main":
        mod = Mods.get(name)
        if not mod:
            msg.reply(f"no {name} module found.")
            return
        config = getattr(mod, "Config", None)
        if not config:
            msg.reply(f"no {name} config found.")
            return
    else:
        config = Main
    if not msg.sets:
        if Paths.e(path):
            Methods.update(config, Disk.read(path))
        msg.reply(
            Dicts.fmt(
                vars(config),
                vars(config).keys(),
                skip=["word",]
            )
        )
        return
    if Paths.e(path):
        dct = Disk.read(path)
    else:
        dct = {}
    Dicts.edit(dct, msg.sets)
    Methods.update(config, dct)
    Disk.write(Dicts.skip(vars(config)), Workdir.path(path))
    msg.ok()
