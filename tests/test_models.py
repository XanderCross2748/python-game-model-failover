import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from game_failover.models import GameRequest, decide


def test_moderation_request_uses_shared_auto_route():
    decision = decide(GameRequest("p7", "moderation_queue", "Review this chat message"))
    assert decision.model == "auto"
    assert "moderation" in decision.system_prompt

