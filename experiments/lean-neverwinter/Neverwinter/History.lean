import Neverwinter.Rules
import Neverwinter.Chapters.Ch050
import Neverwinter.Chapters.Ch051
import Neverwinter.Chapters.Ch052
import Neverwinter.Chapters.Ch053
import Neverwinter.Chapters.Ch054
import Neverwinter.Chapters.Ch055
import Neverwinter.Chapters.Ch056
import Neverwinter.Chapters.Ch057
import Neverwinter.Chapters.Ch058
import Neverwinter.Chapters.Ch059

namespace Neverwinter

def allEvents : List CitedEvent := ch050 ++ ch051 ++ ch052 ++ ch053 ++ ch054 ++ ch055 ++ ch056 ++ ch057 ++ ch058 ++ ch059

def currentResult : Except Violation WorldState :=
  runHistory initialWorld allEvents

set_option maxRecDepth 20000 in
theorem history_consistent : currentResult.isOk = true := by
  decide

end Neverwinter
