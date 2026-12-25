import Neverwinter.Schema

namespace Neverwinter

def ch051 : List CitedEvent := [
  -- 051.01  Party travels from the Moonstone Mask to the Counting House
  ⟨51, "051.01 party arrives at counting house", .travel .soma .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .vukradin .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .valphine .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .brewbarry .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .boney .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .sridar .countingHouse⟩,
  ⟨51, "051.01 party arrives at counting house", .travel .lyra .countingHouse⟩,

  -- 051.03  Aurelan hands Vukradin the letter of credit (Mountain's Toe dividend)
  ⟨51, "051.03 aurelan transfers letter of credit to vukradin", .transferItem .aurelanVance .vukradin .letterOfCredit⟩,

  -- 051.04  Party discusses the Margaster shipping monopoly; Boney overhears
  ⟨51, "051.04 boney learns margaster monopoly", .reveal .soma .boney .margasterShippingMonopoly⟩,

  -- 051.05  Perrin Alagondar approaches the party outside the Counting House
  ⟨51, "051.05 perrin approaches party at counting house", .travel .perrinAlagondar .countingHouse⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .soma .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .vukradin .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .valphine .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .brewbarry .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .boney .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .sridar .alagondarHeirClaim⟩,
  ⟨51, "051.05 perrin reveals alagondar heir claim", .reveal .perrinAlagondar .lyra .alagondarHeirClaim⟩,

  -- 051.05  Party shares the Margaster monopoly context with Perrin
  ⟨51, "051.05 party shares margaster monopoly with perrin", .reveal .soma .perrinAlagondar .margasterShippingMonopoly⟩,

  -- 051.06  Margaster notary already possesses knowledge of the heir claim (maintains the genealogy)
  ⟨51, "051.06 notary knows alagondar heir claim", .witnessSecret .margasterNotary .alagondarHeirClaim⟩,

  -- 051.08  Cullen Sharpe is pre-positioned at Margaster Logistics (Eastern Quay)
  ⟨51, "051.08 cullen at margaster logistics", .travel .cullenSharpe .margasterLogistics⟩,

  -- 051.08  Party and Perrin travel to Margaster Logistics
  ⟨51, "051.08 party travels to margaster logistics", .travel .soma .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .vukradin .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .valphine .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .brewbarry .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .boney .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .sridar .margasterLogistics⟩,
  ⟨51, "051.08 party travels to margaster logistics", .travel .lyra .margasterLogistics⟩,
  ⟨51, "051.08 perrin travels to margaster logistics", .travel .perrinAlagondar .margasterLogistics⟩
]

end Neverwinter
