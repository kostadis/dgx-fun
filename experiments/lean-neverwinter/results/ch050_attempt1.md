I'll trace the chapter events against the frozen schema and verified world state.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch050 : List CitedEvent := [
  -- 050.02: Party travels from Protector's Enclave to the Moonstone Mask
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .soma .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .vukradin .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .valphine .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .brewbarry .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .boney .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .sridar .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .lyra .moonstoneMask },
  -- 050.04: Vukradin returns the Meliamne statue to Lord Cassian
  { chapter := 50, scene := "050.04 Meeting Lord Cassian",
    event := .transferItem .vukradin .lordCassian .meliamneStatue },
  -- 050.06: Cullen Sharpe arrives from the Counting House
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .travel .cullenSharpe .moonstoneMask },
  -- 050.06: Cullen pitches Margaster's distribution monopoly to the party and Cassian
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .soma .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .vukradin .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .valphine .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .brewbarry .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .sridar .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .lyra .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .lordCassian .margasterShippingMonopoly },
  -- 050.07: Aldus arrives from Neverember's Estate with a formal summons
  { chapter := 50, scene := "050.07 A Summons from the Lord Protector",
    event := .travel .aldus .moonstoneMask }
]

end Neverwinter
```

## Major Chapter 50 facts NOT expressible in the frozen schema

1. **Lady Elara's death predates Ch50.** The world state lists `ladyElara` as `alive` at `moonstoneMask`, but the narrative says she was killed 8 days before the party arrived, during a festival. The `.kill` event requires a specific `Actor` as killer — Cassian blames "House Margaster" generically but no individual killer is identified. This likely needs a world-state correction or a synthesized pre-Ch50 event.

2. **The Margaster extortion.** Cullen Sharpe extracts 200 gold from Lord Cassian via a fraudulent Harbor Authority writ. Neither gold nor the writ is a tracked `Item`.

3. **Cassian's secondhand account of the gnome technician.** His description of a gnome mapping the manifold's planar routing almost certainly refers to Bimble, hinting at `bimbleOperatedManifold` — but Cassian doesn't know that secret (only Bimble does), so no `.reveal` can fire. The party gains suspicion, not confirmed knowledge.

4. **All gold flows.** Cassian's 50gp-per-companion reward, the studio donations, and Vukradin's 550gp fundraiser are untrackable (no gold `Item`).

5. **Faction exposition.** The extensive political recap (Lords' Alliance, Zhentarim, Harpers, Emerald Enclave, Order of the Gauntlet) has no schema representation.

6. **Cultural/reputation events.** Vukradin's fame, Brewbarry's fashion influence, the musical performance, Valphine's glowing-eyes avatar status — no event vocabulary for any of this.

7. **Neverember's summons and political interest.** The Lord Protector's concern about dragon-like wealth hoarding, the Candlekeep Report, and the party's unauthorized Phandalin government change — political attention with no schema construct.

8. **Prutha's departure on crusade** and **the Aldus/Alducia autograph scene** — neither the character nor the item exists in the schema.
