```lean
import Neverwinter.Schema

namespace Neverwinter

def ch054 : List CitedEvent := [
  -- 054.01: Party travels from Counting House to Common Chord
  ⟨54, "054.01 Rumors and Preparations", .travel .soma .commonChord⟩,
  ⟨54, "054.01 Rumors and Preparations", .travel .vukradin .commonChord⟩,
  ⟨54, "054.01 Rumors and Preparations", .travel .valphine .commonChord⟩,
  ⟨54, "054.01 Rumors and Preparations", .travel .brewbarry .commonChord⟩,
  ⟨54, "054.01 Rumors and Preparations", .travel .boney .commonChord⟩,
  ⟨54, "054.01 Rumors and Preparations", .travel .sridar .commonChord⟩,
  ⟨54, "054.01 Rumors and Preparations", .travel .lyra .commonChord⟩,

  -- 054.02: Denvar and Rsolk already at the sewers; party moves to stakeout
  ⟨54, "054.02 Sewer Stakeout", .travel .denvar .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .rsolk .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .soma .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .vukradin .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .valphine .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .brewbarry .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .boney .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .sridar .neverwinterSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .travel .lyra .neverwinterSewers⟩,

  -- Party witnesses 8 unmarked crates for Lim (smuggling network)
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .soma .limSmugglingNetwork⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .vukradin .limSmugglingNetwork⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .valphine .limSmugglingNetwork⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .brewbarry .limSmugglingNetwork⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .boney .limSmugglingNetwork⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .sridar .limSmugglingNetwork⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .lyra .limSmugglingNetwork⟩,

  -- Party witnesses the ninth crate retrieved by construct into the sewers
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .soma .ninthCrateInSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .vukradin .ninthCrateInSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .valphine .ninthCrateInSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .brewbarry .ninthCrateInSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .boney .ninthCrateInSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .sridar .ninthCrateInSewers⟩,
  ⟨54, "054.02 Sewer Stakeout", .witnessSecret .lyra .ninthCrateInSewers⟩,

  -- Denvar departs the grill, returns to Bluelake District
  ⟨54, "054.02 Sewer Stakeout", .travel .denvar .bluelakeDistrict⟩,

  -- Party splits: main group follows Denvar to Bluelake District
  ⟨54, "054.04 Stakeout of Denvar", .travel .soma .bluelakeDistrict⟩,
  ⟨54, "054.04 Stakeout of Denvar", .travel .valphine .bluelakeDistrict⟩,
  ⟨54, "054.04 Stakeout of Denvar", .travel .brewbarry .bluelakeDistrict⟩,
  ⟨54, "054.04 Stakeout of Denvar", .travel .boney .bluelakeDistrict⟩,
  ⟨54, "054.04 Stakeout of Denvar", .travel .sridar .bluelakeDistrict⟩,
  ⟨54, "054.04 Stakeout of Denvar", .travel .lyra .bluelakeDistrict⟩,

  -- 054.03: Rsolk reveals rift-weaver infestation to Vukradin (both in sewers)
  ⟨54, "054.03 Encounter in the Sewers", .reveal .rsolk .vukradin .riftWeaversInSewers⟩,

  -- Vukradin escorted out, rejoins party in Bluelake District
  ⟨54, "054.05 Dead Drop", .travel .vukradin .bluelakeDistrict⟩,

  -- Vukradin shares rift-weaver intel with the party
  ⟨54, "054.05 Dead Drop", .reveal .vukradin .soma .riftWeaversInSewers⟩,
  ⟨54, "054.05 Dead Drop", .reveal .vukradin .valphine .riftWeaversInSewers⟩,
  ⟨54, "054.05 Dead Drop", .reveal .vukradin .brewbarry .riftWeaversInSewers⟩,
  ⟨54, "054.05 Dead Drop", .reveal .vukradin .boney .riftWeaversInSewers⟩,
  ⟨54, "054.05 Dead Drop", .reveal .vukradin .sridar .riftWeaversInSewers⟩,
  ⟨54, "054.05 Dead Drop", .reveal .vukradin .lyra .riftWeaversInSewers⟩,

  -- Entire party enters the House of a Thousand Faces
  ⟨54, "054.05 Dead Drop", .travel .soma .houseOfAThousandFaces⟩,
  ⟨54, "054.05 Dead Drop", .travel .vukradin .houseOfAThousandFaces⟩,
  ⟨54, "054.05 Dead Drop", .travel .valphine .houseOfAThousandFaces⟩,
  ⟨54, "054.05 Dead Drop", .travel .brewbarry .houseOfAThousandFaces⟩,
  ⟨54, "054.05 Dead Drop", .travel .boney .houseOfAThousandFaces⟩,
  ⟨54, "054.05 Dead Drop", .travel .sridar .houseOfAThousandFaces⟩,
  ⟨54, "054.05 Dead Drop", .travel .lyra .houseOfAThousandFaces⟩
]

end Neverwinter
```

## Precondition audit

| Step | Check | Status |
|---|---|---|
| Party → commonChord | All 7 alive at countingHouse | OK |
| Denvar → neverwinterSewers | Alive at bluelakeDistrict | OK |
| Rsolk → neverwinterSewers | Alive at bluelakeDistrict | OK |
| Party → neverwinterSewers | All 7 alive at commonChord | OK |
| witnessSecret ×14 | All alive | OK |
| Denvar → bluelakeDistrict | Alive at neverwinterSewers | OK |
| 6 party → bluelakeDistrict | All alive at neverwinterSewers | OK |
| Rsolk reveals to Vukradin | Both at neverwinterSewers; Rsolk knows riftWeaversInSewers | OK |
| Vukradin → bluelakeDistrict | Alive at neverwinterSewers | OK |
| Vukradin reveals ×6 | Vukradin now knows secret; all listeners at bluelakeDistrict | OK |
| Party → houseOfAThousandFaces | All 7 alive at bluelakeDistrict | OK |

## Major Chapter 54 facts NOT expressible in the frozen schema

1. **Brass-and-leather construct** — a cat-sized mechanical entity retrieves the ninth crate; not an `Actor`, so its action and destination can't be tracked.
2. **Wisdom save / magical aversion** — Vukradin fails a save against an area effect that makes his route seem boring; no compulsion or mental-influence event type.
3. **Harper symbol discovery** — the party finds Harper insignia in the House of a Thousand Faces basement, linking the dead drop to the Harpers. No corresponding `Secret` exists.
4. **Monetary events** — 20 gp studio fundraising, Petra's pending 500 gp likeness deal, Denvar's dead-drop payment, rent obligation.
5. **Spellcasting** — Find Familiar (rat scout), Knock (dead drop inner closure). No spell event type.
6. **Skill checks and social deception** — Vukradin's Deception 23 with Rsolk's men, Valphine's Insight on Denvar, persuasion rolls for studio patrons.
7. **Untracked NPCs** — Wick, Sabbatha, Old Hesp, Ondrelle Kass, Uncle Tom, the second carrier. Not in the `Actor` enum.
8. **Rumor of Neverember's new Drow advisor** — discussed but not a tracked `Secret`.
9. **Delivery chits as evidence** — "9 crates, 3rd hour, 8 up, 1 down" with house mark and weekly settlement. Not a tracked `Item`.
10. **Tidal mechanics** — two high/two low tides per day constrain sewer exploration windows.
