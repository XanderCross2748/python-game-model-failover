import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from game_failover.infrai_client import chat_client
from game_failover.models import GameRequest, decide


def main() -> None:
    request = GameRequest(player_id="player-42", kind="moderation_queue", prompt="A player-designed shield with a sharp slogan")
    decision = decide(request)
    response = chat_client().chat.completions.create(
        model=decision.model,
        messages=[
            {"role": "system", "content": decision.system_prompt},
            {"role": "user", "content": request.prompt},
        ],
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
