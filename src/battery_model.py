import numpy as np


class TheveninBattery:

    def __init__(
        self,
        r0=0.02,
        r1=0.01,
        c1=2000
    ):
        self.r0 = r0
        self.r1 = r1
        self.c1 = c1

    def simulate(self, current, soc, dt):

        n = len(current)

        vc = np.zeros(n)
        voltage = np.zeros(n)

        for k in range(1, n):

            dvc = (
                -vc[k - 1] / (self.r1 * self.c1)
                + current[k - 1] / self.c1
            )

            vc[k] = vc[k - 1] + dvc * dt

        for k in range(n):

            # Simple OCV-SOC relationship
            voc = (
                    3.0
                    + 1.4 * soc[k]
                    - 0.25 * soc[k] ** 2
            )

            voltage[k] = (
                voc
                - current[k] * self.r0
                - vc[k]
            )

        return voltage, vc