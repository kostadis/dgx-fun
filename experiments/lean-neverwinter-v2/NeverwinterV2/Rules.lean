import NeverwinterV2.Schema

namespace NeverwinterV2

def setAssoc [BEq α] (xs : List (α × β)) (k : α) (v : β) : List (α × β) :=
  match xs with
  | [] => [(k, v)]
  | (k', v') :: rest =>
      if k' == k then (k, v) :: rest
      else (k', v') :: setAssoc rest k v

def getAssoc [BEq α] (xs : List (α × β)) (k : α) (default : β) : β :=
  match xs with
  | [] => default
  | (k', v') :: rest => if k' == k then v' else getAssoc rest k default

def findAssoc [BEq α] (xs : List (α × β)) (k : α) : Option β :=
  match xs with
  | [] => none
  | (k', v') :: rest => if k' == k then some v' else findAssoc rest k

def addPair [BEq α] [BEq β] (xs : List (α × β)) (a : α) (b : β) : List (α × β) :=
  if xs.any (fun p => p.1 == a && p.2 == b) then xs else (a, b) :: xs

def hasPair [BEq α] [BEq β] (xs : List (α × β)) (a : α) (b : β) : Bool :=
  xs.any (fun p => p.1 == a && p.2 == b)

structure WorldState where
  lifeMap   : List (Actor × LifeState)
  locMap    : List (Actor × Loc)
  holderMap : List (Item × Actor)
  knowsList : List (Actor × Secret)
  deriving DecidableEq, Repr

def WorldState.life (st : WorldState) (a : Actor) : LifeState :=
  getAssoc st.lifeMap a .alive

def WorldState.loc (st : WorldState) (a : Actor) : Loc :=
  getAssoc st.locMap a .protectorsEnclave

def WorldState.holder (st : WorldState) (i : Item) : Option Actor :=
  findAssoc st.holderMap i

def WorldState.knows (st : WorldState) (a : Actor) (s : Secret) : Bool :=
  hasPair st.knowsList a s

inductive Violation
  | deadCannotAct           (who : Actor) (scene : String)
  | alreadyDead             (target : Actor) (scene : String)
  | notDeadForSpeakWithDead (corpse : Actor) (scene : String)
  | capturedCannotTravel    (who : Actor) (scene : String)
  | notCoLocated            (a b : Actor) (scene : String)
  | doesNotHoldItem         (who : Actor) (item : Item) (scene : String)
  | itemAlreadyHeld         (item : Item) (holder : Actor) (scene : String)
  | speakerDoesNotKnow      (speaker : Actor) (secret : Secret) (scene : String)
  | secretNotAtLocation     (who : Actor) (secret : Secret) (where_ : Loc) (scene : String)
  deriving DecidableEq, Repr

def isDead (l : LifeState) : Bool :=
  match l with
  | .dead => true
  | _     => false

def step (st : WorldState) (ce : CitedEvent) : Except Violation WorldState :=
  match ce.event with
  | .travel who dest =>
      match st.life who with
      | .dead       => .error (.deadCannotAct who ce.scene)
      | .captured _ => .error (.capturedCannotTravel who ce.scene)
      | .alive | .sheltered _ =>
          .ok { st with
                locMap  := setAssoc st.locMap who dest
                lifeMap := setAssoc st.lifeMap who .alive }

  | .capture captor target =>
      if isDead (st.life captor) then
        .error (.deadCannotAct captor ce.scene)
      else if isDead (st.life target) then
        .error (.alreadyDead target ce.scene)
      else if st.loc captor != st.loc target then
        .error (.notCoLocated captor target ce.scene)
      else
        .ok { st with lifeMap := setAssoc st.lifeMap target (.captured captor) }

  | .free rescuer target =>
      if isDead (st.life rescuer) then
        .error (.deadCannotAct rescuer ce.scene)
      else if isDead (st.life target) then
        .error (.alreadyDead target ce.scene)
      else if st.loc rescuer != st.loc target then
        .error (.notCoLocated rescuer target ce.scene)
      else
        .ok { st with lifeMap := setAssoc st.lifeMap target .alive }

  | .shelter protector guest =>
      if isDead (st.life protector) then
        .error (.deadCannotAct protector ce.scene)
      else if isDead (st.life guest) then
        .error (.deadCannotAct guest ce.scene)
      else if st.loc protector != st.loc guest then
        .error (.notCoLocated protector guest ce.scene)
      else
        .ok { st with lifeMap := setAssoc st.lifeMap guest (.sheltered protector) }

  | .kill killer target =>
      if isDead (st.life killer) then
        .error (.deadCannotAct killer ce.scene)
      else if isDead (st.life target) then
        .error (.alreadyDead target ce.scene)
      else if st.loc killer != st.loc target then
        .error (.notCoLocated killer target ce.scene)
      else
        .ok { st with lifeMap := setAssoc st.lifeMap target .dead }

  | .takeItem who item =>
      if isDead (st.life who) then
        .error (.deadCannotAct who ce.scene)
      else
        match st.holder item with
        | some h =>
            if h == who then .ok st
            else .error (.itemAlreadyHeld item h ce.scene)
        | none =>
            .ok { st with holderMap := setAssoc st.holderMap item who }

  | .transferItem from_ to_ item =>
      if isDead (st.life from_) then
        .error (.deadCannotAct from_ ce.scene)
      else if isDead (st.life to_) then
        .error (.deadCannotAct to_ ce.scene)
      else if st.loc from_ != st.loc to_ then
        .error (.notCoLocated from_ to_ ce.scene)
      else if st.holder item != some from_ then
        .error (.doesNotHoldItem from_ item ce.scene)
      else
        .ok { st with holderMap := setAssoc st.holderMap item to_ }

  | .reveal speaker listener secret =>
      if isDead (st.life speaker) then
        .error (.deadCannotAct speaker ce.scene)
      else if isDead (st.life listener) then
        .error (.deadCannotAct listener ce.scene)
      else if st.loc speaker != st.loc listener then
        .error (.notCoLocated speaker listener ce.scene)
      else if !st.knows speaker secret then
        .error (.speakerDoesNotKnow speaker secret ce.scene)
      else
        .ok { st with knowsList := addPair st.knowsList listener secret }

  | .speakWithDead caster corpse secret =>
      if isDead (st.life caster) then
        .error (.deadCannotAct caster ce.scene)
      else if !isDead (st.life corpse) then
        .error (.notDeadForSpeakWithDead corpse ce.scene)
      else if st.loc caster != st.loc corpse then
        .error (.notCoLocated caster corpse ce.scene)
      else if !st.knows corpse secret then
        .error (.speakerDoesNotKnow corpse secret ce.scene)
      else
        .ok { st with knowsList := addPair st.knowsList caster secret }

  | .discoverAtLoc who secret =>
      if isDead (st.life who) then
        .error (.deadCannotAct who ce.scene)
      else
        match secretOrigin secret with
        | some origin =>
            if st.loc who == origin then
              .ok { st with knowsList := addPair st.knowsList who secret }
            else
              .error (.secretNotAtLocation who secret (st.loc who) ce.scene)
        | none =>
            .error (.secretNotAtLocation who secret (st.loc who) ce.scene)

def runHistory (init : WorldState) (es : List CitedEvent) : Except Violation WorldState :=
  es.foldlM step init

/-- Diagnostic runner: collects ALL violations in a chapter instead of short-circuiting on the first. -/
def collectViolations (init : WorldState) (es : List CitedEvent) : List Violation × WorldState :=
  es.foldl (fun (vs, st) ce =>
    match step st ce with
    | .ok st'   => (vs, st')
    | .error v  => (vs ++ [v], st)
  ) ([], init)

/-- Mid-arc verified snapshot (post-Ch 57 Neverwinter state) used as baseline for the 30-case benchmark. -/
def postCh57World : WorldState :=
  { lifeMap := [
      (.deadDrow, .dead),
      (.riftWeaverPrime, .dead),
      (.bimble, .sheltered .brotherAldric)
    ]
    locMap := [
      (.soma, .neverembersEstate),
      (.vukradin, .neverembersEstate),
      (.valphine, .neverembersEstate),
      (.brewbarry, .neverembersEstate),
      (.boney, .neverembersEstate),
      (.lordNeverember, .neverembersEstate),
      (.aldus, .neverembersEstate),
      (.ilsbethMarrow, .spireOfTheMorninglord),
      (.brotherAldric, .spireOfTheMorninglord),
      (.bimble, .spireOfTheMorninglord),
      (.ostrenVayle, .spireOfTheMorninglord),
      (.lordCassian, .cassiansManor),
      (.ladyElara, .moonstoneMask),
      (.cullenSharpe, .countingHouse),
      (.aurelanVance, .countingHouse),
      (.margasterNotary, .margasterLogistics),
      (.zeleen, .commonChord),
      (.petra, .commonChord),
      (.lorniel, .commonChord),
      (.lim, .boardLaidBare),
      (.bellows, .boardLaidBare),
      (.denvar, .bluelakeDistrict),
      (.rsolk, .neverwinterSewers),
      (.harperSeat, .houseOfAThousandFaces),
      (.deadDrow, .neverwinterSewers),
      (.riftWeaverPrime, .neverwinterSewers),
      (.theFactor, .neverwinterCommission),
      (.aletra, .fallenTower),
      (.tamsin, .fallenTower),
      (.vagdruOneEar, .fallenTower)
    ]
    holderMap := [
      (.meliamneStatue, .lordCassian),
      (.letterOfCredit, .vukradin),
      (.alagondarGenealogy, .perrinAlagondar),
      (.harperPin, .vukradin),
      (.model1486Manual, .bimble),
      (.planarManifold, .bimble),
      (.mayoralDecree, .vukradin),
      (.model1489Manual, .aletra),
      (.brassParcelStamp, .aletra),
      (.tamsinsSatchel, .tamsin)
    ]
    knowsList := [
      (.vukradin, .margasterShippingMonopoly),
      (.valphine, .margasterShippingMonopoly),
      (.soma, .margasterShippingMonopoly),
      (.lordNeverember, .margasterShippingMonopoly),
      (.vukradin, .bimbleOperatedManifold),
      (.valphine, .bimbleOperatedManifold),
      (.valphine, .deadDrowIntel),
      (.vukradin, .deadDrowIntel),
      (.brotherAldric, .deadDrowIntel),
      (.brotherAldric, .bimbleShelteredAtSpire),
      (.vukradin, .bimbleShelteredAtSpire),
      (.valphine, .bimbleShelteredAtSpire),
      (.soma, .bimbleShelteredAtSpire),
      (.vukradin, .vukradinAppointedMayor),
      (.lordNeverember, .vukradinAppointedMayor),
      (.deadDrow, .deadDrowIntel),
      (.aletra, .aletraRunsFallenTowerLab),
      (.tamsin, .aletraRunsFallenTowerLab),
      (.tamsin, .tamsinCourierNetwork)
    ] }

end NeverwinterV2
