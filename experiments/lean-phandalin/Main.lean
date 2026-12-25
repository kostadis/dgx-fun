import Phandalin.History

open Phandalin

def main : IO Unit := do
  match finalResult with
  | .error v =>
      IO.eprintln s!"CONSISTENCY VIOLATION: {repr v}"
      IO.Process.exit 1
  | .ok st =>
      IO.println s!"Phandalin Ch 16–20 verified ({allEvents.length} cited events, 0 violations)."
      IO.println ""
      IO.println "Key post-Ch20 state:"
      IO.println s!"  Locutus life:   {repr (st.life .locutus)}"
      IO.println s!"  Borg life:      {repr (st.life .borg)}"
      IO.println s!"  Skippy life:    {repr (st.life .skippy)} @ {repr (st.loc .skippy)}"
      IO.println s!"  Big Al life:    {repr (st.life .bigAl)} @ {repr (st.loc .bigAl)}"
      IO.println s!"  Party loc:      {repr (st.loc .vukradin)}"
      IO.println s!"  Corbin loc:     {repr (st.loc .corbin)}"
      IO.println s!"  Barthen letter: {repr (st.holder .barthensLetter)}"
      IO.println s!"  Vukradin knows temple blood money: {st.knows .vukradin .templeFundedByKaellaBloodMoney}"
      IO.println s!"  Adabra knows treant was felled:    {st.knows .adabra .treantWasFelled}"
