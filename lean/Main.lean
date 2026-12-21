import YangMillsKernel
import ResidualObstruction.SceneClosureCommon

#check @ResidualObstruction.ym_three_link_sweep_gap_trichotomy
#check @ResidualObstruction.sweep_margin_color_free_bound
#check @ResidualObstruction.stereoscopic_sum_diff_coboundary_and_local_shift_separation
#check @ResidualObstruction.binary_power_radices_trapped_on_plane_A_vs_decimal_exchange

def main : IO Unit :=
  IO.println "Compiled YangMillsKernel.SweepAndCommutator (with shared ResidualObstruction.SceneClosureCommon). The periodic Maxwell calculation runs separately in Python check YM4."
