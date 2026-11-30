"""A session that got another hub's words named their writer to its owner as a bare `name`: the owner looked for that
session on their own hub and found none. The core's frames now say whose session it is and how to name it."""
import tests  # noqa: F401 — keeps the machine's settings out
import unittest

from core import liaison

ITEM = {"contact": "maps-hub", "agent_from": "tiles", "thread": "t1", "text": "The cache is ready."}


def head(frame):
    return frame.split("<<<")[0]


class TheirSession(unittest.TestCase):
    def test_the_passed_frame_names_the_session_with_its_hub(self):
        frame = head(liaison.passed(ITEM, "bus-00000000"))
        self.assertIn("tiles is a session of the hub maps-hub, not of this one", frame)
        self.assertIn("«tiles on the hub maps-hub»", frame)
        for agent in ("owner", None):  # the other hub's owner and an unnamed sender are no session: no such sentence
            with self.subTest(agent=agent):
                item = {**ITEM, "agent_from": agent}
                self.assertNotIn("is a session of the hub", head(liaison.passed(item, "bus-00000000")))
                self.assertNotIn("is a session of the hub", head(liaison.inbound("b1", item, {}, "bus-00000000")))

    def test_so_does_the_frame_of_an_answer_in_the_thread(self):
        frame = head(liaison.passed({**ITEM, "thread": None}, "bus-00000000", direct=True))
        self.assertIn("«tiles on the hub maps-hub»", frame)

    def test_the_liaisons_frame_says_it_too(self):
        frame = head(liaison.inbound("b1", ITEM, {}, "bus-00000000"))
        self.assertIn("«tiles on the hub maps-hub»", frame)


if __name__ == "__main__":
    unittest.main()
