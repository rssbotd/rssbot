# This file is placed in the Public Domain.


"client facing"


from .brokers import Broker
from .display import Display, Output
from .engines import Engine


class Client(Engine, Display):

    "display with coupled handler"

    def __init__(self):
        Engine.__init__(self)
        Display.__init__(self)
        Broker.add(self)

    def raw(self, text):
        "raw output."
        raise NotImplementedError


class Buffered(Engine, Output):

    "buffered output"

    def __init__(self):
        Engine.__init__(self)
        Output.__init__(self)
        Broker.add(self)

    def raw(self, text):
        "raw output."
        raise NotImplementedError

    def start(self, **kwargs):
        "start output loop."
        Engine.start(self, **kwargs)
        Output.start(self, **kwargs)

    def stop(self):
        "stop output loop."
        Engine.stop(self)
        Output.stop(self)


def __dir__():
    return (
        'Buffered',
        'Client'
    )
