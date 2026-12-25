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
