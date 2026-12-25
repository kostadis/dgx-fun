```lean
import Neverwinter.Schema

namespace Neverwinter

def ch055 : List CitedEvent := [
  -- 055.02: Harper Seat's pre-existing intelligence, confirmed during the meeting
  --   (she runs Lim, fights Margaster's routes, sent agents after the ninth crate,
  --    and knows the Manifold mechanic disappeared)
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .margasterShippingMonopoly },
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .limSmugglingNetwork },
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .ninthCrateInSewers },
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .bimbleOperatedManifold },
  -- 055.02: Harper Seat reveals the Manifold mechanic's role and disappearance
  --   (party did NOT previously know bimbleOperatedManifold; Seat confirms it)
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .soma .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .vukradin .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .valphine .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .brewbarry .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .boney .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .sridar .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .lyra .bimbleOperatedManifold },
  -- 055.04: Party descends to the sewers to clear rift weavers
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .soma .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .vukradin .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .valphine .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .brewbarry .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .boney .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .sridar .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .lyra .neverwinterSewers }
]

end Neverwinter
```

## Pre-condition verification

| Event | Key checks |
|---|---|
| `witnessSecret harperSeat *` (×4) | harperSeat is alive ✓ |
| `reveal harperSeat → party (bimbleOperatedManifold)` (×7) | harperSeat alive ✓, listeners alive ✓, all co-located at `houseOfAThousandFaces` ✓, harperSeat knows secret after preceding `witnessSecret` ✓ |
| `travel [party] → neverwinterSewers` (×7) | All alive ✓, none captured ✓ |

**Note on the `witnessSecret` block:** The Harper Seat clearly possesses `margasterShippingMonopoly`, `limSmugglingNetwork`, `ninthCrateInSewers`, and `bimbleOperatedManifold` from her own intelligence network — Lim reports to her, her agents tried to follow the ninth crate's collector, and she describes the Manifold mechanic's disappearance. These weren't tracked in prior chapters, so they're established here as pre-existing knowledge surfaced during the meeting.

**Note on `bimbleOperatedManifold`:** This is the one secret the party genuinely *gains* this chapter. The Harper Seat confirms that a specific mechanic was responsible for the Manifold and disappeared — connecting the ninth crate, the missing gnome, and the Manifold shutdown. The party had pieces (ninth crate, rift weavers) but not this link.

## Major Chapter 55 facts NOT expressible in the frozen schema

1. **Valphine reveals Aletra's name and House Sotorra to the Harper Seat.** The closest secret is `aletraRunsFallenTowerLab`, but no party member knows it — Valphine only suspects the Drow is her sister. "Aletra exists and is from House Sotorra" isn't a tracked secret.

2. **Two lesser Rift Weavers killed in combat.** Only `riftWeaverPrime` is a tracked actor; unnamed pack members can't be `.kill`-ed.

3. **Rsolk accepts 250gp to have the party clear the junction.** Economic contracts have no schema representation.

4. **Combat spells and tactical state** (Freedom of Movement on Brewbarry, Flaming Sphere burning webs, Doom Sphere imposing psychic damage/save penalties, Bless turning misses into hits, Soma's giant-spider Wild Shape). No combat-mechanics layer.

5. **The Rift Weavers' fixation on Vukradin** — creature targeting behavior/motivation not modeled.

6. **Harper Seat deliberately withholds information while probing what the party knows** — social/insight dynamics not modeled.

7. **Party's growing fame and Vukradin's reputation in Neverwinter** — narrative/social state not tracked.
