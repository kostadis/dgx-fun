import Phandalin.Schema

namespace Phandalin

/-- Chapter 19: Deals with Harbin and Sister Kaella, and no deal with Jenna. -/
def ch019 : List CitedEvent := [
  -- 019.09: Sister Kaella meets Valphine and Locutus at the abandoned building at the edge of town.
  ⟨19, "019.09", .travel .sisterKaella .phandalinOutskirts⟩,
  -- Valphine produces Borg's head; Sister Kaella kills Locutus on the spot.
  ⟨19, "019.09", .kill .sisterKaella .locutus⟩,
  -- 019.10: Sister Kaella reveals the Carver's telepathy, offers Valphine a deal, and hands over Locutus's 200 gp fee.
  ⟨19, "019.10", .reveal .sisterKaella .valphine .carverUsesTelepathy⟩,
  ⟨19, "019.10", .reveal .sisterKaella .valphine .kaellaOfferedDeal⟩,
  ⟨19, "019.10", .transferItem .sisterKaella .valphine .kaellaBloodMoney⟩,
  -- Valphine rejoins the party in Phandalin.
  ⟨19, "019.15", .travel .valphine .phandalin⟩
]

end Phandalin
