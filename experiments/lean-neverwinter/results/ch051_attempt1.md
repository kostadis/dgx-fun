I'll trace through the chapter against the frozen world state and extract the valid transitions.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch051 : List CitedEvent := [
  -- 051.01  Party travels from the Moonstone Mask to the Counting House
  ⟨51, "051.01 party arrives at counting house", .travel .soma .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .vukradin .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .valphine .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .brewbarry .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .boney .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .sridar .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .lyra .countingHouse⟩,

  -- 051.03  Aurelan hands Vukradin the letter of credit (Mountain's Toe dividend)
  ⟨51, "051.03 aurelan transfers letter of credit to vukradin", .transferItem .aurelanVance .vukradin .letterOfCredit⟩,

  -- 051.04  Party discusses the Margaster shipping monopoly; Boney overhears
  ⟨51, "051.04 boney learns margaster monopoly", .reveal .soma .boney .margasterShippingMonopoly⟩,

  -- 051.05  Perrin Alagondar approaches the party outside the Counting House
  ⟨51, "051.05 perrin approaches party at counting house", .travel .perrinAlagondar .countingHouse⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .soma .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .vukradin .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .valphine .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .brewbarry .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .boney .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .sridar .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .lyra .alagondarHeirClaim⟩,

  -- 051.05  Party shares the Margaster monopoly context with Perrin
  ⟨51, "051.05 party shares margaster monopoly with perrin", .reveal .soma .perrinAlagondar .margasterShippingMonopoly⟩,

  -- 051.06  Margaster notary already possesses knowledge of the heir claim (maintains the genealogy)
  ⟨51, "051.06 notary knows alagondar heir claim", .witnessSecret .margasterNotary .alagondarHeirClaim⟩,

  -- 051.08  Cullen Sharpe is pre-positioned at Margaster Logistics (Eastern Quay)
  ⟨51, "051.08 cullen at margaster logistics", .travel .cullenSharpe .margasterLogistics⟩,

  -- 051.08  Party and Perrin travel to Margaster Logistics
  ⟨51, "051.08 party travels to margaster logistics", .travel .soma .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .vukradin .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .valphine .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .brewbarry .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .boney .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .sridar .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .lyra .margasterLogistics⟩,
  ⟨51, "051.08 perrin travels to margaster logistics", .travel .perrinAlagondar .margasterLogistics⟩
]

end Neverwinter
```

---

### Major Chapter 51 facts that could NOT be expressed in the frozen schema

1. **Necklace of Fireballs** — The entire ownership dispute (Perrin's claim, Boney's cross-examination, Brewbarry's crumpled paperwork, the three-witness condition) can't be tracked because the necklace is not in the `Item` enum.

2. **Rimardo & Corrin** — Their appearance as "divine accountants," the moral audit, and the comedic-compliance stamp are unrepresentable (not in `Actor`).

3. **The Fixer** — The unnamed Margaster agent who produces notarized paperwork, gets grabbed by Brewbarry, and reaches for his weapon is not a tracked `Actor`.

4. **Business loan & bathrobe venture** — The loan paperwork Aurelan signs, the letter of introduction from Linene, and the entire business arrangement have no corresponding `Item` or `Event`.

5. **Cullen's gnome hint** — Cullen reveals that "a gnome" was hired to work on the manifold before it broke. This is a partial step toward `bimbleOperatedManifold`, but the party does not learn it was Bimble, so the secret threshold isn't met.

6. **Shuttered shipping hub** — The party physically observes the closed building near the docks (the former manifold site) with Lord Neverember's civic notice. No `Event` constructor captures witnessing a location's state.

7. **Elven chainmail** — Valphine gives Brewbarry a suit of elven chain (not a tracked `Item`).

8. **Social/skill encounters** — Brewbarry's failed intimidation of Cullen (rolled 6), his botched deception about the device as a business opportunity (double ones), Vukradin's persuasion rolls, and Valphine's perception check on the paperwork (24) have no schema representation.

9. **Arranged future meeting** — The party schedules a post-concert meeting at the Spire of the Morninglord for Perrin to present three independent witnesses. Future commitments aren't events.

10. **Perrin's political agenda** — His framing of the Alagondars as the "first family" opposing "that imposter Neverember" is a political stance, not a tracked `Secret`.
