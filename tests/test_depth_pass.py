"""Source contract for agentic-devlopment-58h: a depth pass at planning, ticket authoring
and ticket execution.

Expected wording derives from the user's request (2026-12-01): apply Felix Rieseberg's
ambition prompt (altitude, depth, range) in Plan, when authoring any epic, user story
or task, and when Implement works a ticket, using its acceptance criteria as the
measure, without breaking the plugin's scope-drift guard. Static source evidence,
not proof of agent behavior.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
TICKET = 'skills/task-authoring/references/ticket-authoring.md'
# Word counts of develop 45bfabf before this task; AMB-6 allows at most 5 percent growth.
BASELINE_WORDS = {'plan': 3337, 'implement': 2782}


def raw(path):
    return (ROOT / path).read_text()


def flat(text):
    return ' '.join(text.split())


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


class TicketAuthoringDepthPass(unittest.TestCase):
    def setUp(self):
        self.raw = raw(TICKET)
        self.text = flat(self.raw)
        self.depth = flat(section(self.raw, '\n## Depth pass', '\n## '))

    def test_amb1_contract_version_and_contents(self):
        self.assertIn('Contract version: 1.6.0', self.text)
        self.assertIn('[Depth pass](#depth-pass)', self.text)

    def test_amb1_applies_at_every_authoring_moment(self):
        for rule in ('when drafting a specification', 'when authoring any epic, user story or task',
                     'when starting an approved ticket'):
            self.assertIn(rule, self.depth)

    def test_amb1_levers_and_level_focus(self):
        for rule in ('Altitude', 'outcome does this request serve beyond itself',
                     'Range', 'deliverable as verbs', "neighboring fields' methods",
                     'leading practitioner', 'methods and instruments', 'rawest material',
                     'decision-critical and can be reproduced', 'other than the implementer or requester',
                     'stretch target', 'An epic weighs altitude', 'a user story weighs range',
                     'a task weighs methods, raw material and oracle'):
            self.assertIn(rule, self.depth)

    def test_amb1_answers_land_in_ticket_fields_not_new_scope(self):
        for rule in ('labeled proposal', 'a criterion without such an oracle is not ready',
                     'ask for exactly that depth, not a bigger scope'):
            self.assertIn(rule, self.depth)
        checklist = flat(self.raw.split('## Readiness checklist', 1)[1])
        self.assertIn('depth pass', checklist)
        author = flat(section(self.raw, '## Author and verify', '\n## '))
        self.assertIn('apply the [depth pass](#depth-pass)', author)

    def test_amb4_guardrails(self):
        for rule in ('never widens what is executed without current approval',
                     'not as personas', 'No role play',
                     'without a failed deciding probe', 'grants no permission',
                     'invents no target, owner or approval'):
            self.assertIn(rule, self.depth)


class PlanDepthPass(unittest.TestCase):
    def setUp(self):
        self.plan = flat(raw('skills/plan/SKILL.md'))
        self.step2 = section(self.plan, '**Define the requested outcome and scope**', '**Set verification and review gates**')
        self.step3 = section(self.plan, '**Set verification and review gates**', '**Build the ready task frontier**')

    def test_amb2_step2_applies_the_pass(self):
        for rule in ('references/ticket-authoring.md#depth-pass', 'every epic, user story or task you draft',
                     'the outcome the request serves beyond its literal deliverable', 'the job in verbs',
                     'an oracle other than the implementer or requester'):
            self.assertIn(rule, self.step2)

    def test_amb2_proposals_go_to_the_approval_question(self):
        self.assertIn('higher-altitude options and stretch targets as labeled proposals', self.step2)
        self.assertIn('they enter scope only when approved', self.step2)
        self.assertIn('list depth-pass proposals in that same question, for any task size', self.step3)
        self.assertIn('details it when you author tickets', self.step2)


class ImplementDepthPass(unittest.TestCase):
    def setUp(self):
        text = flat(raw('skills/implement/SKILL.md'))
        self.step2 = section(text, '**Prepare the owned slice and reproduction**', '**Implement minimal green and refactor**')

    def test_amb3_criteria_are_the_measure(self):
        for rule in ('run the depth pass against the ticket', 'acceptance criteria, which are its measure',
                     'method and instrument a leading practitioner would use',
                     'rawest inputs', 'independent of you and the requester',
                     'otherwise derive one from the requirement and record it in the change ledger',
                     'measure without certifying', 'return that criterion to Plan while the others proceed',
                     'inside the approved scope',
                     'follow-up proposals, not changes', 'not as personas',
                     'without a failed deciding probe'):
            self.assertIn(rule, self.step2)

    def test_amb3_pass_precedes_the_first_check(self):
        self.assertLess(self.step2.index('run the depth pass'),
                        self.step2.index('Select one requirement-derived behavior test'))


class Spelling(unittest.TestCase):
    def test_f5_us_spelling_in_changed_sources(self):
        for path in (TICKET, 'skills/plan/SKILL.md', 'skills/implement/SKILL.md', 'docs/cycle.md'):
            text = raw(path)
            with self.subTest(path=path):
                self.assertNotIn('labelled', text)
                self.assertNotIn('neighbouring', text)


class Guardrails(unittest.TestCase):
    def test_amb4_small_path_stays_reference_free(self):
        cycle = raw('skills/cycle/SKILL.md')
        small = section(cycle, '### Small bounded change', '## Workflow')
        self.assertNotIn('](references/', small)
        self.assertNotIn('depth pass', small.lower())

    def test_amb6_word_growth_is_bounded(self):
        for skill, base in BASELINE_WORDS.items():
            words = len(raw(f'skills/{skill}/SKILL.md').split())
            with self.subTest(skill=skill):
                self.assertLessEqual(words, base * 1.05)


class GuideDepthPass(unittest.TestCase):
    def test_amb5_guides_explain_the_pass(self):
        en = flat(raw('docs/cycle.md'))
        fr = flat(raw('website/i18n/fr/cycle.md'))
        self.assertIn('## Aim higher without drifting', en)
        self.assertIn('## Viser plus haut sans dériver', fr)
        for rule in ('acceptance criteria', 'proposal'):
            self.assertIn(rule, en.split('## Aim higher without drifting', 1)[1])


if __name__ == '__main__':
    unittest.main()
