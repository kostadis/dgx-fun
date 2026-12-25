Extracting formal events for Chapter 53. The world state has the party at `countingHouse` but the chapter opens with them departing the Spire of the Morninglord, so I'll emit travel events to reconcile.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch053 : List CitedEvent := [
  -- 053.01 A Banker's Revelation
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .soma .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .vukradin .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .valphine .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .brewbarry .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .boney .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .sridar .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .lyra .spireOfTheMorninglord },
  { chapter := 53, scene := "A Banker's Revelation",
    event := .travel .aurelanVance .spireOfTheMorninglord },

  -- 053.02 The Skeletal Horse Sighting
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .soma .protectorsEnclave },
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .vukradin .protectorsEnclave },
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .valphine .protectorsEnclave },
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .brewbarry .protectorsEnclave },
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .boney .protectorsEnclave },
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .sridar .protectorsEnclave },
  { chapter := 53, scene := "The Skeletal Horse Sighting",
    event := .travel .lyra .protectorsEnclave },

  -- 053.03 Arrival at The Board Laid Bare
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .soma .boardLaidBare },
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .vukradin .boardLaidBare },
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .valphine .boardLaidBare },
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .brewbarry .boardLaidBare },
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .boney .boardLaidBare },
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .sridar .boardLaidBare },
  { chapter := 53, scene := "Arrival at The Board Laid Bare",
    event := .travel .lyra .boardLaidBare },

  -- 053.04 Interrogating Bellows
  -- Bellows discloses delivery logistics (timing, couriers, ninth crate) to the party at the table
  -- Soma is in the kitchen with Lim during this; she learns from Lim in the next scene
  { chapter := 53, scene := "Interrogating Bellows",
    event := .reveal .bellows .vukradin .limSmugglingNetwork },
  { chapter := 53, scene := "Interrogating Bellows",
    event := .reveal .bellows .valphine .limSmugglingNetwork },
  { chapter := 53, scene := "Interrogating Bellows",
    event := .reveal .bellows .brewbarry .limSmugglingNetwork },
  { chapter := 53, scene := "Interrogating Bellows",
    event := .reveal .bellows .sridar .limSmugglingNetwork },
  { chapter := 53, scene := "Interrogating Bellows",
    event := .reveal .bellows .lyra .limSmugglingNetwork },

  -- 053.05 Lim's Secret Supplier
  -- Lim admits the sewer route to Soma in the kitchen
  { chapter := 53, scene := "Lim's Secret Supplier",
    event := .reveal .lim .soma .limSmugglingNetwork },

  -- 053.06 Planning the Stakeout
  -- Party combines Bellows' ninth-crate detail with Lim's sewer-route admission
  -- and deduces the ninth crate is moving through the sewers
  { chapter := 53, scene := "Planning the Stakeout",
    event := .witnessSecret .soma .ninthCrateInSewers },
  { chapter := 53, scene := "Planning the Stakeout",
    event := .witnessSecret .vukradin .ninthCrateInSewers },
  { chapter := 53, scene := "Planning the Stakeout",
    event := .witnessSecret .valphine .ninthCrateInSewers },
  { chapter := 53, scene := "Planning the Stakeout",
    event := .witnessSecret .brewbarry .ninthCrateInSewers },
  { chapter := 53, scene := "Planning the Stakeout",
    event := .witnessSecret .sridar .ninthCrateInSewers },
  { chapter := 53, scene := "Planning the Stakeout",
    event := .witnessSecret .lyra .ninthCrateInSewers },

  -- 053.08 Return to the Common Chord
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .soma .commonChord },
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .vukradin .commonChord },
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .valphine .commonChord },
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .brewbarry .commonChord },
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .boney .commonChord },
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .sridar .commonChord },
  { chapter := 53, scene := "Return to the Common Chord",
    event := .travel .lyra .commonChord },
  -- Anti-Margaster song performed publicly; NPCs at the venue learn the secret
  { chapter := 53, scene := "Anti-Margaster Performance",
    event := .reveal .vukradin .petra .margasterShippingMonopoly },
  { chapter := 53, scene := "Anti-Margaster Performance",
    event := .reveal .vukradin .zeleen .margasterShippingMonopoly },
  { chapter := 53, scene := "Anti-Margaster Performance",
    event := .reveal .vukradin .lorniel .margasterShippingMonopoly }
]

end Neverwinter
```

## Facts that could NOT be expressed in the frozen schema

1. **Aurelan Vance's Bimble investigation** — his discovery that Bimble was on a commission maintenance roll for 11 years, that payments stopped abruptly 7 tendays ago with no severance or forwarding, and that Bimble hasn't banked/borrowed/left the city. No schema secret maps to Bimble's financial records; `bimbleOperatedManifold` is close but Aurelan doesn't know it and his info is circumstantial.

2. **Lim's denial of the ninth crate** — the world state has Lim knowing `ninthCrateInSewers`, but narratively she denies all knowledge of a ninth crate ("I order 8"). The schema can't represent lying or contested knowledge.

3. **Many-Starred Cloaks entering the Cloak Tower** — Lim reports that associates dressed as Many-Starred Cloaks entered the Cloak Tower basement three weeks ago and emerged with nothing. No schema secret or event type for this.

4. **Lathander's Death branding dispute and deal with Petra** — the cover band, unauthorized advertising, the 500gp-valued infringement squared by an exclusive performance, perpetual likeness license, 50% gross revenue share, and 25gp plaque signing. No schema items or event types for contracts, gold, or IP.

5. **Rumor: Lord Neverember has taken a drow advisor** — circulating through the city; no matching schema secret.

6. **Brewbarry's propaganda strategy** — the deliberate plan to weaponize the band's popularity against House Margaster through music. The *reveal* of the monopoly secret captures the informational effect, but the strategic intent and crowd manipulation are unrepresented.

7. **Economic context** — doubled rents, closed shops, pre-disruption pricing at the Board Laid Bare, the third-trade-route analysis, and the connection to the manifold going dark 7 tendays ago.

8. **Relationship changes** — Aurelan/Brewbarry alliance ("Ori"/"Brew"), Soma-Lim strain ("You've changed. I remember a different Soma"), Petra's astonishment at Vukradin's transformation.

9. **Spells** (Bardic Inspiration, Bless on the performance) and **skill checks** (Insight 22/25 on Bellows, Persuasion 21/23 at the Common Chord) — no mechanical layer in the schema.
