"""Each case is a real kind of post that the regex net once got wrong.

When a person marks a hit as junk, or points at a post the loop missed,
the post goes here first and the rule changes after.

    python -m unittest discover tests
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from rules import regex_verdict  # noqa: E402

HIRING = [
    "Looking for someone to build a simple website for my beauty salon with online booking.",
    "We need a Shopify developer to finish our online shop, budget 800 EUR.",
    "Ieškau kas galėtų sukurti internetinį puslapį ir programėlę android ir iphone.",
    "Can anyone recommend a person who does WordPress maintenance? Two small sites.",
]

NOT_HIRING = [
    "I build websites for small businesses, DM me for a free quote!",
    "Kuriu svetaines nuo 300 eur, mūsų darbai: link",
    "Need someone to bypass Safe Exam Browser for my exam tomorrow, paying well.",
    "Our agency offers web design and SEO, check our portfolio.",
    "What do you think about the new WordPress editor?",
]


class RegexNet(unittest.TestCase):
    def test_hiring_posts_are_hits(self):
        for text in HIRING:
            self.assertTrue(regex_verdict(text), text)

    def test_other_posts_are_not(self):
        for text in NOT_HIRING:
            self.assertFalse(regex_verdict(text), text)


if __name__ == "__main__":
    unittest.main()
