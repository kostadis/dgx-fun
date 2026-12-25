import Neverwinter.Schema

namespace Neverwinter

def ch050 : List CitedEvent := [
  -- 050.02: Party travels from Protector's Enclave to the Moonstone Mask
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .soma .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .vukradin .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .valphine .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .brewbarry .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .boney .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .sridar .moonstoneMask },
  { chapter := 50, scene := "050.02 Heading to the Moonstone Mask",
    event := .travel .lyra .moonstoneMask },
  -- 050.04: Vukradin returns the Meliamne statue to Lord Cassian
  { chapter := 50, scene := "050.04 Meeting Lord Cassian",
    event := .transferItem .vukradin .lordCassian .meliamneStatue },
  -- 050.06: Cullen Sharpe arrives from the Counting House
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .travel .cullenSharpe .moonstoneMask },
  -- 050.06: Cullen pitches Margaster's distribution monopoly to the party and Cassian
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .soma .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .vukradin .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .valphine .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .brewbarry .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .sridar .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .lyra .margasterShippingMonopoly },
  { chapter := 50, scene := "050.06 The Margaster Shakedown",
    event := .reveal .cullenSharpe .lordCassian .margasterShippingMonopoly },
  -- 050.07: Aldus arrives from Neverember's Estate with a formal summons
  { chapter := 50, scene := "050.07 A Summons from the Lord Protector",
    event := .travel .aldus .moonstoneMask }
]

end Neverwinter
