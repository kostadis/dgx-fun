I'll extract the state-transition events for Chapter 52. This chapter is heavy on roleplay, theology, and politics — most of the action doesn't map to the schema's event vocabulary. The expressible events are almost entirely location changes.

```lean
import Neverwinter.Schema

namespace Neverwinter

def ch052 : List CitedEvent := [
  -- 052.01: Party travels from Margaster Logistics to the Spire at dawn
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .soma .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .vukradin .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .valphine .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .brewbarry .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .boney .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .sridar .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .lyra .spireOfTheMorninglord },
  -- Lord Neverember attends (from neverembersEstate); Aldus accompanies (from moonstoneMask)
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .lordNeverember .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .aldus .spireOfTheMorninglord },
  -- Cullen Sharpe attends the sermon (from margasterLogistics)
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .cullenSharpe .spireOfTheMorninglord },
  -- Perrin and his witnesses arrive for the necklace handover (from margasterLogistics)
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .perrinAlagondar .spireOfTheMorninglord },
  { chapter := 52, scene := "052.01 Arrival at the Spire",
    event := .travel .margasterNotary .spireOfTheMorninglord },
  -- 052.05: Party travels to the Counting House to cross-check with Aurelan Vance
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .soma .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .vukradin .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .valphine .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .brewbarry .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .boney .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .sridar .countingHouse },
  { chapter := 52, scene := "052.05 Information Gathering",
    event := .travel .lyra .countingHouse }
]

end Neverwinter
```

## Major Chapter 52 facts NOT expressible in the frozen schema

1. **Alagondar Necklace handover** — Vukradin returns a powerful magical necklace to Perrin at the Spire. The necklace is not a tracked `Item` (`alagondarGenealogy` is already held by Perrin in the entering state and appears to be the genealogical records, not the necklace itself).

2. **Cullen names Bimble Nackle as the manifold technician** — This is functionally the content of `bimbleOperatedManifold`, but Cullen doesn't know that secret per the verified state, so `reveal` can't be used. The knowledge propagation path (Commission → Cullen) was never formalized in prior chapters.

3. **Valphine's sermon and founding of Lathander's Searing Light** — She establishes a new theological faction with 8 devout followers in Neverwinter. No schema construct for faction creation, follower counts, or religious influence.

4. **Valphine blinds a Loviatarite heckler** — The Loviatarite agents are not tracked `Actor`s.

5. **Lord Neverember's private overture to Valphine** — He proposes a partnership focused on "eliminating enemies of the light" and walks off muttering about power. No tracked `Secret` covers this political alignment; `vukradinAppointedMayor` is NOT revealed.

6. **Aurelan Vance's Commission exposition** — Reveals that the Commission (Neverember majority holder) declared the manifold failure a "maintenance issue," hired an unnamed technician who "found nothing," and that House Margaster is not on the Commission despite benefiting most from the shutdown. Commission structure/politics are not a tracked `Secret`.

7. **Brewbarry's planned surveillance package** — A sending stone disguised as a coin + a Magic Mouth coin, intended to be planted in Cullen's returned coin pouch. Plans aren't events; sending stones aren't tracked `Item`s.

8. **Band name "Lathander's Death" publicly announced** — Vukradin names the band in front of the congregation. Not expressible.

9. **White dragon scale armor fitting** — Ostren Vayle delivers and fits Valphine's armor at the Spire threshold. Not a tracked `Item`.

10. **Brewbarry's donation shakedown** — He grapples Cullen's entire coin pouch (STR 20) and extorts gossiping congregants. Gold/coin pouches aren't tracked.
