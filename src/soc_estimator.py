import numpy as np


class SOCEstimator:

    def __init__(self, capacity_ah=2.0):

        self.capacity_ah = capacity_ah

    def coulomb_counting(
        self,
        current,
        dt,
        soc_initial=1.0
    ):

        soc = np.zeros(len(current))

        soc[0] = soc_initial

        for k in range(1, len(current)):

            soc[k] = (
                soc[k-1]
                - current[k] * dt
                / (self.capacity_ah * 3600)
            )

            soc[k] = np.clip(
                soc[k],
                0,
                1
            )

        return soc