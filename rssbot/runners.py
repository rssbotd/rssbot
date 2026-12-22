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
            todo = self.queue.get()
            if todo is None:
                self.queue.task_done()
                break
            self.run(*todo)
            self.queue.task_done()
        self.done.set()

    def put(self, *args):
        "put arguments on the queue."
        self.queue.put(args)

    def wait(self):
        "skip wait."


class Runners:

    "multiple runners"

    lock = RLock()
    max = os.cpu_count()-1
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
    def clean(cls):
        "stop runners."
        with cls.lock:
            for runner in cls.runners:
                if runner.queue.qsize() == 0:
                    runner.stop()
                    cls.delete(runner)

    @classmethod
    def delete(cls, runner):
        "remove runner."
        with cls.lock:
            cls.runners.remove(runner)

    @classmethod
    def first(cls):
        "return first idle runner."
        with cls.lock:
            for runner in cls.runners:
                if runner.queue.qsize() == 0:
                    return runner
            if cls.nrlast-1 >= len(cls.runners)-1:
                cls.nrlast = 0
            cls.nrlast += 1
            return cls.runners[cls.nrlast-1]

    @classmethod
    def notbusy(cls):
        "see if pool is busy."
        with cls.lock:
            return all(runner.queue.qsize() == 0 for runner in cls.runners)

    @classmethod
    def init(cls, nrs, clz):
        "initialze a number of runners."
        cls.nrcpu = nrs
        for _x in range(nrs):
            nr = len(cls.runners)
            runner = clz()
            runner.start(name=f"{Methods.clsname(runner)}{nr}")
            cls.add(runner)

    @classmethod
    def put(cls, *args):
        "push job to a runner."
        with cls.lock:
            if len(cls.runners) >= cls.max:
                cls.clean()
            else:
                cls.init(1, args[0])
            runner = cls.first()
            runner.put(*args[1:])


def __dir__():
    return (
        'Runners',
    )
