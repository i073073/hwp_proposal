# src/main.py
import json

def load_config(filepath):
    """설정 파일을 로드합니다."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            if filepath.endswith('.json'):
                return json.load(f)
            elif filepath.endswith('.yaml') or filepath.endswith('.yml'):
                # YAML 파서는 별도 설치 필요 (예: pip install pyyaml)
                import yaml
                return yaml.safe_load(f)
            else:
                print(f"지원하지 않는 파일 형식: {filepath}")
                return None
    except FileNotFoundError:
        print(f"파일을 찾을 수 없습니다: {filepath}")
        return None
    except Exception as e:
        print(f"파일 로드 중 오류 발생: {e}")
        return None

if __name__ == "__main__":
    print("에이전트 1이 작업을 시작합니다.")

    # 예시 설정 로드
    config = load_config("config/settings.yaml")
    if config:
        print(f"애플리케이션 이름: {config.get('application', {}).get('name')}")

    # 예시 데이터 로드
    users = load_config("data/users.json")
    if users:
        print(f"총 사용자 수: {len(users)}")
        print(f"첫 번째 사용자: {users[0].get('name')}")

    print("에이전트 1이 작업을 완료했습니다.")