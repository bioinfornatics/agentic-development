"""Source contract for agentic-devlopment-gxf: a small bounded change path in cycle.

Expected clauses come from the task criteria (AC1-AC4, AC6), not from the Skill text.
Static source evidence; AC5 (token and quality measurement) is behavioral and lives
in the evaluation campaign, not here.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def flat(text):
    return ' '.join(text.split())


def read(path):
    return (ROOT / path).read_text()


class SmallChangePath(unittest.TestCase):
    def setUp(self):
        text = read('skills/cycle/SKILL.md')
        self.intent = text.split('## Workflow', 1)[0]
        self.path = flat(self.intent.split('### Small bounded change', 1)[1])
        self.cycle = flat(text)

    def test_ac1_path_is_in_the_intent_section_without_links(self):
        self.assertIn('### Small bounded change', self.intent)
        self.assertNotIn('](', self.intent.split('### Small bounded change', 1)[1])

    def test_ac1_scope_conditions(self):
        for rule in ('edits confined to one source file and its tests',
                     'no tracker write, commit, push, handoff, judgment or session end'):
            self.assertIn(rule, self.path)

    def test_ac1_steps_collapse_the_phases_and_load_nothing_else(self):
        for rule in ('is its research', 'is its plan', 'observe it fail',
                     'minimal change', 'observe it pass',
                     'read no reference unless an action it governs arises outside that scope'):
            self.assertIn(rule, self.path)

    def test_ac2_exit_conditions(self):
        for rule in ('Leave this path for the workflow below',
                     'scope grows beyond one source file and its tests',
                     'a governed action arises',
                     'already hold changes you did not make',
                     'security-sensitive',
                     'checks unrelated to the change already fail',
                     "repository's instructions require task tracking",
                     'still fails after one correction'):
            self.assertIn(rule, self.path)

    def test_ac3_inline_rules_match_the_shared_contracts(self):
        contract = flat(read('skills/cycle/references/communication-contract.md'))
        output = flat(read('skills/cycle/references/common-output.md'))
        for clause in ('an experienced specialist could decide reliably',
                       'Ask only when information or a preference only the user holds would materially change the outcome, or when authorization is required'):
            self.assertIn(clause, contract)
        self.assertIn('an experienced specialist could decide reliably', self.path)
        self.assertIn('only the user holds would materially change the outcome, or when authorization is required', self.path)
        for clause in ('changed paths', 'the check command and its result', 'next action'):
            self.assertIn(clause, output)
            self.assertIn(clause, self.path)
        self.assertIn('verified by its check, not accepted', self.path)
        for clause in ('among valid reversible options choose the one that best serves the user',
                       'ask the most focused question and continue work that does not depend on the answer',
                       'grants no permission'):
            self.assertIn(clause.lower(), contract.lower())
            self.assertIn(clause.lower(), self.path.lower())
        self.assertIn('stand in for the shared contracts', self.path)

    def test_ac4_beads_notice_only_when_tracking_is_needed(self):
        notice = self.cycle.split('If the repository has no Beads workspace (Beads not adopted)', 1)[1][:300]
        self.assertIn('and the objective needs task tracking across several tasks or sessions', notice)
        self.assertIn('No Beads notice on this path', self.path)

    def test_ac6_flow_guide_mentions_the_path(self):
        doc = flat(read('docs/skill-flow.md'))
        self.assertIn('small bounded change', doc)
        self.assertLessEqual(len(read('docs/skill-flow.md').splitlines()), 100)


if __name__ == '__main__':
    unittest.main()
