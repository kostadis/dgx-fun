import Phandalin.Schema

namespace Phandalin

/-- Chapter 16: Confronting Adabra and learning of the Interventionists.
    Note: Soma & Vukradin intentionally tell Adabra the treant is "in stable condition"
    (016.02), so `.treantWasFelled` is NOT revealed to `.adabra`. -/
def ch016 : List CitedEvent := [
  -- 016.13: Party & Corbin depart Phandalin along the Triboar Trail toward Butterskull Ranch.
  ⟨16, "016.13", .travel .soma .triboarTrail⟩,
  ⟨16, "016.13", .travel .vukradin .triboarTrail⟩,
  ⟨16, "016.13", .travel .valphine .triboarTrail⟩,
  ⟨16, "016.13", .travel .brewbarry .triboarTrail⟩,
  ⟨16, "016.13", .travel .corbin .triboarTrail⟩
]

end Phandalin
