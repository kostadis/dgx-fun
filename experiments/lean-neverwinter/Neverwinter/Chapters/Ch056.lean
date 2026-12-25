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
