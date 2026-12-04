# XML_Reference

How XML constructs work and what confirms them. Layers V/A/D/S: AI_RULES.md (Repository map). Samples of correctness: V and A only.

| Need | Open |
|---|---|
| tag or attribute lookup | TAGS.md (generated, described tags only), then grep V/A |
| structure | 01 files and references, 02 modifiers and effects, 03 conditions, 04 actions, 05 targets and areas, 06 traits and Features |
| tested in game | TESTED.md |

## Method limits
- A sample confirms syntax, not behavior (labels: ../README.md).
- Action-type logic lives in the engine; XML only sets parameters; the engine accepts no custom tags [W].
- Check a type in the same root folder as your object (Units, Buildings, Cities, Factions, Items): a sample under another root does not count; a type without one is [X].
- The strict parser rejects some original and AIO files; a parser error is not a game error [S], and at least one such AIO file works in game [T]. Compare with the original state; keep no list.
- `TAGS.md` is generated from the repository by `tools/build_catalogs.py`; do not edit by hand.
