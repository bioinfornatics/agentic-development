# Cycle activation queries

`cycle-activation.json` is an input set for the Skill Creator `activation` command
(`{"cases":[{"id","query","should_trigger","skill"}]}`). It checks first-hop loading
of the cycle Skill when the whole plugin is installed, so sibling Skills compete.

| Group | Expectation |
|---|---|
| `objective-*` | Development objectives, resumed epics and tracker actions: cycle should load. |
| `small-edit-*` | Small self-contained edits. Labelled `should_trigger: true` to match the current description wording ("fixing bugs"); read their rate separately, because direct work may be the proportionate route. |
| `near-miss-*` | General questions and single-phase requests: cycle should not load; a sibling phase Skill may. |

Run it against a generated installation tree, not this source checkout:

~~~sh
node <skill-creator-root>/scripts/skill-creator.mjs activation \
  --plugin /absolute/generated/product \
  --queries integration/activation/cycle-activation.json --dry-run
~~~

Remove `--dry-run` only with authority for model calls. Results stay outside this
directory; record the campaign ID and rates in the tracker. An `inconclusive` run
can be a correct sibling load that also touched the cycle directory: inspect the
observation before counting it.
