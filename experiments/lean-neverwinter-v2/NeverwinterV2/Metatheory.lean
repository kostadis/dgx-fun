import NeverwinterV2.Rules

namespace NeverwinterV2

/-!
# Rule-Engine Metatheory (Universally Quantified Safety Invariants)

Unlike a Python/SQLite state machine—which can only test one concrete trace at a time—
Lean 4 proves universally quantified safety theorems over *every* possible state `st`
and *every* arbitrary event trace `es : List CitedEvent`.
-/

/-- Helper lemma: updating `k` in `setAssoc` does not alter lookups for any distinct key `a ≠ k`. -/
theorem getAssoc_setAssoc_ne [BEq α] [LawfulBEq α]
    (xs : List (α × β)) (k a : α) (v d : β) (h : a ≠ k) :
    getAssoc (setAssoc xs k v) a d = getAssoc xs a d := by
  induction xs with
  | nil =>
      simp [setAssoc, getAssoc, beq_iff_eq, Ne.symm h]
  | cons hd tl ih =>
      rcases hd with ⟨k', v'⟩
      by_cases hk : k' == k
      · have hkeq : k' = k := eq_of_beq hk
        subst hkeq
        simp [setAssoc, getAssoc, beq_iff_eq, Ne.symm h]
      · simp [setAssoc, hk, getAssoc]
        by_cases ha : k' == a
        · simp [ha]
        · simp [ha, ih]

/-- Helper lemma: updating `k` in `setAssoc` returns `v` when looking up `k`. -/
theorem getAssoc_setAssoc_eq [BEq α] [LawfulBEq α]
    (xs : List (α × β)) (k : α) (v d : β) :
    getAssoc (setAssoc xs k v) k d = v := by
  induction xs with
  | nil =>
      simp [setAssoc, getAssoc]
  | cons hd tl ih =>
      rcases hd with ⟨k', v'⟩
      by_cases hk : k' == k
      · simp [setAssoc, hk, getAssoc]
      · simp [setAssoc, hk, getAssoc, ih]

/-- Metatheorem 1 (Single-Step Irreversibility of Death):
    For EVERY world state `st`, EVERY event `ce`, and EVERY actor `a`,
    no legal transition in `step` can ever revive a dead actor. -/
theorem dead_is_irreversible_step (st st' : WorldState) (ce : CitedEvent) (a : Actor)
    (hstep : step st ce = .ok st') (hdead : st.life a = .dead) :
    st'.life a = .dead := by
  cases hev : ce.event with
  | travel who dest =>
      simp only [step, hev] at hstep
      by_cases ha : a = who
      · subst ha
        simp [hdead] at hstep
      · cases hl : st.life who <;> simp [hl] at hstep
        · subst hstep
          simpa [WorldState.life, getAssoc_setAssoc_ne st.lifeMap who a .alive .alive ha] using hdead
        · subst hstep
          simpa [WorldState.life, getAssoc_setAssoc_ne st.lifeMap who a .alive .alive ha] using hdead
  | capture captor target =>
      simp only [step, hev] at hstep
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      subst hstep
      have hne : a ≠ target := by
        intro h; subst h; simp [hdead, isDead] at *
      simpa [WorldState.life, getAssoc_setAssoc_ne st.lifeMap target a (.captured captor) .alive hne] using hdead
  | free rescuer target =>
      simp only [step, hev] at hstep
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      subst hstep
      have hne : a ≠ target := by
        intro h; subst h; simp [hdead, isDead] at *
      simpa [WorldState.life, getAssoc_setAssoc_ne st.lifeMap target a .alive .alive hne] using hdead
  | shelter protector guest =>
      simp only [step, hev] at hstep
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      subst hstep
      have hne : a ≠ guest := by
        intro h; subst h; simp [hdead, isDead] at *
      simpa [WorldState.life, getAssoc_setAssoc_ne st.lifeMap guest a (.sheltered protector) .alive hne] using hdead
  | kill killer target =>
      simp only [step, hev] at hstep
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      split at hstep <;> simp_all
      subst hstep
      by_cases ha : a = target
      · subst ha
        simp [WorldState.life, getAssoc_setAssoc_eq]
      · simpa [WorldState.life, getAssoc_setAssoc_ne st.lifeMap target a .dead .alive ha] using hdead
  | takeItem who item =>
      simp only [step, hev] at hstep
      split at hstep
      · cases hstep
      · split at hstep
        · split at hstep
          · cases hstep; exact hdead
          · cases hstep
        · cases hstep; exact hdead
  | transferItem from_ to_ item =>
      simp only [step, hev] at hstep
      split at hstep
      · cases hstep
      · split at hstep
        · cases hstep
        · split at hstep
          · cases hstep
          · split at hstep
            · cases hstep
            · cases hstep; exact hdead
  | reveal speaker listener secret =>
      simp only [step, hev] at hstep
      split at hstep
      · cases hstep
      · split at hstep
        · cases hstep
        · split at hstep
          · cases hstep
          · split at hstep
            · cases hstep
            · cases hstep; exact hdead
  | speakWithDead caster corpse secret =>
      simp only [step, hev] at hstep
      split at hstep
      · cases hstep
      · split at hstep
        · cases hstep
        · split at hstep
          · cases hstep
          · split at hstep
            · cases hstep
            · cases hstep; exact hdead
  | discoverAtLoc who secret =>
      simp only [step, hev] at hstep
      split at hstep
      · cases hstep
      · split at hstep
        · split at hstep
          · cases hstep; exact hdead
          · cases hstep
        · cases hstep

/-- Metatheorem 2 (Arbitrary-Length History Irreversibility of Death):
    By induction over ANY event trace `es : List CitedEvent`, once an actor is dead,
    they remain dead at the end of any valid campaign history. -/
theorem dead_is_irreversible_history (st st' : WorldState) (es : List CitedEvent) (a : Actor)
    (hrun : runHistory st es = .ok st') (hdead : st.life a = .dead) :
    st'.life a = .dead := by
  induction es generalizing st with
  | nil =>
      simp [runHistory, List.foldlM, pure, Except.pure] at hrun
      subst hrun
      exact hdead
  | cons ce rest ih =>
      simp only [runHistory, List.foldlM] at hrun
      cases hstep : step st ce with
      | error v => simp [hstep, bind, Except.bind] at hrun
      | ok st1 =>
          simp [hstep, bind, Except.bind] at hrun
          exact ih st1 hrun (dead_is_irreversible_step st st1 ce a hstep hdead)

/-- Metatheorem 3 (Epistemic Soundness of `reveal`):
    No valid `reveal` transition can ever succeed when the speaker lacks the secret. -/
theorem reveal_requires_speaker_knowledge (st : WorldState) (ce : CitedEvent)
    (sp li : Actor) (s : Secret)
    (hev : ce.event = .reveal sp li s) (hunk : st.knows sp s = false) :
    (step st ce).isOk = false := by
  simp only [step, hev, hunk, Bool.not_false]
  repeat (first | rfl | (split <;> try rfl))

/-- Metatheorem 4 (Custody Soundness of `transferItem`):
    No valid `transferItem` transition can ever succeed unless `from_` currently holds `item`. -/
theorem transfer_requires_custody (st : WorldState) (ce : CitedEvent)
    (from_ to_ : Actor) (item : Item)
    (hev : ce.event = .transferItem from_ to_ item) (hnot : st.holder item ≠ some from_) :
    (step st ce).isOk = false := by
  have hne : (st.holder item != some from_) = true := by
    simp [bne_iff_ne, hnot]
  simp only [step, hev, hne]
  repeat (first | rfl | (split <;> try rfl))

/-- Metatheorem 5 (Location-Locked Discovery Soundness):
    No actor can ever obtain `.deadDrowIntel` via `discoverAtLoc` (it has `secretOrigin = none`,
    forcing causal provenance via `speakWithDead` or `reveal`). -/
theorem deadDrowIntel_never_discovered_at_loc (st : WorldState) (ce : CitedEvent) (who : Actor)
    (hev : ce.event = .discoverAtLoc who .deadDrowIntel) :
    (step st ce).isOk = false := by
  simp only [step, hev, secretOrigin]
  split <;> rfl

end NeverwinterV2
