import Phandalin.Schema

namespace Phandalin

/-- Chapters 17–18: The Butterskull Quest / Freeing Big Al, Petunia, and watching a ranch burn.
    (Ch 17 & 18 cover the same Conyberry -> Butterskull Ranch sequence from two sessions/POVs.) -/
def ch017_018 : List CitedEvent := [
  -- 017.03 / 018.01: Arrive in Conyberry and capture Skippy.
  ⟨17, "017.03", .travel .soma .conyberry⟩,
  ⟨17, "017.03", .travel .vukradin .conyberry⟩,
  ⟨17, "017.03", .travel .valphine .conyberry⟩,
  ⟨17, "017.03", .travel .brewbarry .conyberry⟩,
  ⟨17, "017.03", .travel .corbin .conyberry⟩,
  ⟨17, "017.03", .capture .vukradin .skippy⟩,
  -- 017.03 / 018.03: Skippy reveals Sister Kaella is the Carver's spymaster and Butterskull is an ambush.
  ⟨17, "017.03", .reveal .skippy .vukradin .kaellaIsCarverSpymaster⟩,
  ⟨17, "017.03", .reveal .skippy .soma .kaellaIsCarverSpymaster⟩,
  ⟨17, "017.03", .reveal .skippy .valphine .kaellaIsCarverSpymaster⟩,
  ⟨17, "017.03", .reveal .skippy .brewbarry .kaellaIsCarverSpymaster⟩,
  ⟨17, "017.03", .reveal .skippy .vukradin .butterskullIsCarverAmbush⟩,
  ⟨17, "017.03", .reveal .skippy .soma .butterskullIsCarverAmbush⟩,
  ⟨17, "017.03", .reveal .skippy .valphine .butterskullIsCarverAmbush⟩,
  ⟨17, "017.03", .reveal .skippy .brewbarry .butterskullIsCarverAmbush⟩,
  -- 017.04 / 018.04: Corbin stays in Conyberry guarding Skippy; the four PCs move on to Butterskull Ranch.
  ⟨17, "017.04", .travel .soma .butterskullRanch⟩,
  ⟨17, "017.04", .travel .vukradin .butterskullRanch⟩,
  ⟨17, "017.04", .travel .valphine .butterskullRanch⟩,
  ⟨17, "017.04", .travel .brewbarry .butterskullRanch⟩,
  -- 017.04 / 018.06: Vukradin slips into the cellar and frees Big Al.
  ⟨17, "017.04", .free .vukradin .bigAl⟩,
  -- 018.10–018.11: Borg is slain / head taken as proof; party & Big Al return toward Phandalin.
  ⟨18, "018.10", .kill .valphine .borg⟩,
  ⟨18, "018.10", .takeItem .valphine .borgsHead⟩,
  ⟨18, "018.11", .travel .soma .phandalin⟩,
  ⟨18, "018.11", .travel .vukradin .phandalin⟩,
  ⟨18, "018.11", .travel .brewbarry .phandalin⟩,
  ⟨18, "018.11", .travel .bigAl .phandalin⟩,
  -- Valphine & Corbin rendezvous at Phandalin's outskirts (019.08).
  ⟨18, "018.11", .travel .valphine .phandalinOutskirts⟩,
  ⟨18, "018.11", .travel .corbin .phandalinOutskirts⟩
]

end Phandalin
