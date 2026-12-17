# This file is placed in the Public Domain.


"watch files for changes"


import os
import time


from .threads import Threads
from .utility import Event, Paths


class Watcher:

    "look, there is change"

    cbs = {}
    sleep  = 10.0
    running = Event()
    stopped = Event()
    times = {}

    @classmethod
    def add(cls, path, callback):
        "add callback."
        if not Paths.e(path):
            return
        cls.cbs[path] = callback

    @classmethod
    def init(cls, times=None):
        "read timestamps."
        if times is None:
            times= {}
        for path in cls.cbs:
            if not Paths.e(path):
                continue
            cls.times[path] = times.get(path, os.stat(path).st_mtime)

    @classmethod
    def loop(cls):
        "loop select."
        while cls.running.is_set():
            for path, callback in cls.cbs.items():
                if not Paths.e(path):
                    continue
                mtime = os.stat(path).st_mtime
                if mtime > cls.times[path]:
                    callback(path)
                cls.times[path] = mtime
            time.sleep(cls.sleep)
        cls.stopped.set()

    @classmethod
    def start(cls, **kwargs):
        "start callback loop."
        if cls.running.is_set():
            return
        cls.running.set()
        kwargs["name"] = "Watcher"
        Threads.start(cls.loop, **kwargs)

    @classmethod
    def stop(cls):
        "stop callback loop."
        cls.running.clear()

    @classmethod
    def wait(cls):
        "wait for monitor to stop."
        cls.stopped.wait()


def __dir__():
    return (
        'Watcher',
    )
