import Neverwinter.Schema

namespace Neverwinter

def ch055 : List CitedEvent := [
  -- 055.02: Harper Seat's pre-existing intelligence, confirmed during the meeting
  --   (she runs Lim, fights Margaster's routes, sent agents after the ninth crate,
  --    and knows the Manifold mechanic disappeared)
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .margasterShippingMonopoly },
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .limSmugglingNetwork },
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .ninthCrateInSewers },
  { chapter := 55, scene := "055.02 Harper meeting — Seat's standing intel"
    event := .witnessSecret .harperSeat .bimbleOperatedManifold },
  -- 055.02: Harper Seat reveals the Manifold mechanic's role and disappearance
  --   (party did NOT previously know bimbleOperatedManifold; Seat confirms it)
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .soma .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .vukradin .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .valphine .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .brewbarry .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .boney .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .sridar .bimbleOperatedManifold },
  { chapter := 55, scene := "055.02 Harper meeting — manifold mechanic revealed"
    event := .reveal .harperSeat .lyra .bimbleOperatedManifold },
  -- 055.04: Party descends to the sewers to clear rift weavers
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .soma .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .vukradin .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .valphine .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .brewbarry .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .boney .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .sridar .neverwinterSewers },
  { chapter := 55, scene := "055.04 Bargain in the Sewers"
    event := .travel .lyra .neverwinterSewers }
]

end Neverwinter
