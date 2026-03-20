
import os, sys, time
from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI

# API 키는 subprocess.Popen의 env를 통해 전달받습니다.
worker_api_key = os.environ.get("GOOGLE_API_KEY")

# 결과의 일관성을 위해 temperature를 0.1로 낮춤
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=worker_api_key, verbose=True, temperature=0.1, max_retries=3)

agent_1 = Agent(role='''에이전트 1 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_2 = Agent(role='''에이전트 2 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_3 = Agent(role='''에이전트 3 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_4 = Agent(role='''에이전트 4 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_5 = Agent(role='''에이전트 5 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_6 = Agent(role='''에이전트 6 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_7 = Agent(role='''에이전트 7 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_8 = Agent(role='''에이전트 8 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_9 = Agent(role='''에이전트 9 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)
agent_10 = Agent(role='''에이전트 10 역할''', goal='''''', backstory='''''', verbose=True, allow_delegation=False, llm=llm)

task_1 = Task(description=''' (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''마크다운 리포트''', agent=agent_1)
task_2 = Task(description=''' (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''마크다운 리포트''', agent=agent_1)
task_3 = Task(description=''' (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''마크다운 리포트''', agent=agent_1)
task_4 = Task(description=''' (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''마크다운 리포트''', agent=agent_1)
task_5 = Task(description=''' (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''마크다운 리포트''', agent=agent_1)
task_6 = Task(description=''' (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''마크다운 리포트''', agent=agent_1)


print("🚀 크루 결성 완료. 실행 시작...")
print("⚠️ API 할당량 보호를 위해 30초 후 작업을 시작합니다...")
time.sleep(30)
crew = Crew(agents=[agent_1, agent_2, agent_3, agent_4, agent_5, agent_6, agent_7, agent_8, agent_9, agent_10], tasks=[task_1, task_2, task_3, task_4, task_5, task_6], process=Process.sequential, max_rpm=1)
result = crew.kickoff()
print("\n================ FINAL RESULT ================\n")
print(result)

print("\n================ ALL TASKS RAW OUTPUT ================\n")
for i, task in enumerate(crew.tasks):
    print(f"\n--- TASK {i+1} RAW OUTPUT ---\n")
    if hasattr(task, 'output') and hasattr(task.output, 'raw'):
        print(task.output.raw)
    else:
        print(task.output)
