# This file is placed in the Public Domain.


"message handler"


import time
import _thread


from .threads import Threads
from .utility import Event, Queue


class Handler:

    "keep looping"

    def __init__(self):
        self.queue = Queue()
        self.running = Event()
        self.done = Event()

    def after(self, msg):
        "called after callback."

    def handle(self, msg):
        "override this."

    def loop(self):
        "callback loop."
        while self.running.is_set():
            self.poll()
            msg = self.queue.get()
            if msg is None:
                self.queue.task_done()
                break
            msg.orig = repr(self)
            self.handle(msg)
            self.after(msg)
            self.queue.task_done()
        self.done.set()

    def poll(self):
        "create msg and put it on the queue."

    def put(self, msg):
        "put msg on queue."
        self.queue.put(msg)

    def start(self, **kwargs):
        "start callback loop."
        self.done.clear()
        self.running.set()
        Threads.start(self.loop, **kwargs)

    def stop(self):
        "stop xallback loop."
        if not self.running.is_set():
            return
        self.running.clear()
        self.queue.put(None)
        self.done.wait()

    def wait(self):
        "wait for all msgs to finish."
        try:
            self.queue.join()
        except (KeyboardInterrupt, EOFError):
            _thread.interrupt_main()


class Callbacks(Handler):

    "callback engine"

    def __init__(self):
        super().__init__()
        self.cbs = {}

    def handle(self, msg):
        "run callback function with msg."
        func = self.cbs.get(msg.kind, None)
        if not func:
            msg.ready()
            return
        name = msg.text and msg.text.split()[0]
        msg.thread(Threads.start(func, msg, name=name))

    def register(self, kind, callback):
        "register callback."
        self.cbs[kind] = callback


class Runner(Handler):

    "run jobs"

    def run(self, *args, **kwargs):
        "running."

    def loop(self):
        "loop to handle fetch jobs."
        while self.running.is_set():
            job = self.queue.get()
            if job is None:
                break
            self.run(*job)
        self.done.set()

    def wait(self):
        "skip wait."


class Repeater:

    "repeat at interval"

    running = Event()
    stopped = Event()
    todo = {}

    @classmethod
    def add(cls, sleeptime, func, *args, **kwargs):
        "add a repeater."
        slp = str(sleeptime)
        if slp not in cls.todo:
            cls.todo[slp] = []
        cls.todo[slp].append((func, args, kwargs))

    @classmethod
    def loop(cls):
        "repeater loop."
        counter = 0
        while cls.running.is_set():
            time.sleep(1.0)
            counter += 1
            for sleeptime, arguments in cls.todo.items():
                slept = int(sleeptime)
                if counter % slept != 0:
                    continue
                for func, args, kwargs in arguments:
                    Threads.start(func, *args, **kwargs)
        cls.stopped.set()

    @classmethod
    def start(cls):
        "start callback loop."
        if cls.running.is_set():
            return
        cls.stopped.clear()
        cls.running.set()
        Threads.start(cls.loop, name="Repeater")

    @classmethod
    def stop(cls):
        "stop loop."
        cls.running.clear()

    @classmethod
    def wait(cls):
        "wait for loop to stop."
        cls.stopped.wait()


def __dir__():
    return (
        'Callbacks',
        'Handler',
        'Repeater',
        'Runner'
    )
