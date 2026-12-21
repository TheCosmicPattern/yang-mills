import YangMillsKernel
import ResidualObstruction.SceneClosureCommon

#check @ResidualObstruction.ym_three_link_sweep_gap_trichotomy
#check @ResidualObstruction.sweep_margin_color_free_bound

def main : IO Unit :=
  IO.println "Compiled YangMillsKernel.SweepAndCommutator (with shared ResidualObstruction.SceneClosureCommon). The periodic Maxwell calculation runs separately in Python check YM4."
