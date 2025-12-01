# mapcode_framework.py
# generic mapcode framework

class MapCode:
    def __init__(self, rho, F, pi):
        """
        rho : input map I → X
        F   : dynamical map X → X
        pi  : output map X → A
        """
        self.rho = rho
        self.F = F
        self.pi = pi

    def run(self, input_value):
        """
        Execute mapcode semantics: repeatedly apply F until fixpoint (F(x) == x)
        """
        state = self.rho(*input_value)

        while True:
            new_state = self.F(*state)
            if new_state == state:     # fixpoint reached
                return self.pi(*state)
            state = new_state
