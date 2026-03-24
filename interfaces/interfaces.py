from abc import ABC, abstractmethod

# ==========================================
# Principio de Segregación de Interfaces (ISP)
# ==========================================
class TrainerActionInterface(ABC):
    @abstractmethod
    def get_trainer_prompt(self, combatiente) -> str:
        """Genera el prompt inicial para un agente entrenador."""
        pass

class RefereeQueryInterface(ABC):
    @abstractmethod
    def query_pokedex(self, pokemon_name: str) -> str:
        """Permite consultar los datos del Pokémon."""
        pass
