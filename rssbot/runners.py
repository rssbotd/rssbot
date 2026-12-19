# This file is placed in the Public Domain.


"runners run"


import os


from .handler import Handler
from .objects import Methods
from .utility import RLock


class Runner(Handler):

    "run jobs"

    def run(self, *args, **kwargs):
        "running."

    def loop(self):
        "loop to handle fetch jobs."
        while self.running.is_set():
            code = self.queue.get()
            if code is None:
                break
            self.run(*code)
        self.done.set()

    def wait(self):
        "skip wait."


class Runners:

    "multiple runners"

    lock = RLock()
    max = os.cpu_count()
    nrcpu = 1
    nrlast = 0
    runners = []

    @classmethod
    def add(cls, runner):
        "add a runner."
        cls.runners.append(runner)

    @classmethod
    def busy(cls):
        "see if pool is busy."
        return all(runner.queue.qsize() for runner in cls.runners)

    @classmethod
    def init(cls, nrs, clz):
        "initialze a number of runners."
        cls.nrcpu = nrs
        for nr in range(nrs):
            runner = clz()
            runner.start(name=f"{Methods.clsname(runner)}{nr}")
            cls.add(runner)

    @classmethod
    def put(cls, *args):
        "push job to a runner."
        with cls.lock:
            if cls.nrlast-1 >= len(cls.runners)-1:
                cls.nrlast = 0
            clt = cls.runners[cls.nrlast-1]
            clt.put(*args)
            cls.nrlast += 1


def __dir__():
    return (
        'Loop',
        'Handler',
        'Runner',
        'Runners',
    )
