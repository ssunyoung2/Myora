"""활성 정책 버전에서 라벨과 공통 규칙만 꺼내 온다.

실제 규칙 문구는 여기에 없다. app/prompts/policy_versions/를 보라. 여기서
COMMON_POLICY를 직접 고치면 버전 번호와 내용이 다시 어긋난다.
"""

from app.prompts.policy_versions import ACTIVE

POLICY_VERSION = ACTIVE.VERSION
COMMON_POLICY = ACTIVE.COMMON_POLICY
# AI 대화 문맥과 결과 화면에 쓰는 저장 메시지의 정책 버전. 1.4부터 정책이 호환 버전을
# 직접 밝힌다. 밝히지 않은 버전(1.3 이하)으로 롤백하면 예전처럼 현재 버전만 쓴다.
HISTORY_POLICY_VERSIONS = frozenset(
    getattr(ACTIVE, "HISTORY_COMPATIBLE_VERSIONS", ())
) | {ACTIVE.VERSION}
