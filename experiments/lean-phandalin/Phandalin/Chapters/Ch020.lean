import Phandalin.Schema

namespace Phandalin

/-- Chapter 20: Blood Money, Clean Gold, and Fine Wine. -/
def ch020 : List CitedEvent := [
  -- 020.01: Tavern debate — Valphine tells the party about Kaella's offer.
  ⟨20, "020.01", .reveal .valphine .vukradin .kaellaOfferedDeal⟩,
  ⟨20, "020.01", .reveal .valphine .soma .kaellaOfferedDeal⟩,
  ⟨20, "020.01", .reveal .valphine .brewbarry .kaellaOfferedDeal⟩,
  -- 020.02: Vukradin storms outside; Valphine, Soma, Harbin, and Jenna know the temple was funded
  -- with Kaella's blood money, while Harbin lies to Vukradin ("a community donation").
  ⟨20, "020.02", .witnessSecret .valphine .templeFundedByKaellaBloodMoney⟩,
  ⟨20, "020.02", .witnessSecret .soma .templeFundedByKaellaBloodMoney⟩,
  ⟨20, "020.02", .witnessSecret .harbin .templeFundedByKaellaBloodMoney⟩,
  ⟨20, "020.02", .witnessSecret .jenna .templeFundedByKaellaBloodMoney⟩,
  -- 020.03: Barthen hands over supply crates, Vincent the ox, and his signed letter of introduction.
  ⟨20, "020.03", .transferItem .barthen .brewbarry .supplyCrates⟩,
  ⟨20, "020.03", .transferItem .barthen .brewbarry .vincentTheOx⟩,
  ⟨20, "020.03", .transferItem .barthen .vukradin .barthensLetter⟩,
  -- 020.04: The four PCs travel two days through Neverwinter Wood to Falcon's Hunting Lodge.
  ⟨20, "020.04", .travel .soma .falconsLodge⟩,
  ⟨20, "020.04", .travel .vukradin .falconsLodge⟩,
  ⟨20, "020.04", .travel .valphine .falconsLodge⟩,
  ⟨20, "020.04", .travel .brewbarry .falconsLodge⟩
]

end Phandalin
