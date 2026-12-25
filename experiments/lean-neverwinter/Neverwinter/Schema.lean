namespace Neverwinter

/-- Closed set of tracked characters for the Phandalin Neverwinter arc (Ch 50–59). -/
inductive Actor
  -- Party & companions
  | soma | vukradin | valphine | brewbarry | boney | sridar | lyra
  -- Neverwinter nobility & government
  | lordNeverember | aldus | ilsbethMarrow | lordCassian | ladyElara | theFactor
  -- Banking, trade & nobility
  | cullenSharpe | aurelanVance | perrinAlagondar | margasterNotary
  -- Clergy & temple
  | brotherAldric | ostrenVayle
  -- Common Chord, Board Laid Bare & underworld
  | lim | bellows | zeleen | petra | denvar | rsolk | harperSeat | lorniel
  -- Sewers, manifold & Fallen Tower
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

inductive LifeState
  | alive
  | captured (by_ : Actor)
  | sheltered (by_ : Actor)
  | dead
  deriving DecidableEq, Repr

/-- Closed event vocabulary (including D&D Speak with Dead and Sanctuary). -/
inductive Event
  | travel (who : Actor) (dest : Loc)
  | capture (captor target : Actor)
  | free (rescuer target : Actor)
  | shelter (protector guest : Actor)
  | kill (killer target : Actor)
  | takeItem (who : Actor) (item : Item)
  | transferItem (from_ to_ : Actor) (item : Item)
  | reveal (speaker listener : Actor) (secret : Secret)
  | speakWithDead (caster corpse : Actor) (secret : Secret)
  | witnessSecret (who : Actor) (secret : Secret)
  deriving DecidableEq, Repr

structure CitedEvent where
  chapter : Nat
  scene   : String
  event   : Event
  deriving DecidableEq, Repr

end Neverwinter
