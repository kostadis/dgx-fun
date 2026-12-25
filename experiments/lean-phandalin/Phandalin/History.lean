import Phandalin.Rules
import Phandalin.Chapters.Ch016
import Phandalin.Chapters.Ch017_018
import Phandalin.Chapters.Ch019
import Phandalin.Chapters.Ch020

namespace Phandalin

def allEvents : List CitedEvent :=
  ch016 ++ ch017_018 ++ ch019 ++ ch020

def finalResult : Except Violation WorldState :=
  runHistory initialWorld allEvents

/-- Main consistency gate: Lean's kernel verifies every transition across Ch 16–20. -/
theorem phandalin_16_to_20_consistent : finalResult.isOk = true := by
  decide

/-- Post-condition checks proved directly from the verified state after Ch 20. -/
theorem locutus_is_dead_after_ch20 :
    (finalResult.map (·.life .locutus)) = .ok .dead := rfl

theorem vukradin_does_not_know_temple_blood_money :
    (finalResult.map (fun st => st.knows .vukradin .templeFundedByKaellaBloodMoney)) = .ok false := rfl

theorem adabra_does_not_know_treant_was_felled :
    (finalResult.map (fun st => st.knows .adabra .treantWasFelled)) = .ok false := rfl

theorem party_at_falcons_lodge_after_ch20 :
    (finalResult.map (fun st => (st.loc .soma, st.loc .vukradin, st.loc .valphine, st.loc .brewbarry)))
      = .ok (.falconsLodge, .falconsLodge, .falconsLodge, .falconsLodge) := rfl

theorem corbin_is_not_at_falcons_lodge_after_ch20 :
    (finalResult.map (·.loc .corbin)) = .ok .phandalinOutskirts := rfl

theorem vukradin_holds_barthens_letter_after_ch20 :
    (finalResult.map (·.holder .barthensLetter)) = .ok (some .vukradin) := rfl

end Phandalin
