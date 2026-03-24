from abc import ABC, abstractmethod

# ==========================================
# Principio de Sustitución de Liskov (LSP)
# ==========================================
class Combatiente(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def get_role_description(self) -> str:
        """Retorna el prompt de rol según quién envía el combate."""
        pass

class PlayerPokemon(Combatiente):
    def get_role_description(self) -> str:
        return f"Tú eres el entrenador del Pokémon Jugador: {self.name}."

class RivalPokemon(Combatiente):
    def get_role_description(self) -> str:
        return f"Tú eres el entrenador del Pokémon Rival: {self.name}."
