import pandas as pd
from llama_index.core import Document, VectorStoreIndex
from llama_index.core.settings import Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

from data.data_engine import DataEngine
from interfaces.interfaces import RefereeQueryInterface

# ==========================================
# Principio de Responsabilidad Única (SRP)
# ==========================================
class PokedexEngine(DataEngine, RefereeQueryInterface):
    """Encargado exclusivamente de indexar y buscar información del CSV vía RAG."""
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        self.index = None
        # Configuraciones globales de LlamaIndex
        Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
        Settings.llm = Ollama(model="qwen2.5-coder:1.5b", request_timeout=120.0)

    def load_data(self):
        print("Cargando y procesando pokemon.csv para RAG...")
        df = pd.read_csv(self.csv_path)
        documents = []
        for _, row in df.iterrows():
            # Crear un texto rico para mejorar el vector embedding
            text = (
                f"Pokémon: {row['Name']}. Type 1: {row['Type 1']}. Type 2: {row['Type 2']}. "
                f"Stats: HP {row['HP']}, Attack {row['Attack']}, Defense {row['Defense']}, "
                f"Sp. Atk {row['Sp. Atk']}, Sp. Def {row['Sp. Def']}, Speed {row['Speed']}."
            )
            documents.append(Document(text=text))
        
        # Crear RAG index
        self.index = VectorStoreIndex.from_documents(documents)
        print("Índice Pokedex cargado exitosamente.")

    def query_pokedex(self, pokemon_name: str) -> str:
        """Busca en el índice de documentos."""
        if not self.index:
            return "El índice no ha sido cargado aún."
        
        query_engine = self.index.as_query_engine()
        response = query_engine.query(f"What are the exact stats and types of the Pokémon named {pokemon_name}?")
        return str(response)
