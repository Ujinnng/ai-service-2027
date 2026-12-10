#!/usr/bin/env bash
# Stop Hook: Claude가 멈추기 전에 테스트를 돌리고, 실패하면 결과를 Claude에게 돌려준다.

# Hook 입력(JSON)은 stdin으로 들어온다.
input="$(cat)"

# 이미 이 Hook 때문에 한 번 이어서 작업한 상태라면 그대로 멈추게 둔다 (무한 반복 방지).
active="$(printf '%s' "$input" | python3 -c 'import json, sys; print(json.load(sys.stdin).get("stop_hook_active", False))' 2>/dev/null)"
if [ "$active" = "True" ]; then
    exit 0
fi

# CLAUDE.md와 같은 테스트 명령. Hook에는 터미널이 없어서 -T만 붙인다.
# --build: app 이미지는 빌드할 때 소스를 복사(COPY . .)하므로, 다시 빌드해야 Claude가 방금 고친 코드를 테스트한다.
output="$(docker compose run --rm --build -T app python -m pytest -q 2>&1)"
if [ $? -ne 0 ]; then
    printf '%s\n' "$output" >&2
    exit 2
fi
exit 0
