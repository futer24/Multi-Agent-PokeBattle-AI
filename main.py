"""
Multi-Agent PokeBattle AI
Este script inicializa el sistema uniendo los diferentes módulos SOLID.

Requisitos de instalación:
pip install pyautogen llama-index llama-index-llms-ollama llama-index-embeddings-huggingface pandas gradio

Instrucciones:
1. Asegúrate de tener Ollama instalado y corriendo (ej. `ollama serve`).
2. Verifica que el modelo 'llama3' esté descargado (`ollama run llama3`).
3. Asegúrate de que el archivo 'pokemon.csv' esté en la raíz del proyecto.
4. Ejecuta: `python main.py`
"""

import os
import pandas as pd

from config.llm_config import OllamaConfig
from data.pokedex_engine import PokedexEngine
from orchestrator.battle_orchestrator import BattleOrchestrator
from ui.app_ui import AppUI

def main():
    csv_path = "pokemon.csv"
    
    if not os.path.exists(csv_path):
        print(f"ERROR: No se encontró el archivo '{csv_path}'. Colócalo en la raíz del proyecto.")
        return

    # 1. Configuración e inyección de dependencias
    llm_config = OllamaConfig(model_name="qwen2.5-coder:1.5b")
    pokedex = PokedexEngine(csv_path)
    
    try:
        pokedex.load_data()
    except Exception as e:
        print(f"Error cargando DataEngine: {e}")
        return
        
    # Extraer nombres para la UI
    try:
        df = pd.read_csv(csv_path)
        pokemon_names = df['Name'].dropna().unique().tolist()
        pokemon_names.sort()
    except Exception as e:
        print(f"Error procesando CSV para la lista visual: {e}")
        pokemon_names = []

    # 2. Orquestación y arranque de UI
    orchestrator = BattleOrchestrator(llm_config, pokedex)
    ui = AppUI(orchestrator, pokemon_names)
    ui.launch()

if __name__ == "__main__":
    main()
