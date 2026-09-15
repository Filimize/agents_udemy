from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool

from pydantic import BaseModel, Field, field_validator
from typing import List
<<<<<<< HEAD:3_crew/stock_picker/src/stock_picker/crew.py

import json
import chromadb
from pathlib import Path


# =========================================================
# CREATE MEMORY DIRECTORY
# =========================================================

memory_path = Path("./memory/chroma")
memory_path.mkdir(parents=True, exist_ok=True)

chroma_client = chromadb.PersistentClient(path=str(memory_path))
memory_collection = chroma_client.get_or_create_collection(name="stock_memory")

# ✅ Ollama LLM instance — used by agents AND memory
ollama_llm = LLM(
    model="ollama/llama3.2:latest ",   # swap for whichever model you have pulled
    base_url="http://localhost:11434"
)

# ✅ Embedder config dict for Crew memory
EMBEDDER_CONFIG = {
    "provider": "ollama",
    "config": {
        "model": "nomic-embed-text:latest",
        "base_url": "http://localhost:11434"
    }
}


# =========================================================
# PYDANTIC MODELS
# =========================================================
=======
from .tools.push_tool import PushNotificationTool
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage
from stock_picker.lmstudio_loader import MODEL, API_KEY, SERVER_API_HOST,CREWAI_EMBEDDING_CONFIG

print(MODEL)
llm = LLM(model=MODEL,base_url=SERVER_API_HOST,api_key=API_KEY,max_tokens=5000)

embedder_config = CREWAI_EMBEDDING_CONFIG
>>>>>>> upstream/main:3_crewai/community_contributions/stock_picker_lmstudio/src/stock_picker/crew.py

class TrendingCompany(BaseModel):
    name: str = Field(..., description="The name of the trending company")
    ticker: str = Field(..., description="The stock ticker symbol")
    reason: str = Field(..., description="Why the company is trending")


class TrendingCompaniesList(BaseModel):
    companies: List[TrendingCompany]

    @field_validator("companies", mode="before")
    @classmethod
    def parse_company(cls, v):
        if isinstance(v, str):
            return json.loads(v)
        return v


class TrendingCompanyResearch(BaseModel):
    name: str
    market_position: str
    future_outlook: str
    investment_potential: str


class TrendingCompanyResearchList(BaseModel):
    research: List[TrendingCompanyResearch]

    @field_validator("research", mode="before")
    @classmethod
    def parse_research(cls, v):
        if isinstance(v, str):
            return json.loads(v)
        return v


# =========================================================
# CREW
# =========================================================

@CrewBase
class StockPicker():
    """Stock Picker Crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # =====================================================
    # AGENTS
    # =====================================================

    @agent
    def trending_company_finder(self) -> Agent:
<<<<<<< HEAD:3_crew/stock_picker/src/stock_picker/crew.py
        return Agent(
            config=self.agents_config["trending_company_finder"],
            tools=[SerperDevTool()],
            llm=ollama_llm,   # ✅ explicit LLM
            verbose=True,
            memory=True
        )

    @agent
    def financial_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["financial_researcher"],
            tools=[SerperDevTool()],
            llm=ollama_llm,   # ✅ explicit LLM
            verbose=True,
            memory=True
        )

    @agent
    def stock_picker(self) -> Agent:
        return Agent(
            config=self.agents_config["stock_picker"],
            llm=ollama_llm,   # ✅ explicit LLM
            verbose=True,
            memory=True
        )

    # =====================================================
    # TASKS
    # =====================================================
=======
        return Agent(config=self.agents_config['trending_company_finder'],
                     tools=[SerperDevTool()], memory=True,
            llm=llm)
    
    @agent
    def financial_researcher(self) -> Agent:
        return Agent(config=self.agents_config['financial_researcher'], 
                     tools=[SerperDevTool()], llm=llm)

    @agent
    def stock_picker(self) -> Agent:
        return Agent(config=self.agents_config['stock_picker'], 
                     tools=[PushNotificationTool()], memory=True, llm=llm)
    

>>>>>>> upstream/main:3_crewai/community_contributions/stock_picker_lmstudio/src/stock_picker/crew.py

    @task
    def find_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config["find_trending_companies"],
            output_pydantic=TrendingCompaniesList
        )

    @task
    def research_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config["research_trending_companies"],
            output_pydantic=TrendingCompanyResearchList
        )

    @task
    def pick_best_company(self) -> Task:
        return Task(
            config=self.tasks_config["pick_best_company"]
        )

    # =====================================================
    # CREW
    # =====================================================

    @crew
    def crew(self) -> Crew:
        manager = Agent(
<<<<<<< HEAD:3_crew/stock_picker/src/stock_picker/crew.py
            config=self.agents_config["manager"],
            llm=ollama_llm,   # ✅ explicit LLM
            allow_delegation=True,
            verbose=True,
            memory=True,
=======
            config=self.agents_config['manager'],
            allow_delegation=True,
            llm=llm
>>>>>>> upstream/main:3_crewai/community_contributions/stock_picker_lmstudio/src/stock_picker/crew.py
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            manager_agent=manager,
            verbose=True,
            memory=True,
<<<<<<< HEAD:3_crew/stock_picker/src/stock_picker/crew.py
            embedder=EMBEDDER_CONFIG,
            manager_llm=ollama_llm    # ✅ required for hierarchical process
        )
=======
            # Long-term memory for persistent storage across sessions
            long_term_memory = LongTermMemory(
                storage=LTMSQLiteStorage(
                    db_path="./memory/long_term_memory_storage.db"
                )
            ),
            # Short-term memory for current context using RAG
            short_term_memory = ShortTermMemory(
                storage = RAGStorage(
                        embedder_config=embedder_config,
                        type="short_term",
                        path="./memory/"
                    )
                ),            # Entity memory for tracking key information about entities
            entity_memory = EntityMemory(
                storage=RAGStorage(
                    embedder_config=embedder_config,
                    type="short_term",
                    path="./memory/"
                )
            ),
        )
>>>>>>> upstream/main:3_crewai/community_contributions/stock_picker_lmstudio/src/stock_picker/crew.py
