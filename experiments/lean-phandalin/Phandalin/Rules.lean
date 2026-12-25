import Phandalin.Schema

namespace Phandalin

structure WorldState where
  life   : Actor → LifeState
  loc    : Actor → Loc
  holder : Item → Option Actor
  knows  : Actor → Secret → Bool

inductive Violation
  | deadCannotAct (who : Actor) (scene : String)
  | alreadyDead (target : Actor) (scene : String)
  | capturedCannotTravel (who : Actor) (scene : String)
  | notCoLocated (a b : Actor) (scene : String)
  | doesNotHoldItem (who : Actor) (item : Item) (scene : String)
  | itemAlreadyHeld (item : Item) (holder : Actor) (scene : String)
  | speakerDoesNotKnow (speaker : Actor) (secret : Secret) (scene : String)
  deriving DecidableEq, Repr

def step (st : WorldState) (ce : CitedEvent) : Except Violation WorldState :=
  match ce.event with
  | .travel who dest =>
      match st.life who with
      | .dead       => .error (.deadCannotAct who ce.scene)
      | .captured _ => .error (.capturedCannotTravel who ce.scene)
      | .alive      => .ok { st with loc := fun a => if a == who then dest else st.loc a }

  | .capture captor target =>
      if st.life captor == .dead then
        .error (.deadCannotAct captor ce.scene)
      else if st.life target == .dead then
        .error (.alreadyDead target ce.scene)
      else if st.loc captor != st.loc target then
        .error (.notCoLocated captor target ce.scene)
      else
        .ok { st with life := fun a => if a == target then .captured captor else st.life a }

  | .free rescuer target =>
      if st.life rescuer == .dead then
        .error (.deadCannotAct rescuer ce.scene)
      else if st.life target == .dead then
        .error (.alreadyDead target ce.scene)
      else if st.loc rescuer != st.loc target then
        .error (.notCoLocated rescuer target ce.scene)
      else
        .ok { st with life := fun a => if a == target then .alive else st.life a }

  | .kill killer target =>
      if st.life killer == .dead then
        .error (.deadCannotAct killer ce.scene)
      else if st.life target == .dead then
        .error (.alreadyDead target ce.scene)
      else if st.loc killer != st.loc target then
        .error (.notCoLocated killer target ce.scene)
      else
        .ok { st with life := fun a => if a == target then .dead else st.life a }

  | .takeItem who item =>
      if st.life who == .dead then
        .error (.deadCannotAct who ce.scene)
      else
        match st.holder item with
        | some h =>
            if h == who then .ok st
            else .error (.itemAlreadyHeld item h ce.scene)
        | none =>
            .ok { st with holder := fun i => if i == item then some who else st.holder i }

  | .transferItem from_ to_ item =>
      if st.life from_ == .dead then
        .error (.deadCannotAct from_ ce.scene)
      else if st.life to_ == .dead then
        .error (.deadCannotAct to_ ce.scene)
      else if st.loc from_ != st.loc to_ then
        .error (.notCoLocated from_ to_ ce.scene)
      else if st.holder item != some from_ then
        .error (.doesNotHoldItem from_ item ce.scene)
      else
        .ok { st with holder := fun i => if i == item then some to_ else st.holder i }

  | .reveal speaker listener secret =>
      if st.life speaker == .dead then
        .error (.deadCannotAct speaker ce.scene)
      else if st.life listener == .dead then
        .error (.deadCannotAct listener ce.scene)
      else if st.loc speaker != st.loc listener then
        .error (.notCoLocated speaker listener ce.scene)
      else if !st.knows speaker secret then
        .error (.speakerDoesNotKnow speaker secret ce.scene)
      else
        .ok { st with knows := fun a s => if a == listener && s == secret then true else st.knows a s }

  | .witnessSecret who secret =>
      if st.life who == .dead then
        .error (.deadCannotAct who ce.scene)
      else
        .ok { st with knows := fun a s => if a == who && s == secret then true else st.knows a s }

def runHistory (init : WorldState) (es : List CitedEvent) : Except Violation WorldState :=
  es.foldlM step init

/-- Baseline world state entering Chapter 16 (start of Tarsakh 1495). -/
def initialWorld : WorldState :=
  { life := fun
      | .bigAl => .captured .borg
      | _      => .alive
    loc := fun
      | .skippy  => .conyberry
      | .bigAl   => .butterskullRanch
      | .petunia => .butterskullRanch
      | .borg    => .butterskullRanch
      | .corwin  => .falconsLodge
      | .falcon  => .falconsLodge
      | .sridar  => .falconsLodge
      | .locutus => .phandalinOutskirts
      | _        => .phandalin
    holder := fun
      | .kaellaBloodMoney => some .sisterKaella
      | .supplyCrates     => some .barthen
      | .barthensLetter   => some .barthen
      | .vincentTheOx     => some .barthen
      | _                 => none
    knows := fun a s =>
      match a, s with
      -- Party felled the treant prior to Ch 16; Adabra does NOT know.
      | .soma, .treantWasFelled      => true
      | .vukradin, .treantWasFelled  => true
      | .valphine, .treantWasFelled  => true
      | .brewbarry, .treantWasFelled => true
      | .lyra, .treantWasFelled      => true
      -- Carver's gang knows its own ambush & spymaster.
      | .skippy, .kaellaIsCarverSpymaster    => true
      | .skippy, .butterskullIsCarverAmbush  => true
      | .borg, .kaellaIsCarverSpymaster      => true
      | .borg, .butterskullIsCarverAmbush    => true
      | .sisterKaella, .kaellaIsCarverSpymaster   => true
      | .sisterKaella, .butterskullIsCarverAmbush => true
      | .sisterKaella, .carverUsesTelepathy       => true
      | .sisterKaella, .kaellaOfferedDeal         => true
      | .theCarver, .kaellaIsCarverSpymaster      => true
      | .theCarver, .butterskullIsCarverAmbush    => true
      | .theCarver, .carverUsesTelepathy          => true
      | _, _ => false }

end Phandalin
