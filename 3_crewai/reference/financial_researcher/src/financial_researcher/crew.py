from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
<<<<<<< HEAD:3_crew/financial_researcher/src/financial_researcher/crew.py
=======
from crewai_tools import SerperDevTool
>>>>>>> upstream/main:3_crewai/reference/financial_researcher/src/financial_researcher/crew.py
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class FinancialResearcher():
    """FinancialResearcher crew"""

<<<<<<< HEAD:3_crew/financial_researcher/src/financial_researcher/crew.py
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
=======
    agents: list[BaseAgent]
    tasks: list[Task]
>>>>>>> upstream/main:3_crewai/reference/financial_researcher/src/financial_researcher/crew.py

    @agent
    def researcher(self) -> Agent:
        """Financial Researcher agent"""
        return Agent(config = self.agents_config['researcher'], verbose = True)    
    
    @agent
    def analyst(self) -> Agent:
        """Financial Analyst agent"""
        return Agent(config = self.agents_config['analyst'], verbose = True)
    
    @task
    def research_task(self) -> Task:
        """Research task"""
        return Task(config = self.tasks_config['research_task'], verbose = True)
    
    @task
    def analysis_task(self) -> Task:
        """Analysis task"""
        return Task(config = self.tasks_config['analysis_task'], verbose = True)
    
    @crew
    def crew(self) -> Crew:
<<<<<<< HEAD:3_crew/financial_researcher/src/financial_researcher/crew.py
        """Financial Researcher Crew"""
        return Crew(
            agents = self.agents,
            tasks = self.tasks,
            process = Process.sequential,
            verbose = True
        )
=======
        """Creates the FinancialResearcher crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            tracing=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
>>>>>>> upstream/main:3_crewai/reference/financial_researcher/src/financial_researcher/crew.py
