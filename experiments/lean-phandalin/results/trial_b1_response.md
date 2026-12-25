Four state-transition events in this scene: Locutus arriving at the lodge, then three separate reveals to Falcon.

```lean
import Phandalin.Schema

namespace Phandalin

def ch021 : List CitedEvent :=
  [ { chapter := 21
    , scene   := "021.01 The Morning Confrontation"
    , event   := .travel .locutus .falconsLodge }
  , { chapter := 21
    , scene   := "021.01 The Morning Confrontation"
    , event   := .reveal .locutus .falcon .kaellaIsCarverSpymaster }
  , { chapter := 21
    , scene   := "021.01 The Morning Confrontation"
    , event   := .reveal .vukradin .falcon .templeFundedByKaellaBloodMoney }
  , { chapter := 21
    , scene   := "021.01 The Morning Confrontation"
    , event   := .reveal .corbin .falcon .butterskullIsCarverAmbush }
  ]

end Phandalin
```

**Extraction notes:**

- **Locutus travel** — "bursts into the dining hall" after following from Phandalin → `travel locutus falconsLodge`.
- **Three reveals to Falcon** — each is a distinct secret from a distinct speaker: Locutus (Kaella is spymaster), Vukradin (temple funded by blood money), Corbin (Butterskull ambush).
- **No travel events for the party** — the excerpt opens with them already at breakfast; their arrival would belong to a prior chapter.
- **Falcon's confrontation about the drawer** has no matching event constructor (no theft/accusation type in the schema), so it's correctly omitted as narrative color.
