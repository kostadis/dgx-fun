Chapter 21 is an investigation/revelation chapter whose significant events all involve items, secrets, and narrative facts that fall outside the frozen schema's closed enums. No tracked actors travel, no tracked items change custody, and no tracked secrets propagate.

```lean
import Phandalin.Schema

namespace Phandalin

/-- Chapter 21: Falcon's Hoard.
    All significant events involve entities outside the frozen schema
    (new items, new secrets, new locations within Falcon's Lodge).
    No tracked state transitions occur. -/
def ch021 : List CitedEvent := []

end Phandalin
```

## Chapter 21 facts that COULD NOT be expressed in the frozen schema

**Missing Items** (no constructor in `Item`):
- **Lightning ring** — brass ring from Iymrith's hoard; Falcon shows it to the party but retains custody. Vukradin explicitly declines to take it.
- **Miniaturized dragon head** — iron mechanical box shaped like a blue dragon's head; contains the ring.
- **Wooden elven ears** — golden-chain memento inscribed "my dearly beloved."
- **Labyrinth square** — wooden carving linked to Waterdeep's undercity.
- **Vukradin's sketches/notes** — his hand-drawn inventory of everything he saw.

**Missing Secrets** (no constructor in `Secret`):
- **Falcon is not a dragon slayer** — he scavenged Iymrith's already-plundered hoard; his legend is fabricated. Revealed by Falcon to all four PCs; they agree to keep it.
- **Ring is from Iymrith's hoard** — Falcon identifies the dragon as "the Doom of the Desert."
- **Cult of Talos seeks Iymrith's treasure** — Falcon claims Talos's clerics want hoard artifacts as offerings.
- **Falcon's personal grudge against Talos/lightning** — Vukradin suspects a deeper motive behind Falcon's hostility, possibly tied to the elven ears and the dragon.
- **Iymrith's body was never found** — her death is unconfirmed in Falcon's account.

**Missing Locations** (no constructor in `Loc`):
- Internal lodge locations (guest house, main lodge interior, Falcon's bedroom) — all action occurs within `falconsLodge` but the schema has no sub-location granularity.

**Missing Event types**:
- **Inspect/search** — Vukradin's reconnaissance is the chapter's core action but has no schema equivalent.
- **Deception** — Vukradin successfully deceives Falcon about the break-in; Falcon falsely blames the Cult of Talos.
- **Relationship shift** — Falcon comes to respect Vukradin's integrity after their previous disagreement.
- **Promise/pact** — the party collectively agrees to keep Falcon's secret.
