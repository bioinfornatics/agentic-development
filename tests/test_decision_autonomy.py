"""Source contracts for the decision-autonomy rule (agentic-devlopment-j4y).

Expected wording derives from the user's rule of 2026-11-30, not from the
implementation. Static source check only; it does not prove agent behavior.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PHASES = ('cycle', 'research', 'plan', 'implement', 'test', 'judge', 'iterate')
HEADING = '## Decision autonomy before asking'


def flat(text):
    return ' '.join(text.split())


def section(text, heading):
    start = text.index(heading)
    end = text.find('\n## ', start + len(heading))
    return text[start:end if end != -1 else None]


class DecisionAutonomy(unittest.TestCase):
    def test_every_phase_contract_carries_the_rule(self):
        for phase in PHASES:
            with self.subTest(phase=phase):
                text = (ROOT / 'skills' / phase / 'references' / 'communication-contract.md').read_text()
                self.assertIn('Contract version: 1.9.0', text)
                self.assertIn('(#decision-autonomy-before-asking)', text)
                rule = flat(section(text, HEADING))
                for clause in (
                    'Name the decision, the expertise it requires and the missing information',
                    'experienced specialist could decide reliably',
                    'accessible sources and established practice',
                    'decide and continue',
                    'reversible',
                    'state the assumption when it materially affects the outcome',
                    'Ask only when information or a preference only the user holds',
                    'or when authorization is required',
                    'most focused question',
                    'continue work that does not depend on the answer',
                    'Routine decisions within the work\'s expertise are delegated',
                    'grants no permission',
                    'authorization-policy.md',
                ):
                    self.assertIn(clause, rule)

    def test_rule_replaces_the_former_ask_only_sentence(self):
        text = flat((ROOT / 'skills/cycle/references/communication-contract.md').read_text())
        self.assertNotIn('Ask only for unresolved scope, safety or trade-off decisions.', text)

    def test_clarification_interview_turns_specialist_decisions_into_assumptions(self):
        text = flat((ROOT / 'skills/research/references/clarification-interview.md').read_text())
        self.assertIn('decision autonomy rule', text)
        self.assertIn('record it as an assumption', text)

    def test_grill_mode_surfaces_specialist_decisions(self):
        text = (ROOT / 'skills/research/references/clarification-interview.md').read_text()
        grill = flat(text[text.index('## Grill mode'):text.index('## Example')])
        self.assertIn('| Specialist-decidable decision |', grill)
        self.assertIn('proposed answer the user can overrule', grill)

    def test_hard_to_reverse_choices_between_valid_options_stay_questions(self):
        text = flat((ROOT / 'skills/research/references/clarification-interview.md').read_text())
        self.assertIn('ADR candidate', text)
        self.assertIn('several valid options remain and the choice is hard to reverse', text)

    def test_plan_ask_sentence_points_to_the_contract_rule(self):
        text = flat((ROOT / 'skills/plan/SKILL.md').read_text())
        self.assertNotIn('Ask for actual scope/safety trade-offs or permissions not granted.', text)
        self.assertIn('decision autonomy rule of the communication contract', text)

    def test_cycle_points_to_the_contract_rule(self):
        text = flat((ROOT / 'skills/cycle/SKILL.md').read_text())
        self.assertIn('apply the decision autonomy rule of the communication contract', text)


if __name__ == '__main__':
    unittest.main()
