# 🏆 Multi-Agent PokeBattle AI 🤖

**Simulador de batallas Pokémon RAG Local basado en LlamaIndex y AutoGen.**

Este proyecto simula una batalla Pokémon épica utilizando múltiples agentes de Inteligencia Artificial cooperando (y compitiendo) entre sí. Los agentes asumen los roles de entrenadores y el de un árbitro, el cual toma decisiones basadas en datos reales extraídos de la Pokédex a través de un sistema RAG (Retrieval-Augmented Generation).

---

## 🏗️ Arquitectura y Flujo de la Aplicación

El sistema está diseñado siguiendo los **Principios SOLID** y está impulsado completamente por un LLM local a través de Ollama.

### Diagrama de Flujo

```mermaid
graph TD
    User(["Usuario"]) -->|"Selecciona Pokémon"| UI["Gradio Web UI"]
    UI -->|"Inicia Batalla"| Orchestrator["Battle Orchestrator"]
    
    subgraph "Multi-Agent System (AutoGen)"
        Orchestrator -->|"Inicia Grupo de Chat"| GroupChat(("Group Chat Manager"))
        GroupChat <--> Jugador["Agent: Entrenador Jugador"]
        GroupChat <--> Rival["Agent: Entrenador Rival"]
        GroupChat <--> Arbitro["Agent: Árbitro"]
        
        Arbitro -->|"Solicita Stats (Tool)"| ToolExecutor["PokedexToolExecutor"]
    end
    
    subgraph "RAG System (LlamaIndex)"
        ToolExecutor -->|"Llama"| PokedexEngine["Pokedex Engine"]
        PokedexEngine -->|"Vector Search"| VDB[("Vector Index")]
        CSV["pokemon.csv"] -->|"Indexación"| VDB
    end

    subgraph "LLM (Ollama)"
        Ollama(("Ollama Local LLM"))
        Jugador -.-> Ollama
        Rival -.-> Ollama
        Arbitro -.-> Ollama
        PokedexEngine -.-> Ollama
    end

    Arbitro -->|"Emite Veredicto"| GroupChat
    GroupChat -->|"Devuelve Narrativa"| Orchestrator
    Orchestrator --> UI
```

---

## 🛠️ Tecnologías Utilizadas

- **[Gradio](https://gradio.app/):** Interfaz web intuitiva y amigable.
- **[Microsoft AutoGen](https://microsoft.github.io/autogen/):** Orquestación de múltiples agentes LLM (Entrenador, Rival, Árbitro).
- **[LlamaIndex](https://www.llamaindex.ai/):** Pipeline RAG para indexar y buscar estadísticas en el archivo `pokemon.csv`.
- **[Ollama](https://ollama.ai/):** Inferencia de LLMs de forma local.
- **Python 3.10+**

## 📂 Estructura del Código (Principios SOLID)

El proyecto está diseñado pensando en la mantenibilidad y escalabilidad:
* `ui/`: Responsable exclusivo de la interfaz gráfica de usuario.
* `orchestrator/`: Coordina la comunicación entre los agentes usando AutoGen.
* `data/`: Contiene el motor base de datos y la implementación RAG de la Pokédex.
* `interfaces/`: Abstracciones puras para evitar acoplamiento (ISP).
* `domain/`: Entidades de negocio como los perfiles de los combatientes.
* `config/`: Inyección y configuración del cliente LLM (DIP).

## 🚀 Requisitos de Instalación

1. Instalar [Ollama](https://ollama.ai/) y descargar un modelo local ligero compatible con *Tool Calling*. Recomendamos `qwen2.5-coder:1.5b` para agilidad en CPU:
   ```bash
   ollama pull qwen2.5-coder:1.5b
   ```
2. (Recomendado) Crear un entorno virtual Python:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Linux/Mac
   .venv\Scripts\activate     # En Windows
   ```
3. Instalar dependencias:
   ```bash
   pip install pyautogen llama-index llama-index-llms-ollama llama-index-embeddings-huggingface pandas gradio
   ```
4. Asegúrate de tener el archivo `pokemon.csv` en la raíz del proyecto.

## 🕹️ Cómo Ejecutar

```bash
python main.py
```
Abrirá un servidor local, comúnmente en `http://127.0.0.1:7860`.
Selecciona tu Pokémon, escoge un rival y ¡dale a **Combatir**!
