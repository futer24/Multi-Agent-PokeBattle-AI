import gradio as gr
from typing import List
from orchestrator.battle_orchestrator import BattleOrchestrator
from domain.combatiente import PlayerPokemon, RivalPokemon

# ==========================================
# Principio SRP: Interfaz de Usuario
# ==========================================
class AppUI:
    """Responsable exclusivamente de la capa visual en Gradio."""
    def __init__(self, orchestrator: BattleOrchestrator, pokemon_list: List[str]):
        self.orchestrator = orchestrator
        self.pokemon_list = pokemon_list

    def launch(self):
        with gr.Blocks(theme=gr.themes.Soft()) as interface:
            gr.Markdown("# 🏆 Multi-Agent PokeBattle AI 🤖")
            gr.Markdown("Simulador de batallas Pokémon RAG Local basado en LlamaIndex y AutoGen.")
            
            with gr.Row():
                p1_dropdown = gr.Dropdown(choices=self.pokemon_list, label="Tu Pokémon (Jugador)")
                p2_dropdown = gr.Dropdown(choices=self.pokemon_list, label="Pokémon Rival")
                
            combat_btn = gr.Button("¡Combatir! ⚔️", variant="primary")
            
            output_markdown = gr.Markdown(label="Narrativa del Combate", value="*Esperando a que arranque la batalla...*")
            
            def on_combat_click(p1_name, p2_name):
                if not p1_name or not p2_name:
                    return "**Error:** Por favor, selecciona a ambos contendientes."
                return self.orchestrator.run_battle(PlayerPokemon(p1_name), RivalPokemon(p2_name))

            combat_btn.click(
                fn=on_combat_click,
                inputs=[p1_dropdown, p2_dropdown],
                outputs=output_markdown
            )
            
        interface.launch(server_name="127.0.0.1", server_port=7860, debug=True)
