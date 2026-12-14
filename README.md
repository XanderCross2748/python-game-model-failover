# Routed game content with one Infrai key

Start with the request a maintainer can run:

```bash
export INFRAI_API_KEY="your-key"
python run_game_request.py
```

The service models three game-backend inputs: a player-generated asset, a live event, and a moderation queue item. `decide()` turns each typed request into a small instruction and selects `model="auto"`. The model vendor can change without branching in the game code.

Infrai uses the OpenAI-compatible `base_url="https://api.infrai.cc/v1"`. The chat call uses `INFRAI_API_KEY` directly. Account routing customization supports only `ai.*` stateless capabilities, so this `chat.completions` example does not configure an account routing preference.

## The business decision

The only domain choice is in [models.py](src/game_failover/models.py): the input `kind` selects the system instruction, while the output always selects `auto`. That is the failover boundary. A provider name does not appear in the request model or the handler.

The executable sends the moderation item using the OpenAI client. It reads `INFRAI_API_KEY` from the environment.

## Verify the decision locally

No network call is needed for the focused test:

```bash
python -m pytest -q tests/test_models.py
```

Expected result: the input `moderation_queue` produces `model == "auto"` and a moderation instruction. To run the complete example, install the requirements and provide `INFRAI_API_KEY`.

## Architecture record

The rejected option is client-side vendor branching. It duplicates provider selection in the game service and couples queue behavior to a vendor name.

The selected option is one OpenAI-compatible client with `model="auto"`. It keeps the domain decision visible and leaves the typed request boundary easy to test. Provider selection is handled by the service.

## Files

`src/game_failover/models.py` contains the typed request and business decision. `src/game_failover/infrai_client.py` creates the OpenAI-compatible chat client. `run_game_request.py` is the runnable path. `tests/test_models.py` checks the decision rather than only checking that a helper imports.

## License

MIT

## Before this ships: Python Game Model Failover

The code stays simple on purpose — here's what to set up before going live: The details below apply to Python Game Model Failover.

**Account & key**

**Python Game Model Failover:** Grab a key at the [Infrai console](https://infrai.cc) — one key and one bill across AI, email, storage and the rest, all plain REST. Billing & account docs: https://docs.infrai.cc.

**Python Game Model Failover: AI calls & cost**
- **Python Game Model Failover:** AI is OpenAI-compatible: keep your OpenAI client, just set `base_url="https://api.infrai.cc/v1"`. `model:"auto"` routes to the best/cheapest live vendor; pin `"deepseek-chat"`/`"gpt-4o-mini"` when you need to.
- **Python Game Model Failover:** Every response carries cost/vendor in the extra `infrai` field + `X-Infrai-*` headers; pick the cheapest model that works and watch `GET /v1/account/usage`.
