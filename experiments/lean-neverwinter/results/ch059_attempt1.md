Extracting Ch59 events against the frozen schema and verified world state.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch059 : List CitedEvent := [
  -- Party travels to the Fallen Tower
  ⟨59, "059.02 A Nervous Encounter on the Way",   .travel .soma .fallenTower⟩,
  ⟨59, "059.02 A Nervous Encounter on the Way",   .travel .vukradin .fallenTower⟩,
  ⟨59, "059.02 A Nervous Encounter on the Way",   .travel .valphine .fallenTower⟩,
  ⟨59, "059.02 A Nervous Encounter on the Way",   .travel .brewbarry .fallenTower⟩,
  ⟨59, "059.02 A Nervous Encounter on the Way",   .travel .boney .fallenTower⟩,
  -- Soma witnesses Aletra's lab in the pocket dimension, exits to Docks warehouse
  ⟨59, "059.04 A Rat in the Laboratory",           .witnessSecret .soma .aletraRunsFallenTowerLab⟩,
  ⟨59, "059.04 A Rat in the Laboratory",           .travel .soma .neverwinterDocks⟩,
  -- Tamsin reveals her courier network to the party (Soma absent)
  ⟨59, "059.05 Interrogating the Courier",         .reveal .tamsin .vukradin .tamsinCourierNetwork⟩,
  ⟨59, "059.05 Interrogating the Courier",         .reveal .tamsin .valphine .tamsinCourierNetwork⟩,
  ⟨59, "059.05 Interrogating the Courier",         .reveal .tamsin .brewbarry .tamsinCourierNetwork⟩,
  ⟨59, "059.05 Interrogating the Courier",         .reveal .tamsin .boney .tamsinCourierNetwork⟩,
  -- Soma returns to the Fallen Tower
  ⟨59, "059.06 Soma's Return",                     .travel .soma .fallenTower⟩,
  -- Soma reveals Aletra's lab operation to the party
  ⟨59, "059.06 Soma's Return",                     .reveal .soma .vukradin .aletraRunsFallenTowerLab⟩,
  ⟨59, "059.06 Soma's Return",                     .reveal .soma .valphine .aletraRunsFallenTowerLab⟩,
  ⟨59, "059.06 Soma's Return",                     .reveal .soma .brewbarry .aletraRunsFallenTowerLab⟩,
  ⟨59, "059.06 Soma's Return",                     .reveal .soma .boney .aletraRunsFallenTowerLab⟩,
  -- Party catches Soma up on Tamsin's courier network
  ⟨59, "059.06 Soma's Return",                     .reveal .vukradin .soma .tamsinCourierNetwork⟩
]

end Neverwinter
```

## Facts NOT expressible in the frozen schema

1. **Aletra's pocket dimension** — no schema `Loc` for it. Soma's journey through the satchel, her time in the lab, and Aletra's claim that "I cannot be found, you can only be expected here" cannot be located. Modeled as `witnessSecret` (no location constraint) + `travel` to `neverwinterDocks` (the exit point).

2. **Model 1486 manual custody gap** — the chapter says the party "possesses the correct manual, which had been with Bimble," but the entering world state has `bimble` as holder. No explicit in-chapter transfer scene occurs (bimble is sheltered at the Spire, the party is at the Fallen Tower), so no `transferItem` can be emitted without inventing a co-location that the narrative doesn't describe.

3. **Model 1489 manual pre-existing discrepancy** — the world state has `aletra` as holder, but the 2026-10-23 ruling says the party still holds it. This predates Ch59.

4. **Copy of the Model 1486 manual** — the GM confirms a copy was created (059.07), but no "copy" item exists in the schema.

5. **Aletra's Magic Missile attack on Soma** — non-lethal combat has no event constructor. Soma survives; no `kill`.

6. **Aletra's demand, bribe, and authenticating detail** — Aletra demands the 1486 manual via dead drop, offers 300 gp to Vukradin's studio, and provides a family secret (mother's cape color) as proof. Negotiation and monetary offers are not expressible; the cape-color detail is not a tracked `Secret`.

7. **Aletra's ultimatum to Valphine** — "abandon your light god and return to the family" / plans to restore House Sotorra. Dialogue and factional alignment, not a tracked secret.

8. **The transport machine works** — Soma arrives through a supposedly broken receiving machine at the Docks warehouse. The party's realization that the network is at least partially functional is a major plot point with no matching `Secret`.

9. **Non-tracked actors** — the nervous young worker (sending stone loan, directions to Guild Registry), the Uthgardtian protester (barbarian aesthetic, political redirection toward Margaster), and Vagdru One-Ear's neutral-ground enforcement are all flavor that the schema cannot capture.

10. **Brewbarry's political intervention** — redirecting citizen protest anger from Neverember to Margaster. No event constructor for persuasion or political influence.

11. **The Collector** — Tamsin reveals a rival artifact buyer competing with Aletra. No tracked actor or secret for the Collector.
