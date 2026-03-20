# hwp_proposal

`hwp_proposal`은 제안서 작성의 전략 수립부터 기술 아키텍처 설계, 실행 가능한 프로그램 구현, 그리고 최종 품질 검수까지 전 과정을 체계적으로 관리하기 위한 통합 프로젝트입니다. 본 프로젝트는 각 분야의 전문가들이 협업하여 요구사항을 완벽히 준수하는 고품질의 제안서와 솔루션을 산출하는 것을 목표로 합니다.

---

## 👥 팀 구성 및 역할

본 프로젝트는 다음과 같은 전문 역할을 기반으로 운영됩니다.

*   **Project Director & Business Strategist**: 비즈니스 전략 수립 및 프로젝트 총괄 리딩
*   **Technical Requirements Engineer**: 요구사항 분석 및 핵심 성공 요인 정의
*   **Proposal Governance & Compliance Lead**: 법률 및 제출 규정 준수 검토
*   **Technical Solution Architect**: 기술 아키텍처 설계 및 기술 스택 선정
*   **Lead Software Engineer**: 핵심 코드 구현 및 개발 문서화
*   **QA & DevOps Engineer**: 테스트 수행 및 배포 환경(Docker) 패키징
*   **Cost & Resource Estimator**: 비용, 인력, 일정 산정 및 경제성 분석
*   **Solution Content Architect**: 제안서 핵심 내용 구조화 및 전략 초안 작성
*   **Technical Writer & Diagram Specialist**: 기술 문서 작성 및 시각 자료(Mermaid) 제작
*   **Proposal Quality & Editorial Lead**: 최종 산출물 정합성 검토 및 논리적 완성도 제고

---

## 📂 파일 구성

본 프로젝트의 핵심 설정 및 실행 환경 파일은 다음과 같습니다.

```text
hwp_proposal/
├── config/
│   └── settings.yaml    # 프로젝트 환경 설정 및 파라미터 정의
└── docker-compose.yaml  # 컨테이너 오케스트레이션 및 실행 환경 설정
```

---

## 🚀 사용법

본 프로젝트는 Docker 환경을 통해 즉시 실행 가능한 구조를 제공합니다.

### 1. 환경 설정
`config/settings.yaml` 파일을 열어 프로젝트 요구사항에 맞는 환경 변수 및 설정값을 수정합니다.

### 2. 서비스 실행
Docker Compose를 사용하여 프로젝트 환경을 구동합니다. 터미널에서 다음 명령어를 입력하세요.

```bash
# 컨테이너 빌드 및 실행
docker-compose up -d
```

### 3. 검증 및 테스트
실행 후, `QA & DevOps Engineer`가 작성한 테스트 가이드에 따라 프로그램이 정상적으로 작동하는지 확인합니다.

---

## 🛠 기술 스택
*   **Containerization**: Docker, Docker Compose
*   **Documentation**: Markdown, Mermaid (시각화)
*   **Configuration**: YAML

---
*본 프로젝트는 제안서의 논리적 완결성과 기술적 구현의 정합성을 최우선으로 합니다.*