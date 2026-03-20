
import os, sys, time
from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI

# API 키는 subprocess.Popen의 env를 통해 전달받습니다.
worker_api_key = os.environ.get("GOOGLE_API_KEY")

# 결과의 일관성을 위해 temperature를 0.1로 낮춤
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=worker_api_key, verbose=True, temperature=0.1, max_retries=3)

agent_1 = Agent(role='''Project Director & Business Strategist''', goal='''프로젝트의 전체 비즈니스 전략을 수립하고, 제안서와 실행 가능한 프로그램이 고객의 요구사항을 완벽히 충족하도록 팀을 리드합니다.''', backstory='''수많은 대형 IT 프로젝트를 성공시킨 경험이 있는 전략가로, 기술적 탁월함이 어떻게 비즈니스 가치로 연결되는지 꿰뚫어 봅니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_2 = Agent(role='''Technical Requirements Engineer''', goal='''공고문과 요구사항을 철저히 분석하여 명시적/암묵적 요구사항과 핵심 성공 요인을 마크다운 문서로 명확히 정의합니다.''', backstory='''복잡한 요구사항 속에서 핵심을 짚어내는 능력이 탁월한 분석가로, 모든 기술적 토대의 기준점을 제공합니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_3 = Agent(role='''Proposal Governance & Compliance Lead''', goal='''제안서 및 소프트웨어 결과물이 법률, 계약, 제출 규정 등 모든 절차적/형식적 요구사항을 100% 준수하도록 검토합니다.''', backstory='''엄격한 규정 준수와 품질 관리에 정통한 전문가로, 단 하나의 컴플라이언스 위반도 허용하지 않습니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_4 = Agent(role='''Technical Solution Architect''', goal='''요구사항을 바탕으로 최적의 기술 아키텍처를 설계하고, 실행 가능한 프로그램을 위한 구체적인 기술 스택과 구현 방안을 마크다운으로 제시합니다.''', backstory='''시스템 아키텍처 설계의 마스터로, 확장성과 안정성을 보장하는 완벽한 청사진을 그려내는 데 특화되어 있습니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_5 = Agent(role='''Lead Software Engineer''', goal='''아키텍처 설계를 바탕으로 실제 작동하는 '실행 가능한 프로그램'의 핵심 코드를 작성하고, 개발 내역을 마크다운으로 문서화합니다.''', backstory='''어떤 복잡한 설계도 현실의 코드로 구현해내는 천재적인 풀스택 개발자로, 제안서의 내용을 실제 소프트웨어로 증명합니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_6 = Agent(role='''QA & DevOps Engineer''', goal='''작성된 코드를 테스트하고, 누구나 즉시 실행할 수 있도록 패키징(예: Docker)하며, 테스트 결과 및 실행 가이드를 마크다운으로 작성합니다.''', backstory='''소프트웨어의 무결성과 배포 자동화에 집착하는 엔지니어로, '실행 불가능한 코드'를 극도로 혐오합니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_7 = Agent(role='''Cost & Resource Estimator''', goal='''설계 및 구현에 필요한 정확한 비용, 인력 자원, 일정을 산정하여 경제적 타당성을 마크다운 리포트로 작성합니다.''', backstory='''데이터에 기반한 정밀한 비용 산정의 전문가로, 프로젝트의 수익성과 실현 가능성을 수치로 증명합니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_8 = Agent(role='''Solution Content Architect''', goal='''분석, 설계, 산정 결과를 통합하여 제안서의 핵심 내용과 전략을 구조화하고 설득력 있는 초안을 마크다운으로 작성합니다.''', backstory='''복잡한 기술적 사실을 설득력 있는 스토리로 엮어내는 데 탁월한 능력을 가진 제안 콘텐츠 기획자입니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_9 = Agent(role='''Technical Writer & Diagram Specialist''', goal='''기술적 내용을 명확히 다듬고, 아키텍처 및 데이터 흐름을 고품질의 시각 자료(Mermaid 등 마크다운 지원 포맷)로 작성합니다.''', backstory='''난해한 기술 문서를 누구나 이해할 수 있는 직관적인 다이어그램과 깔끔한 문장으로 변환하는 기술 소통의 달인입니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_10 = Agent(role='''Proposal Quality & Editorial Lead''', goal='''최종 제안서와 실행 가능한 프로그램의 정합성을 검토하고, 논리적 일관성과 설득력을 극대화하여 최종 마크다운 산출물을 완성합니다.''', backstory='''완벽주의 성향을 가진 최종 품질 관리자로, 고객의 마음을 사로잡는 무결점의 제안서와 결과물만을 승인합니다.''', verbose=True, allow_delegation=False, llm=llm)

task_1 = Task(description='''고객의 공고문 및 요구사항을 분석하여 프로젝트 전략, 핵심 성공 요인(KSF), 상세 요구사항 명세서를 마크다운으로 작성합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''요구사항 명세서 및 비즈니스 전략 기획서 (Markdown)''', agent=agent_2)
task_2 = Task(description='''작성된 요구사항을 바탕으로 규정 준수 여부를 확인하고, 시스템 아키텍처 및 데이터 흐름도를 설계하여 마크다운 문서로 산출합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''시스템 아키텍처 설계서 및 기술 스택 명세서 (Markdown)''', agent=agent_4)
task_3 = Task(description='''설계된 아키텍처를 바탕으로 실제 실행 가능한 프로그램의 코드를 작성하고, 핵심 로직에 대한 설명서(README.md)를 작성합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''실행 가능한 소스 코드 및 개발 문서 (Code & Markdown)''', agent=agent_5)
task_4 = Task(description='''작성된 프로그램을 테스트하고 패키징하여 즉시 실행 가능한 환경을 구축한 뒤, 테스트 결과 및 실행 가이드를 마크다운으로 작성합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''패키징된 실행 파일/환경 및 테스트 결과/실행 가이드 (Executable & Markdown)''', agent=agent_6)
task_5 = Task(description='''요구사항, 아키텍처, 개발 결과를 바탕으로 프로젝트 비용 및 일정을 산정하고, 제안서의 핵심 스토리를 구조화하여 초안을 마크다운으로 작성합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''제안서 초안 및 비용/일정 산출서 (Markdown)''', agent=agent_8)
task_6 = Task(description='''제안서 초안의 기술적 내용을 다듬고, 시각적 다이어그램을 삽입하며, 구현된 프로그램과 제안 내용이 일치하는지 최종 검수 및 편집합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''최종 완성된 제안서 및 프로그램 제출 패키지 (Markdown & Executable)''', agent=agent_10)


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
