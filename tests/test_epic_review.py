"""Source contracts for the adversarial epic review (agentic-devlopment-tmo).

Expected wording derives from the owner's rule of 2026-11-30, not from the
implementation. Static source evidence only; it does not prove agent behavior.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PHASES = ('cycle', 'research', 'plan', 'implement', 'test', 'judge', 'iterate')


def read(path):
    return ' '.join((ROOT / path).read_text().split())


class EpicReview(unittest.TestCase):
    def test_plan_schedules_the_review_when_the_epic_is_defined(self):
        plan = read('skills/plan/SKILL.md')
        self.assertIn('epic review task', plan)
        self.assertIn('blocked by every implementation task of the epic', plan)
        template = read('skills/plan/references/specification-template.md')
        self.assertIn('## Epic review', template)
        for term in ('key assumptions', 'evidence that would verify or refute', 'epic base commit',
                     'condition for closing the epic'):
            self.assertIn(term, template)

    def test_judge_reference_defines_three_parallel_lenses(self):
        judge = read('skills/judge/SKILL.md')
        self.assertIn('references/epic-review.md', judge)
        ref = read('skills/judge/references/epic-review.md')
        for term in ('three independent read-only reviewers in parallel', 'same epic brief',
                     'acceptance criteria', 'epic diff', 'verification results',
                     '**Code**', '**Roadmap**', '**Functional behavior**',
                     'regressions', 'test coverage', 'sequencing, dependencies, scope',
                     'typical user journeys, edge cases and failure states'):
            self.assertIn(term, ref)

    def test_reviewers_challenge_themselves_without_interviewing_the_user(self):
        ref = read('skills/judge/references/epic-review.md')
        for term in ('Self-challenge', 'not the user interview of grill mode',
                     'evidence that could overturn', 'supporting and contradicting',
                     'cite every source', 'web research', 'decision autonomy rule'):
            self.assertIn(term, ref)

    def test_findings_consolidation_and_corrections(self):
        ref = read('skills/judge/references/epic-review.md')
        for term in ('severity', 'affected criterion or assumption', 'supporting evidence',
                     'proposed fix or follow-up', 'unverified', 'Consolidate',
                     'resolve conflicts with the evidence', 'Iterate', 'rerun the affected checks',
                     'never edit the candidate'):
            self.assertIn(term, ref)

    def test_judge_routes_epic_gaps_through_the_coordinator(self):
        # Judge hands off only to Iterate (docs/skill-flow.md); gaps go back via Cycle.
        ref = read('skills/judge/references/epic-review.md')
        self.assertNotIn('missing criterion to Plan', ref)
        self.assertIn('Cycle routes the gap', ref)
        self.assertIn('correction slice of the epic review task', ref)
        self.assertIn('blocking edge removed with current tracker authority', ref)
        self.assertIn('inputs unchanged on the epic candidate', ref)

    def test_cycle_closes_an_epic_only_after_the_review(self):
        cycle = read('skills/cycle/SKILL.md')
        self.assertIn('Judge in epic-review mode', cycle)
        self.assertIn('Close an epic only when', cycle)
        for term in ('acceptance criteria are verified', 'blocking findings are resolved',
                     'owner and a tracking item', 'current closure authority'):
            self.assertIn(term, cycle)

    def test_shared_policies_carry_the_epic_gate(self):
        for phase in PHASES:
            with self.subTest(phase=phase):
                policy = read(f'skills/{phase}/references/review-policy.md')
                self.assertIn('Contract version: 1.1.0', policy)
                self.assertIn('Epic acceptance', policy)
                self.assertIn('direct, reduced independence', policy)
                beads = read(f'skills/{phase}/references/beads-integration.md')
                self.assertIn('Contract version: 1.6.0', beads)
                self.assertIn('epic review task is closed', beads)


if __name__ == '__main__':
    unittest.main()
