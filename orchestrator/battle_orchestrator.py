import autogen
from interfaces.interfaces import RefereeQueryInterface, TrainerActionInterface
from config.llm_config import LLMConfig
from domain.combatiente import Combatiente

class AutoGenTrainers(TrainerActionInterface):
    def get_trainer_prompt(self, combatiente: Combatiente) -> str:
        return (
            f"{combatiente.get_role_description()} Genera un breve grito de guerra épico "
            f"y propón un ataque inicial o estrategia basándote en lo que asumes son tus fortalezas. "
            f"Sé dramático y usa máximo 3 líneas."
        )

# ==========================================
# Principio SRP: Orquestador de la Batalla
# ==========================================
class BattleOrchestrator:
    """Responsable exclusivamente de gestionar la comunicación de agentes."""
    def __init__(self, llm_config: LLMConfig, pokedex: RefereeQueryInterface):
        self.llm_config_dict = llm_config.get_config()
        self.pokedex = pokedex

    def run_battle(self, p1: Combatiente, p2: Combatiente) -> str:
        trainer_logic = AutoGenTrainers()

        # Agente ejecutor para herramientas
        tool_executor = autogen.UserProxyAgent(
            name="PokedexToolExecutor",
            is_termination_msg=lambda x: x.get("content", "") and x.get("content", "").rstrip().endswith("TERMINATE"),
            human_input_mode="NEVER",
            max_consecutive_auto_reply=1,
            code_execution_config={"use_docker": False}
        )

        # Agentes Entrenadores
        entrenador_1 = autogen.AssistantAgent(
            name="Entrenador_Jugador",
            system_message="Eres un apasionado entrenador Pokémon. Habla sobre el Pokémon que representas y su próximo movimiento. TERMINATE si el árbitro ha dado su veredicto final.",
            llm_config=self.llm_config_dict,
        )

        entrenador_2 = autogen.AssistantAgent(
            name="Entrenador_Rival",
            system_message="Eres el rival arrogante. Habla de las carencias del rival y defiende a tu Pokémon. TERMINATE si el árbitro ha dado su veredicto final.",
            llm_config=self.llm_config_dict,
        )

        # Agente Árbitro
        arbitro = autogen.AssistantAgent(
            name="Arbitro",
            system_message=(
                "Eres el Árbitro Maestro del combate. Escucha a los entrenadores, INMEDIATAMENTE LUEGO USA TU HERRAMIENTA `search_pokedex` "
                f"para obtener las estadísticas de {p1.name} y {p2.name}. "
                "Compara matemáticamente (HP, Ataque, Defensa, Velocidad) o por ventaja de Tipo. "
                "Redacta una conclusión épica de quién ganaría el intercambio. Al final de tu narración épica escribe TERMINATE."
            ),
            llm_config=self.llm_config_dict,
        )

        # Registro de la herramienta sólo para el Árbitro
        def search_pokedex(pokemon_name: str) -> str:
            """Consulta las estadísticas de un Pokémon en la Pokedex."""
            return self.pokedex.query_pokedex(pokemon_name)

        autogen.agentchat.register_function(
            search_pokedex,
            caller=arbitro,
            executor=tool_executor,
            name="search_pokedex",
            description="Obtiene información detallada de los stats y el tipo de un Pokémon desde la base de datos."
        )

        # Inicialización de la charla en grupo
        groupchat = autogen.GroupChat(
            agents=[entrenador_1, entrenador_2, tool_executor, arbitro],
            messages=[],
            max_round=6,
            speaker_selection_method="round_robin"
        )
        
        manager = autogen.GroupChatManager(
            groupchat=groupchat, 
            llm_config=self.llm_config_dict
        )

        # Iniciar combate con un prompt "global" disparado por un usuario dummy
        user_initializer = autogen.UserProxyAgent(
            name="Admin",
            human_input_mode="NEVER",
            code_execution_config=False
        )

        initial_msg = (
            f"¡La batalla comienza!\n\n"
            f"Entrenador_Jugador: {trainer_logic.get_trainer_prompt(p1)}\n"
            f"Entrenador_Rival: {trainer_logic.get_trainer_prompt(p2)}\n\n"
            f"Arbitro, ¡por favor haz tu investigación y emite el veredicto definitivo!"
        )

        # Capturar la salida de chat
        resp = user_initializer.initiate_chat(manager, message=initial_msg)
        
        # Formatear el log
        narrativa = "## Registro del Combate Épico\n\n"
        try:
            for msg in groupchat.messages:
                name = msg.get("name", "Sistema")
                content = msg.get("content", "")
                if content and "TERMINATE" not in content:
                    narrativa += f"**{name.replace('_', ' ')}**: {content}\n\n"
        except Exception as e:
            narrativa += f"Error procesando los mensajes: {str(e)}"

        return narrativa
