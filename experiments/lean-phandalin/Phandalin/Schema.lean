namespace Phandalin

/-- Closed set of tracked characters for Phandalin Chapters 16–20.
    Frozen & human-owned: an LLM proposing a new chapter cannot invent
    alias constructors or split an entity into two names. -/
inductive Actor
  | soma | vukradin | valphine | brewbarry | corbin
  | adabra | lyra | harbin | serKaelen | barthen | toblen
  | bigAl | petunia | skippy | borg | locutus | sisterKaella | theCarver | jenna
  | brin | giles | corwin | falcon | sridar
  deriving DecidableEq, Repr

/-- Closed set of locations relevant to Chapters 16–20. -/
inductive Loc
  | phandalin
  | phandalinOutskirts
  | triboarTrail
  | conyberry
  | butterskullRanch
  | falconsLodge
  deriving DecidableEq, Repr

/-- Unique, conserved items/assets tracked for custody. -/
inductive Item
  | borgsHead
  | kaellaBloodMoney
  | supplyCrates
  | barthensLetter
  | vincentTheOx
  deriving DecidableEq, Repr

/-- Crisp, discrete secrets whose propagation is tracked epistemically. -/
inductive Secret
  | treantWasFelled
  | kaellaIsCarverSpymaster
  | butterskullIsCarverAmbush
  | carverUsesTelepathy
  | kaellaOfferedDeal
  | templeFundedByKaellaBloodMoney
  deriving DecidableEq, Repr

inductive LifeState
  | alive
  | captured (by_ : Actor)
  | dead
  deriving DecidableEq, Repr

/-- Closed event vocabulary. Every transition in a chapter ledger must use
    one of these constructors; no free-form predicates are allowed. -/
inductive Event
  | travel (who : Actor) (dest : Loc)
  | capture (captor target : Actor)
  | free (rescuer target : Actor)
  | kill (killer target : Actor)
  | takeItem (who : Actor) (item : Item)
  | transferItem (from_ to_ : Actor) (item : Item)
  | reveal (speaker listener : Actor) (secret : Secret)
  | witnessSecret (who : Actor) (secret : Secret)
  deriving DecidableEq, Repr

structure CitedEvent where
  chapter : Nat
  scene   : String
  event   : Event
  deriving DecidableEq, Repr

end Phandalin
