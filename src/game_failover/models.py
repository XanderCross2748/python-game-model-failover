from dataclasses import dataclass
from typing import Literal


AssetKind = Literal["player_asset", "live_event", "moderation_queue"]


@dataclass(frozen=True)
class GameRequest:
    player_id: str
    kind: AssetKind
    prompt: str


@dataclass(frozen=True)
class GameDecision:
    model: str
    system_prompt: str


def decide(request: GameRequest) -> GameDecision:
    """Map a domain event to the shared routed model."""
    prompts = {
        "player_asset": "Create a safe game asset description for the player.",
        "live_event": "Summarize this live game event for the operations feed.",
        "moderation_queue": "Classify this player content for a moderation queue.",
    }
    if not request.player_id or not request.prompt:
        raise ValueError("player_id and prompt are required")
    return GameDecision(model="auto", system_prompt=prompts[request.kind])

