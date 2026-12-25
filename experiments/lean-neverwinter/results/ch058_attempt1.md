I'll trace through Chapter 58's scenes against the frozen schema and world state to extract the formal events.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch058 : List CitedEvent := [
  -- 058.02: Lord Cassian returns to his manor for the tea invitation
  { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .travel .lordCassian .cassiansManor }
  -- Party travels from Neverember's estate to Cassian's manor
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .travel .soma .cassiansManor }
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .travel .vukradin .cassiansManor }
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .travel .valphine .cassiansManor }
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .travel .brewbarry .cassiansManor }
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .travel .boney .cassiansManor }
  -- Valphine tells Cassian that Bimble operated the manifold
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .reveal .valphine .lordCassian .bimbleOperatedManifold }
  -- Valphine tells Cassian that Bimble is alive and sheltered at the Spire
  , { chapter := 58, scene := "058.02 Tea with Lord Cassian"
    event := .reveal .valphine .lordCassian .bimbleShelteredAtSpire }

  -- 058.03: Party visits the Neverwinter Commission
  , { chapter := 58, scene := "058.03 The Neverwinter Commission"
    event := .travel .soma .neverwinterCommission }
  , { chapter := 58, scene := "058.03 The Neverwinter Commission"
    event := .travel .vukradin .neverwinterCommission }
  , { chapter := 58, scene := "058.03 The Neverwinter Commission"
    event := .travel .valphine .neverwinterCommission }
  , { chapter := 58, scene := "058.03 The Neverwinter Commission"
    event := .travel .brewbarry .neverwinterCommission }
  , { chapter := 58, scene := "058.03 The Neverwinter Commission"
    event := .travel .boney .neverwinterCommission }

  -- 058.04: Soma goes alone to collect Rsolk's debt
  , { chapter := 58, scene := "058.04 Sewer Errands"
    event := .travel .soma .neverwinterSewers }
  -- Rest of party heads to Common Chord for sound check
  , { chapter := 58, scene := "058.04 Concert Prep"
    event := .travel .vukradin .commonChord }
  , { chapter := 58, scene := "058.04 Concert Prep"
    event := .travel .valphine .commonChord }
  , { chapter := 58, scene := "058.04 Concert Prep"
    event := .travel .brewbarry .commonChord }
  , { chapter := 58, scene := "058.04 Concert Prep"
    event := .travel .boney .commonChord }

  -- 058.05: Soma returns from sewers to Common Chord
  , { chapter := 58, scene := "058.05 Arrival at Common Chord"
    event := .travel .soma .commonChord }

  -- 058.06: Rsolk attends the concert
  , { chapter := 58, scene := "058.06 Concert"
    event := .travel .rsolk .commonChord }
  -- Concert songs publicly accuse House Margaster; Rsolk learns this
  , { chapter := 58, scene := "058.06 Concert"
    event := .reveal .vukradin .rsolk .margasterShippingMonopoly }
]

end Neverwinter
```

## Facts that could NOT be expressed in the frozen schema

1. **Vukradin's election clause** — Aldus clarifies Vukradin can call an election as mayor. The `mayoralDecree` item and `vukradinAppointedMayor` secret already exist, but the election mechanic is a political/legal nuance with no schema representation.

2. **Harbor relief for Ilsbeth Marrow** — Neverember grants temporary fee reduction to Marrow and Sons. No schema event for economic decrees.

3. **Letter of introduction** — Aldus drafts a letter granting the party standing at the Commission. Not a tracked `Item`.

4. **Cassian's evidence dossier** — The commercial service contract, Elara's records request, forged harbor writ, Elara's final note ("The failure is profitable only if somebody knew the road would stay closed"), and harbor continuity file are all specific evidence documents not in the `Item` enum.

5. **Elara's murder** — Cassian confirms his cousin was killed "in a way that she could not be raised." This predates the tracked chapters, and there is no murder-specific `Secret`. (Note: `ladyElara` remains listed as alive in the world state — if she is the same person as the murdered Elara Seasong Meliamne, her death predates Ch 50 and was never modeled.)

6. **Soma's planar sense detection** — Reality-warping residue on the Commission's paperwork (but not the Factor himself). No tracked secret captures this discovery.

7. **The Factor's nature** — Foreknowledge of the visit, never saying "I," uniform handwriting across all documents, tautological self-description. These are characterization details, not discrete schema events.

8. **250 gold debt payment** — Gold is not a tracked `Item`.

9. **Concert proceeds** — 1,875 gold party share of 3,750 gross. Not a tracked item or event.

10. **Lorniel** — Vukradin's non-magical double and tribute act. His existence and 25-gold payment are characterization, not schema events.

11. **The well-dressed listener** — Leaves toward the docks (Margaster offices) after the accusations. Not a tracked `Actor`.

12. **Valphine's title** — "Bishop of Searing Light" is a social/political status with no schema representation.

13. **Vukradin's theory about a hidden power controlling Neverember** — Not a tracked `Secret`.

14. **Rsolk's roses and the "puppet" dance craze** — Crowd reactions and cultural moments have no schema representation.
