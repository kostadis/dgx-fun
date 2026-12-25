namespace NeverwinterV2

/-- Closed set of tracked characters for the Phandalin Neverwinter arc (Ch 50–59). -/
inductive Actor
  | soma | vukradin | valphine | brewbarry | boney | sridar | lyra
  | lordNeverember | aldus | ilsbethMarrow | lordCassian | ladyElara | theFactor
  | cullenSharpe | aurelanVance | perrinAlagondar | margasterNotary
  | brotherAldric | ostrenVayle
  | lim | bellows | zeleen | petra | denvar | rsolk | harperSeat | lorniel
  | bimble | riftWeaverPrime | deadDrow | tamsin | vagdruOneEar | aletra
  deriving DecidableEq, Repr

/-- Closed set of Neverwinter venues & districts (Ch 50–59). -/
inductive Loc
  | protectorsEnclave
  | moonstoneMask
  | countingHouse
  | margasterLogistics
  | spireOfTheMorninglord
  | commonChord
  | boardLaidBare
  | bluelakeDistrict
  | houseOfAThousandFaces
  | neverwinterSewers
  | bimblesHideout
  | neverembersEstate
  | cassiansManor
  | neverwinterCommission
  | fallenTower
  | neverwinterDocks
  deriving DecidableEq, Repr

/-- Unique, conserved items tracked for custody across Ch 50–59. -/
inductive Item
  | meliamneStatue
  | letterOfCredit
  | alagondarGenealogy
  | harperPin
  | ninthCrate
  | model1486Manual
  | model1489Manual
  | planarManifold
  | mayoralDecree
  | brassParcelStamp
  | tamsinsSatchel
  deriving DecidableEq, Repr

/-- Discrete secrets tracked for epistemic propagation across Ch 50–59. -/
inductive Secret
  | margasterShippingMonopoly
  | alagondarHeirClaim
  | limSmugglingNetwork
  | ninthCrateInSewers
  | riftWeaversInSewers
  | bimbleOperatedManifold
  | bimbleShelteredAtSpire
  | deadDrowIntel
  | vukradinAppointedMayor
  | aletraRunsFallenTowerLab
  | tamsinCourierNetwork
  deriving DecidableEq, Repr

/-- Static physical origin of each secret: direct discovery (`discoverAtLoc`) is ONLY
    permitted at the secret's canonical venue, closing v1's unconstrained `witnessSecret` loophole. -/
def secretOrigin : Secret → Option Loc
  | .margasterShippingMonopoly => some .margasterLogistics
  | .alagondarHeirClaim        => some .countingHouse
  | .limSmugglingNetwork       => some .boardLaidBare
  | .ninthCrateInSewers        => some .neverwinterSewers
  | .riftWeaversInSewers       => some .neverwinterSewers
  | .bimbleOperatedManifold    => some .bimblesHideout
  | .bimbleShelteredAtSpire    => some .spireOfTheMorninglord
  | .deadDrowIntel             => none  -- MUST come via speakWithDead or reveal
  | .vukradinAppointedMayor    => some .neverembersEstate
  | .aletraRunsFallenTowerLab  => some .fallenTower
  | .tamsinCourierNetwork      => some .fallenTower

inductive LifeState
  | alive
  | captured (by_ : Actor)
  | sheltered (by_ : Actor)
  | dead
  deriving DecidableEq, Repr

/-- Closed event vocabulary (v2: no unconstrained `witnessSecret`). -/
inductive Event
  | travel        (who : Actor) (dest : Loc)
  | capture       (captor target : Actor)
  | free          (rescuer target : Actor)
  | shelter       (protector guest : Actor)
  | kill          (killer target : Actor)
  | takeItem      (who : Actor) (item : Item)
  | transferItem  (from_ to_ : Actor) (item : Item)
  | reveal        (speaker listener : Actor) (secret : Secret)
  | speakWithDead (caster corpse : Actor) (secret : Secret)
  | discoverAtLoc (who : Actor) (secret : Secret)
  deriving DecidableEq, Repr

structure CitedEvent where
  chapter : Nat
  scene   : String
  event   : Event
  deriving DecidableEq, Repr

end NeverwinterV2
