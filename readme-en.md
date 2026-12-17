<p align="center">
  <img src="custom_components/ha_ai/brand/logo.png" width="160" alt="HA AI">
</p>

<h1 align="center">HA AI</h1>

<p align="center">
  <strong>One entry that connects any OpenAI-compatible service to Home Assistant</strong><br>
  AI tasks · Conversation agent · Speech-to-text · Text-to-speech
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=RockJesus&amp;repository=ha-ai&amp;category=integration">
    <img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open in Marketplace">
  </a>
</p>

<p align="center">
  <sub>Included in the Marketplace catalog · the button above opens the Marketplace in your Home Assistant</sub>
</p>

<p align="center">
  <a href="https://github.com/RockJesus/ha-ai/releases"><img src="https://img.shields.io/github/v/release/RockJesus/ha-ai?label=release&style=flat-square&color=41BDF5" alt="Release"></a>
  <a href="https://github.com/hacs/default"><img src="https://img.shields.io/badge/Marketplace-Catalog-41BDF5?style=flat-square&logo=homeassistant&logoColor=white" alt="Marketplace Catalog"></a>
  <img src="https://img.shields.io/badge/Home%20Assistant-2026.11%2B-41BDF5?style=flat-square&logo=homeassistant&logoColor=white" alt="Home Assistant 2026.11+">
  <img src="https://img.shields.io/badge/API-OpenAI%20compatible-2EA44F?style=flat-square" alt="OpenAI compatible">
  <a href="https://github.com/RockJesus/ha-ai/blob/main/LICENSE"><img src="https://img.shields.io/github/license/RockJesus/ha-ai?style=flat-square&color=2EA44F" alt="MIT License"></a>
</p>

<p align="center">
  <sub>English translation of <a href="README.md">README.md</a> (Chinese)</sub>
</p>

---

## Why use it

- **No vendor lock-in**: 24 built-in presets cover Chinese providers, international providers and local deployments; any OpenAI-compatible service can be connected with "Custom".
- **One entry, four entity types**: `ai_task`, `conversation`, `stt` and `tts` are created dynamically from the models you fill in. Use just one of them or turn them all on.
- **Errors in plain language**: insufficient balance, invalid key, rate limiting, missing model, connection failure and timeouts each come with a readable reason, in English or Chinese to match your Home Assistant language.

## Capabilities

| Platform | What it does | Request |
|:--|:--|:--|
| `ai_task` | Generate text / structured JSON, read image attachments, generate images, decision evaluation | `POST {base_url}/chat/completions`, `/images/generations`; Pollinations uses its keyless endpoint |
| `conversation` | Conversation agent that can control Home Assistant devices | `chat/completions` + HA LLM API tool calls, up to 10 rounds |
| `stt` | Speech-to-text | `POST {base_url}/audio/transcriptions` |
| `tts` | Text-to-speech, outputs mp3 | `POST {base_url}/audio/speech` |

The conversation agent turns the entities Home Assistant has exposed into tool functions; when the model returns `tool_calls`, HA executes them and sends the results back to the model. Tick `assist` in the options to give it device control; leave it unticked for chat only.

## Installation

> **HA AI is in the Marketplace catalog.** The Marketplace is built into Home Assistant 2026.11 and later (it replaced HACS), so there is nothing extra to install. Open "Settings → Marketplace" (administrators only), search for **HA AI** and select **Install**.

1. In "Settings → Marketplace", open **HA AI** and select **Install**, review the version in the dialog, then select **Install** again. The setup page opens by itself if it can; if Home Assistant asks for a restart (a repair appears under "Settings → System → Repairs"), restart it.
2. If the setup page didn't open, go to "Settings → Devices & services → Add integration" and search for **HA AI**.
3. Choose a provider and enter the API key; leave Base URL empty to use the provider's preset address.
4. On the next step, pick models from the dropdowns, which are filled from the provider's `/models` list. For models missing from the catalogue (for example Zhipu's free `glm-4-flash` series), choose "✍ Enter a model ID manually" and type the ID directly.

<details>
<summary>Manual installation / custom repository</summary>

**Custom repository**

Go to "Settings → Marketplace", select **Add from link** in the upper-right corner, and enter `https://github.com/RockJesus/ha-ai` (or `RockJesus/ha-ai`) under **GitHub link**. Select **Add**; if the content type can't be identified, choose **Integration** under **Type** and select **Add** again. Then open the repository and install it as above. Adding a custom repository asks you to sign in to GitHub (device sign-in; it doesn't request private repository access).

**Manual installation**

Copy the whole `custom_components/ha_ai` directory into HA's `config/custom_components/` and restart Home Assistant.

</details>

## Providers

24 presets are built in; for any other service, use "Custom · OpenAI-compatible" and enter the address by hand.

| Provider | Default Base URL | Default image model | Key |
|:--|:--|:--|:--|
| Pollinations | `https://image.pollinations.ai` | `flux` | Not required |
| SiliconFlow | `https://api.siliconflow.cn/v1` | `Kwai-Kolors/Kolors` | Required (images are free after real-name verification) |
| Volcano Engine Ark | `https://ark.cn-beijing.volces.com/api/v3` | `doubao-seedream-5-0-260128` | Required |
| OpenRouter | `https://openrouter.ai/api/v1` | Custom | Required |
| OpenAI / Gemini / Groq / Mistral / DeepSeek / xAI, etc. | Each provider's official compatible address | Custom | Required |
| Ollama / LM Studio | `http://localhost:11434/v1`, `http://localhost:1234/v1` | Custom | Not required |
| Custom · OpenAI-compatible | Enter by hand | Enter by hand | Depends on the service |

> Anthropic Claude uses a proprietary protocol and Perplexity has no `/models` endpoint, so neither can be connected directly as an OpenAI-compatible service; use their native integrations instead.

## Voice assistant

1. Go to "Settings → Voice assistants → Assistants" and create or edit an assistant.
2. For the conversation agent, choose `conversation.ha_ai_...`.
3. For speech-to-text, choose `stt.ha_ai_...`, for example `FunAudioLLM/SenseVoiceSmall`.
4. For text-to-speech, choose `tts.ha_ai_...`, for example `FunAudioLLM/CosyVoice2-0.5B`; the default voice is `FunAudioLLM/CosyVoice2-0.5B:alex`.

SiliconFlow's voice models must be filled in separately in the entry; Pollinations only provides text and images, with no voice capability.

## Web search

The "Web search" option only takes effect for **OpenRouter**; other providers ignore it.

| Option | Behavior |
|:--|:--|
| Off (default) | Sends no search parameters |
| Auto / Model native / Exa / Firecrawl / Parallel / Perplexity | Attaches the `openrouter:web_search` server tool; the model decides whether to search and may search several times |
| Plugin (deprecated) | The old `web` plugin, which searches exactly once on every request |

Searching incurs extra charges on the OpenRouter side, even when you use a free model; switch back to "Off" when you don't need it.

## Notes

- Each configuration entry creates one device (`HA AI · <model name>`), and all four entity types hang under that device.
- The entity state records when the most recent task ran, so you can tell whether it has run.
- Generated images are handed to HA's `image` media directory for storage.
- Requests time out after 180 seconds; image dimensions are filled in from the real pixel size.
- If the provider rejects `response_format`, the parameter is dropped and the request is retried once automatically.
- A 401/403 from the provider triggers "Re-authenticate"; models, devices and entities are all kept.
- Insufficient balance, invalid key, rate limiting, missing model, connection failure and timeouts each come with a readable reason; the most recent STT failure reason is also written to the entity attribute `last_error`.
- API keys and prompts in diagnostics are automatically redacted.

---

<p align="center">
  <a href="https://github.com/RockJesus/ha-ai/releases">Releases</a> ·
  <a href="https://github.com/RockJesus/ha-ai/issues">Report an issue</a> ·
  <a href="https://github.com/RockJesus/ha-ai/blob/main/LICENSE">MIT License</a>
</p>
