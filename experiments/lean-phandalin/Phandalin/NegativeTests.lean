import Phandalin.History

namespace Phandalin

/-! Negative tests: prove that realistic continuity bugs in a hypothetical Chapter 21
    are deterministically rejected by Lean's kernel with exact violation diagnostics. -/

/-- Bug 1: Dead NPC (Locutus, killed in 019.09) travels or acts in Chapter 21. -/
theorem rejects_dead_locutus_acting :
    (runHistory initialWorld (allEvents ++ [⟨21, "021.01", .travel .locutus .falconsLodge⟩])).toOption.isNone = true
    ∧ (match runHistory initialWorld (allEvents ++ [⟨21, "021.01", .travel .locutus .falconsLodge⟩]) with
       | .error (.deadCannotAct .locutus "021.01") => true
       | _ => false) = true := by
  decide

/-- Bug 2: Split-party violation — Corbin (still at phandalinOutskirts) speaks to Falcon at Falcon's Lodge. -/
theorem rejects_corbin_not_colocated_with_falcon :
    (match runHistory initialWorld (allEvents ++ [⟨21, "021.02", .reveal .corbin .falcon .kaellaIsCarverSpymaster⟩]) with
     | .error (.notCoLocated .corbin .falcon "021.02") => true
     | _ => false) = true := by
  decide

/-- Bug 3: Epistemic leak — Vukradin tells Falcon that Kaella's blood money funded the temple,
    even though Harbin lied to him in 020.02 and nobody told him! -/
theorem rejects_vukradin_epistemic_leak :
    (match runHistory initialWorld (allEvents ++ [⟨21, "021.03", .reveal .vukradin .falcon .templeFundedByKaellaBloodMoney⟩]) with
     | .error (.speakerDoesNotKnow .vukradin .templeFundedByKaellaBloodMoney "021.03") => true
     | _ => false) = true := by
  decide

/-- Bug 4: Item conservation — Barthen tries to hand his letter to Harbin after already giving it to Vukradin. -/
theorem rejects_double_transfer_of_barthens_letter :
    (match runHistory initialWorld (allEvents ++ [⟨21, "021.04", .transferItem .barthen .harbin .barthensLetter⟩]) with
     | .error (.doesNotHoldItem .barthen .barthensLetter "021.04") => true
     | _ => false) = true := by
  decide

end Phandalin
