from abc import ABC, abstractmethod

# ==========================================
# Principio de Abierto/Cerrado (OCP)
# ==========================================
class DataEngine(ABC):
    @abstractmethod
    def load_data(self):
        """Inicializa y carga los datos subyacentes del motor."""
        pass
