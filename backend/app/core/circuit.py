"""
Cortacircuitos (RNF-010): tres fallos consecutivos en 30 s abren el circuito; durante la espera se responde
de inmediato "no disponible"; después se deja pasar una sola prueba y, si funciona, se cierra.
shortcut: estado por proceso (Render corre uno); con varias instancias habría que compartirlo.
"""

import time


class CircuitBreaker:
    def __init__(self, failures: int = 3, window: float = 30.0, cooldown: float = 30.0, clock=time.monotonic):
        self.failures, self.window, self.cooldown, self.clock = failures, window, cooldown, clock
        self.reset()

    def reset(self) -> None:
        self._recent, self._open_until = [], None

    def retry_after(self) -> float:
        """0 si se puede llamar; si no, segundos que faltan. Al vencer la espera concede una sola prueba."""
        if self._open_until is None:
            return 0
        remaining = self._open_until - self.clock()
        if remaining > 0:
            return remaining
        self._open_until = self.clock() + self.cooldown  # semiabierto: las demás siguen esperando
        return 0

    def success(self) -> None:
        self.reset()

    def failure(self) -> None:
        now = self.clock()
        self._recent = (self._recent + [now])[-self.failures:]
        half_open = self._open_until is not None
        if half_open or (len(self._recent) == self.failures and now - self._recent[0] <= self.window):
            self._open_until = now + self.cooldown
