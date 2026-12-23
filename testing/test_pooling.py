# This file is placed in the Public Domain.


"runners"


import unittest


from rssbot.defines import Workers


class TestRunners(unittest.TestCase):

    "runner unittests"

    def test_construct(self):
        "test runner construction."
        runners = Workers()
        self.assertTrue(type(runners), Workers)
