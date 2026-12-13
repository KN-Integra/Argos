from dataclasses import dataclass


@dataclass(frozen=True)
class Gait:
    name: str
    frequency: float
    duty_factor: float
    phase_offsets: tuple[float, float, float, float]


STAND = Gait("stand", 0.0, 1.0, (0.0, 0.0, 0.0, 0.0))
WALK = Gait("walk", 1.4, 0.75, (0.0, 0.5, 0.75, 0.25))
TROT = Gait("trot", 2.0, 0.60, (0.0, 0.5, 0.5, 0.0))


class GaitScheduler:
    def select(self, speed: float) -> Gait:
        if speed < 0.05:
            return STAND
        if speed < 0.35:
            return WALK
        return TROT
