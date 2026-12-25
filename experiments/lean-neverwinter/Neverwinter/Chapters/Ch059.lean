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
