"""Source contract for agentic-devlopment-dvu: Plan offers grill mode at specification approval.

Expected wording is derived from the user's request (2026-11-30): grill mode should
start during task planning or, at minimum, the user should be asked whether to run it.
Static source evidence, not proof of agent behavior.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def flat(text):
    return ' '.join(text.split())


def read(path):
    return flat((ROOT / path).read_text())


class PlanOffersGrillMode(unittest.TestCase):
    def setUp(self):
        self.plan = read('skills/plan/SKILL.md')
        self.step3 = self.plan.split('**Set verification and review gates**', 1)[1].split('**Build the ready task frontier**', 1)[0]

    def test_ac1_offer_is_part_of_the_approval_question(self):
        for rule in ('offer grill mode in that same approval question',
                     'an epic or a user story',
                     'specialist-decided assumptions, ADR candidates or nonblocking open questions'):
            self.assertIn(rule, self.step3)

    def test_ac2_small_clear_task_gets_no_offer(self):
        self.assertIn('A small task with clear criteria and no recorded assumption gets the approval question alone', self.step3)

    def test_ac3_accepted_offer_routes_to_research_and_back(self):
        self.assertIn('never run grill mode unasked', self.step3)
        handoff = self.plan.split('**Execute the handoff or stop**', 1)[1]
        self.assertIn('When the user accepts the grill offer, Load `agentic-development:research`', handoff)
        self.assertIn('re-present the revised specification for approval', handoff)
        self.assertIn('that acceptance is an explicit request, even after a phase-only request', handoff)
        self.assertIn('offering grill again only if new assumptions were recorded', handoff)

    def test_ac3_interview_counts_an_accepted_offer_as_a_user_request(self):
        interview = read('skills/research/references/clarification-interview.md')
        grill = interview.split('## Grill mode', 1)[1].split('## Example', 1)[0]
        self.assertIn('only when the user asks', grill)
        self.assertIn("including by accepting Plan's grill offer", grill)

    def test_ac4_flow_guide_shows_the_offer(self):
        doc = read('docs/skill-flow.md')
        self.assertIn('grill offer accepted', doc)
        self.assertIn('offering grill mode', doc)


if __name__ == '__main__':
    unittest.main()
