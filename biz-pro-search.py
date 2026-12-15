#!/usr/bin/env python3
"""사업자 정밀 검색(전문가용) — 기업 규모·업종 코드까지 담긴 확장 검색 결과를 표로 내보냅니다. 한 쪽에 20건씩 나옵니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
