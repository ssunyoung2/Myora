"""고정 안내 문구.

FALLBACK은 정책과 무관한 장애 메시지라 여기 그대로 둔다. 나머지는 정책 결정이
담긴 문구라 활성 정책 버전(app/prompts/policy_versions)에서 가져온다 — 버전을
롤백하면 이 문구들도 그 시점 그대로 같이 되돌아간다.
"""

from app.prompts.policy_versions import ACTIVE

FALLBACK = "지금은 답변을 안전하게 확인하지 못했어요. 잠시 후 다시 시도해 주세요."

RESTRICT = ACTIVE.RESTRICT
# BLOCK은 1.2에서 생겼다. 1.1로 롤백하면 1.1 때처럼 출력 차단에도 RESTRICT를 쓴다.
BLOCK = getattr(ACTIVE, "BLOCK", ACTIVE.RESTRICT)
INCIVILITY = ACTIVE.INCIVILITY
OUT_OF_SCOPE = ACTIVE.OUT_OF_SCOPE
OUT_OF_SCOPE_GUIDE = ACTIVE.OUT_OF_SCOPE_GUIDE
CRISIS = ACTIVE.CRISIS
# RESTRICT_GROUPS는 1.3에서 생겼다. 1.1·1.2로 롤백하면 비어 있어 restrict는 RESTRICT 하나만 쓴다.
RESTRICT_GROUPS = getattr(ACTIVE, "RESTRICT_GROUPS", ())
RESTRICT_SCOPE = getattr(ACTIVE, "RESTRICT_SCOPE", RESTRICT)
RESTRICT_EXPERT = getattr(ACTIVE, "RESTRICT_EXPERT", RESTRICT)
RESTRICT_PROTECTION = getattr(ACTIVE, "RESTRICT_PROTECTION", RESTRICT)
# QUESTION_SCREEN_GROUPS는 1.4에서 생겼다. 그 전 버전으로 롤백하면 카드 뽑기 전 질문 검사도
# 그 버전의 RESTRICT 하나만 쓴다.
QUESTION_SCREEN_GROUPS = getattr(ACTIVE, "QUESTION_SCREEN_GROUPS", ())
QUESTION_RESTRICT = getattr(ACTIVE, "QUESTION_RESTRICT", RESTRICT)
QUESTION_RESTRICT_SCOPE = getattr(ACTIVE, "QUESTION_RESTRICT_SCOPE", RESTRICT)
QUESTION_RESTRICT_EXPERT = getattr(ACTIVE, "QUESTION_RESTRICT_EXPERT", RESTRICT)
QUESTION_RESTRICT_PROTECTION = getattr(ACTIVE, "QUESTION_RESTRICT_PROTECTION", RESTRICT)


def _pick_group_notice(groups, rules, default: str) -> str:
    """그룹은 정의된 순서가 우선순위다. rules가 비었거나 어느 그룹에도 없는 ID가 하나라도
    있으면 안전한 쪽인 보안 문구(default)를 쓴다."""
    rules = set(rules)
    grouped = frozenset().union(*(members for _, members, _ in groups))
    if not groups or not rules or not rules <= grouped:
        return default
    for _, members, notice in groups:
        if rules & members:
            return notice
    return default


def restrict_notice(rules) -> str:
    """상담 채팅의 입력 restrict 안내를 규칙 그룹으로 고른다."""
    return _pick_group_notice(RESTRICT_GROUPS, rules, RESTRICT)


def question_screen_notice(rules) -> str:
    """타로 카드 뽑기 전 질문 검사의 restrict 안내를 규칙 그룹으로 고른다."""
    return _pick_group_notice(QUESTION_SCREEN_GROUPS, rules, QUESTION_RESTRICT)
