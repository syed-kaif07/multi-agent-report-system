from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

# define the class for our crew
# Create an LLM with streaming enabled

llm = LLM(
    model="ollama/gemma3:1b",
    base_url="http://localhost:11434",
    #api_key="ollama",
    stream=True  # Enable streaming
)

@CrewBase
class ResearchAndBlogCrew():

    agents: list[BaseAgent] #defining the variables and store in "Lists"
    task: list[Task]

    #define the paths of config files

    agents_config = "config/agents.yaml" #importing the agents and tasks yaml file
    task_config = "config/tasks.yaml" 

#defining the variables and importing the yaml files are fixed in building any agents  

    # -------------Agents-----------------

    @agent
    def report_generator(self) -> Agent:
        return Agent(
            config=self.agents_config["report_generator"],
            llm=llm
        )
    
    @agent
    def content_evaluator(self) -> Agent:
        return Agent(
            config = self.agents_config["content_evaluator"],
            llm=llm
        )
    
    # ---------------Tasks-------------- #order should be maintained from the tasks.yaml file
    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_task"]
        )
    
    @task
    def evaluation_task(self) -> Task:
        return Task(
            config= self.tasks_config["evaluation_task"],
        )
    
    #-----------------Crew------------------

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True #to get output in the terminal
        )

