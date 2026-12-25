I'll trace through Chapter 56 against the frozen schema and verified world state.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch056 : List CitedEvent := [
  -- 056.01: Party descends into the sewers for the Rift Weaver battle
  { chapter := 56, scene := "056.01", event := .travel .soma .neverwinterSewers },
  { chapter := 56, scene := "056.01", event := .travel .vukradin .neverwinterSewers },
  { chapter := 56, scene := "056.01", event := .travel .valphine .neverwinterSewers },
  { chapter := 56, scene := "056.01", event := .travel .brewbarry .neverwinterSewers },
  { chapter := 56, scene := "056.01", event := .travel .boney .neverwinterSewers },
  -- Brewbarry kills the Rift Weaver Prime at the edge of his giant reach
  { chapter := 56, scene := "056.01", event := .kill .brewbarry .riftWeaverPrime },
  -- 056.04: Party follows the northeast passage to Bimble's hideout
  { chapter := 56, scene := "056.04", event := .travel .soma .bimblesHideout },
  { chapter := 56, scene := "056.04", event := .travel .vukradin .bimblesHideout },
  { chapter := 56, scene := "056.04", event := .travel .valphine .bimblesHideout },
  { chapter := 56, scene := "056.04", event := .travel .brewbarry .bimblesHideout },
  { chapter := 56, scene := "056.04", event := .travel .boney .bimblesHideout },
  -- 056.05: Bimble demonstrates knowledge of the Margaster trade takeover
  { chapter := 56, scene := "056.05", event := .witnessSecret .bimble .margasterShippingMonopoly },
  -- Bimble reveals he is the manifold operator
  { chapter := 56, scene := "056.05", event := .reveal .bimble .soma .bimbleOperatedManifold },
  { chapter := 56, scene := "056.05", event := .reveal .bimble .vukradin .bimbleOperatedManifold },
  { chapter := 56, scene := "056.05", event := .reveal .bimble .valphine .bimbleOperatedManifold },
  { chapter := 56, scene := "056.05", event := .reveal .bimble .brewbarry .bimbleOperatedManifold },
  { chapter := 56, scene := "056.05", event := .reveal .bimble .boney .bimbleOperatedManifold },
  -- Brewbarry declares Bimble under the party's protection
  { chapter := 56, scene := "056.05", event := .shelter .brewbarry .bimble }
]

end Neverwinter
```

**Precondition verification:**

| Event | Key checks |
|---|---|
| Party → sewers | All alive, not captured, start at houseOfAThousandFaces |
| kill brewbarry riftWeaverPrime | Both alive, both at neverwinterSewers after travel |
| Party → bimblesHideout | All alive after battle (Vukradin revived between scenes) |
| witnessSecret bimble margasterShippingMonopoly | bimble alive at bimblesHideout |
| reveal bimble → party (bimbleOperatedManifold) | bimble knows it (initial state: knownBy=[bimble]), all co-located at bimblesHideout |
| shelter brewbarry bimble | Both alive, co-located at bimblesHideout |

**Major Chapter 56 facts that CANNOT be expressed in the frozen schema:**

1. **Soma closes the planar rift with Meril's Staff** (scenes 056.03) — no "close rift" or "use artifact" event type; also no way to model the staff losing a leaf (4→3).
2. **Vukradin knocked unconscious and revived** — no unconscious/stabilize life states; only alive/captured/sheltered/dead.
3. **Carver's Obsidian Sword temporarily stolen by the Prime then recovered** — not a tracked Item; even if it were, the Prime dies holding it and the schema has no "drop on death" mechanic.
4. **Treasure and non-tracked items found** — 700cp/5000sp/1700gp in gems, Hide Armor of Blasting, two (non-tracked) Harper pins from dead operatives.
5. **Valphine recognizes House Sotorra crest on the dead drow's tattoo** — the drow is dead and co-located, but the crest recognition is not `deadDrowIntel` (that requires `speakWithDead`); no "recognize insignia" event.
6. **Sridar identified as the drow woman who visited Bimble** — happened before Ch56; no secret in the schema for "Sridar investigated the manifold."
7. **Rat Pack presence and movements** — no tracked Rat Pack actor.
8. **Bimble's detailed account of the manifold's failure, the unknown saboteur, and Commission pressure** — narrative context with no matching secret or event beyond `bimbleOperatedManifold` and `margasterShippingMonopoly`.
9. **Combat mechanics** — Flaming Sphere, Guiding Bolt, Bless, Silvery Barbs, Starry Wisp, Freedom of Movement, all lesser Rift Weaver kills.
10. **Pending dinner with Lord Neverember** — no "schedule meeting" event; the dinner hasn't occurred yet.
