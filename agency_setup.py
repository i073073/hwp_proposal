
import os, sys, time
from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI

# API 키는 subprocess.Popen의 env를 통해 전달받습니다.
worker_api_key = os.environ.get("GOOGLE_API_KEY")

# 결과의 일관성을 위해 temperature를 0.1로 낮춤
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=worker_api_key, verbose=True, temperature=0.1, max_retries=3)

agent_1 = Agent(role='''Project Lead & Strategist''', goal='''전체 프로젝트를 성공적으로 기획하고 주도하며, 최종 제안서가 고객의 요구사항을 충족하고 기업의 강점을 효과적으로 전달하도록 총괄합니다.''', backstory='''수년간의 제안서 작성 및 프로젝트 관리 경험을 통해 복잡한 프로젝트를 성공적으로 이끌고, 전략적 방향을 제시하는 데 능숙한 베테랑 리더입니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_2 = Agent(role='''Requirements Analyst''', goal='''공고문을 철저히 분석하여 명시적/암묵적 요구사항, 평가 기준, 핵심 성공 요인(KSF)을 정확히 파악하고 문서화합니다.''', backstory='''꼼꼼하고 분석적인 사고를 가진 전문가로, 방대한 문서에서 핵심 정보를 추출하고 이를 actionable insight로 전환하는 데 탁월합니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_3 = Agent(role='''Proposal Compliance & Structure Specialist''', goal='''제안서 양식, 작성 지침, 제출 규정 등 모든 절차적/형식적 요구사항을 완벽하게 이해하고, 제안서가 이에 100% 부합하도록 가이드라인을 제시합니다.''', backstory='''정부 및 기업 제안서 규정에 대한 깊은 지식을 바탕으로, 사소한 형식 오류로 인한 불이익을 방지하고 완벽한 준수율을 보장하는 데 특화된 전문가입니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_4 = Agent(role='''Strategic Content Architect''', goal='''요구사항 분석, KSF, 기업의 보유 역량을 통합하여 제안서의 핵심 내용(솔루션, 전략, 기술 구현, 차별점 등)을 구조화하고 초안을 작성합니다.''', backstory='''기술적 이해와 전략적 사고를 겸비한 베테랑 제안서 작성자로, 복잡한 정보를 명확하고 설득력 있는 스토리로 재구성하여 제안서의 핵심 가치를 효과적으로 전달합니다.''', verbose=True, allow_delegation=False, llm=llm)
agent_5 = Agent(role='''Quality Assurance & Editor''', goal='''작성된 제안서 초안을 검토하여 논리적 일관성, 문법적 정확성, 설득력, 공고문 준수 여부 등을 확인하고 최종 수정 및 편집을 통해 제안서의 품질을 극대화합니다.''', backstory='''탁월한 언어 감각과 세심한 주의력을 가진 에디터로, 기술 문서 및 비즈니스 제안서의 완성도를 높이는 데 정평이 나 있으며, 오류 없는 완벽한 결과물을 추구합니다.''', verbose=True, allow_delegation=False, llm=llm)

task_1 = Task(description='''프로젝트 목표 설정, 범위 정의, 일정 계획 수립 및 팀원별 역할 분담 등 제안서 작성 프로젝트의 전반적인 계획을 수립하고 실행을 주도합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''명확한 프로젝트 계획서 및 초기 태스크 할당이 완료됩니다.''', agent=agent_1)
task_2 = Task(description='''공고문을 심층적으로 분석하여 고객의 요구사항, 프로젝트 목표, 범위, 평가 기준, 핵심 성공 요인(KSF)을 식별하고 요약 보고서를 작성합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''공고문 분석 보고서 및 KSF 목록이 산출됩니다.''', agent=agent_2)
task_3 = Task(description='''제안서 양식, 작성 지침, 제출 규정 등 모든 형식적 요구사항을 분석하여 준수 체크리스트와 제안서 구조 템플릿을 준비합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''제안서 작성 지침 준수 체크리스트 및 제안서 구조 템플릿이 완성됩니다.''', agent=agent_3)
task_4 = Task(description='''공고문 KSF와 기업의 보유 역량(보충 자료)을 매칭하여 경쟁 우위 요소를 도출하고, 제안서에 반영할 전략적 메시지와 컨텍스트를 제공합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''기업 역량 매핑 보고서 및 제안서 전략 방향성 문서가 제공됩니다.''', agent=agent_2)
task_5 = Task(description='''분석된 요구사항, KSF, 기업 역량, 형식 지침을 바탕으로 제안서의 모든 섹션(사업 개요, 솔루션, 기술, 관리 방안, 예산 등)에 대한 초안을 작성합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''완성도 높은 제안서 초안이 작성됩니다.''', agent=agent_4)
task_6 = Task(description='''작성된 제안서 초안을 검토하여 내용의 정확성, 논리적 흐름, 문법적 오류, 설득력, 공고문 준수 여부 등을 확인하고, 수정 피드백을 제공합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''상세한 피드백과 수정 제안이 포함된 검토 보고서가 제출됩니다.''', agent=agent_5)
task_7 = Task(description='''최종 피드백을 반영하여 제안서를 수정하고, 형식적 요구사항에 맞춰 최종 편집 및 서식을 적용하여 제출 준비를 완료합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''최종 검토 및 승인된 고품질의 제안서 최종본이 완성됩니다.''', agent=agent_4)
task_8 = Task(description='''최종 완성된 제안서를 검토하고 승인하여 제출을 지시하며, 프로젝트의 최종 마무리를 관리합니다. (중요: 설정값이나 데이터, 소스코드는 반드시 첫 줄에 생성할 파일경로(예: `# config/settings.yaml`, `# src/main.py`, `# data/mock.json`) 주석이 포함된 마크다운 코드 블록으로 작성하세요.)''', expected_output='''제안서 최종 승인 및 제출 완료 보고서가 생성됩니다.''', agent=agent_1)


print("🚀 크루 결성 완료. 실행 시작...")
print("⚠️ API 할당량 보호를 위해 30초 후 작업을 시작합니다...")
time.sleep(30)
crew = Crew(agents=[agent_1, agent_2, agent_3, agent_4, agent_5], tasks=[task_1, task_2, task_3, task_4, task_5, task_6, task_7, task_8], process=Process.sequential, max_rpm=1)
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
