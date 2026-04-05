import random;

class Sensor:
    def __init__(self, id, name, local) -> None:
        self.id: int = id;
        self.name: str = name;
        self.local: str = local;

    def record_temp(self) -> float:
        temperature: float = random.uniform(-20.00, 35.00);
        return round(temperature, 2);