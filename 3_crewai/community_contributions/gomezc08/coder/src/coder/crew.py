from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class Coder():
<<<<<<< HEAD:3_crew/coder/src/coder/crew.py
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    # =====================================================
    # WORKERS
    # =====================================================
    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config["coder"],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode="safe",
            max_code_execution_time= 60*5,
            max_retry_attempts=3
        )
    @task
    def coding_task(self) -> Task:
        return Task(
            config=self.tasks_config["coding_task"]
=======
    """Coder crew"""

    agents_config = "../../../../../coder/src/coder/config/agents.yaml"
    tasks_config = "../../../../../coder/src/coder/config/tasks.yaml"

    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config['coder'], 
            allow_code_execution=True,
            code_execution_mode="safe",
            max_execution_time=30,
            max_retry_limit=3,
            verbose=True
        )
    
    @task
    def coding_task(self) -> Task:
        return Task(
            config=self.tasks_config['coding_task']
>>>>>>> upstream/main:3_crewai/community_contributions/gomezc08/coder/src/coder/crew.py
        )

    @crew
    def crew(self) -> Crew:
<<<<<<< HEAD:3_crew/coder/src/coder/crew.py
        return Crew(
            agents = self.agents,
            tasks = self.tasks,
            process = Process.sequential,  # or Process.hierarchical
            verbose = True
=======
        """Creates the Coder crew"""

        return Crew(
            agents=self.agents, 
            tasks=self.tasks, 
            process=Process.sequential,
            verbose=True,
>>>>>>> upstream/main:3_crewai/community_contributions/gomezc08/coder/src/coder/crew.py
        )