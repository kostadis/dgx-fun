import Neverwinter.Schema

namespace Neverwinter

def ch052 : List CitedEvent := [
  -- 052.01: Party travels from Margaster Logistics to the Spire at dawn
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .soma .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .vukradin .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .valphine .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .brewbarry .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .boney .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .sridar .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .lyra .spireOfTheMorninglord },
  -- Lord Neverember attends (from neverembersEstate); Aldus accompanies (from moonstoneMask)
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .lordNeverember .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .aldus .spireOfTheMorninglord },
  -- Cullen Sharpe attends the sermon (from margasterLogistics)
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .cullenSharpe .spireOfTheMorninglord },
  -- Perrin and his witnesses arrive for the necklace handover (from margasterLogistics)
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .perrinAlagondar .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .margasterNotary .spireOfTheMorninglord },
  -- 052.05: Party travels to the Counting House to cross-check with Aurelan Vance
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .soma .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .vukradin .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .valphine .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .brewbarry .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .boney .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .sridar .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .lyra .countingHouse }
]

end Neverwinter
