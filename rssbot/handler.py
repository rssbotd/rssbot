# This file is placed in the Public Domain.


"message handler"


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
        "create arguments and put them on the queue."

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


def __dir__():
    return (
        'Handler',
    )
