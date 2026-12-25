import Neverwinter.Schema

namespace Neverwinter

def ch057 : List CitedEvent := [
  -- 057.01  Party travels to Bimble's sewer hideout
  { chapter := 57, scene := "057.01", event := .travel .soma .bimblesHideout },
  { chapter := 57, scene := "057.01", event := .travel .vukradin .bimblesHideout },
  { chapter := 57, scene := "057.01", event := .travel .valphine .bimblesHideout },
  { chapter := 57, scene := "057.01", event := .travel .brewbarry .bimblesHideout },
  { chapter := 57, scene := "057.01", event := .travel .boney .bimblesHideout },
  -- Bimble discusses his manifold role with the party (state has only bimble knowing this)
  { chapter := 57, scene := "057.01", event := .reveal .bimble .vukradin .bimbleOperatedManifold },
  { chapter := 57, scene := "057.01", event := .witnessSecret .soma .bimbleOperatedManifold },
  { chapter := 57, scene := "057.01", event := .witnessSecret .valphine .bimbleOperatedManifold },
  { chapter := 57, scene := "057.01", event := .witnessSecret .brewbarry .bimbleOperatedManifold },
  { chapter := 57, scene := "057.01", event := .witnessSecret .boney .bimbleOperatedManifold },

  -- 057.02  Party and Bimble move to the dead drow for Speak with Dead
  { chapter := 57, scene := "057.02", event := .travel .soma .neverwinterSewers },
  { chapter := 57, scene := "057.02", event := .travel .vukradin .neverwinterSewers },
  { chapter := 57, scene := "057.02", event := .travel .valphine .neverwinterSewers },
  { chapter := 57, scene := "057.02", event := .travel .brewbarry .neverwinterSewers },
  { chapter := 57, scene := "057.02", event := .travel .boney .neverwinterSewers },
  { chapter := 57, scene := "057.02", event := .travel .bimble .neverwinterSewers },
  { chapter := 57, scene := "057.02", event := .speakWithDead .valphine .deadDrow .deadDrowIntel },
  { chapter := 57, scene := "057.02", event := .witnessSecret .soma .deadDrowIntel },
  { chapter := 57, scene := "057.02", event := .witnessSecret .vukradin .deadDrowIntel },
  { chapter := 57, scene := "057.02", event := .witnessSecret .brewbarry .deadDrowIntel },
  { chapter := 57, scene := "057.02", event := .witnessSecret .boney .deadDrowIntel },
  { chapter := 57, scene := "057.02", event := .witnessSecret .bimble .deadDrowIntel },

  -- 057.03  Smuggling Bimble under invisibility to the Spire
  { chapter := 57, scene := "057.03", event := .travel .soma .spireOfTheMorninglord },
  { chapter := 57, scene := "057.03", event := .travel .vukradin .spireOfTheMorninglord },
  { chapter := 57, scene := "057.03", event := .travel .valphine .spireOfTheMorninglord },
  { chapter := 57, scene := "057.03", event := .travel .brewbarry .spireOfTheMorninglord },
  { chapter := 57, scene := "057.03", event := .travel .boney .spireOfTheMorninglord },
  { chapter := 57, scene := "057.03", event := .travel .bimble .spireOfTheMorninglord },

  -- 057.05  Brother Aldric shelters Bimble; party explains the drow threat
  { chapter := 57, scene := "057.05", event := .shelter .brotherAldric .bimble },
  { chapter := 57, scene := "057.05", event := .witnessSecret .brotherAldric .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .witnessSecret .soma .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .witnessSecret .vukradin .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .witnessSecret .valphine .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .witnessSecret .brewbarry .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .witnessSecret .boney .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .witnessSecret .bimble .bimbleShelteredAtSpire },
  { chapter := 57, scene := "057.05", event := .reveal .vukradin .brotherAldric .deadDrowIntel },

  -- 057.06  Ilsbeth Marrow approaches outside the temple
  { chapter := 57, scene := "057.06", event := .travel .ilsbethMarrow .spireOfTheMorninglord },
  { chapter := 57, scene := "057.06", event := .witnessSecret .ilsbethMarrow .margasterShippingMonopoly },

  -- 057.06  Neverember and Aldus are already at the estate (off-screen)
  { chapter := 57, scene := "057.06", event := .travel .lordNeverember .neverembersEstate },
  { chapter := 57, scene := "057.06", event := .travel .aldus .neverembersEstate },

  -- 057.07  Dinner with Lord Neverember
  { chapter := 57, scene := "057.07", event := .travel .soma .neverembersEstate },
  { chapter := 57, scene := "057.07", event := .travel .vukradin .neverembersEstate },
  { chapter := 57, scene := "057.07", event := .travel .valphine .neverembersEstate },
  { chapter := 57, scene := "057.07", event := .travel .brewbarry .neverembersEstate },
  { chapter := 57, scene := "057.07", event := .travel .boney .neverembersEstate },
  -- Neverember reveals the mayoral decree
  { chapter := 57, scene := "057.07", event := .reveal .lordNeverember .vukradin .vukradinAppointedMayor },
  { chapter := 57, scene := "057.07", event := .witnessSecret .soma .vukradinAppointedMayor },
  { chapter := 57, scene := "057.07", event := .witnessSecret .valphine .vukradinAppointedMayor },
  { chapter := 57, scene := "057.07", event := .witnessSecret .brewbarry .vukradinAppointedMayor },
  { chapter := 57, scene := "057.07", event := .witnessSecret .boney .vukradinAppointedMayor },
  { chapter := 57, scene := "057.07", event := .witnessSecret .aldus .vukradinAppointedMayor },
  { chapter := 57, scene := "057.07", event := .transferItem .lordNeverember .vukradin .mayoralDecree },
  -- Valphine warns Neverember about profiteering from the manifold failure
  { chapter := 57, scene := "057.07", event := .reveal .valphine .lordNeverember .margasterShippingMonopoly },
  { chapter := 57, scene := "057.07", event := .witnessSecret .aldus .margasterShippingMonopoly }
]

end Neverwinter
