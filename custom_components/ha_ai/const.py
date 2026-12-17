"""Constants for the HA AI integration."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo

DOMAIN = "ha_ai"

CONF_PROVIDER = "provider"
CONF_API_KEY = "api_key"
CONF_BASE_URL = "base_url"
CONF_CHAT_MODEL = "chat_model"
CONF_IMAGE_MODEL = "image_model"
CONF_SIZE = "size"
CONF_PROMPT = "prompt"
CONF_STT_MODEL = "stt_model"
CONF_TTS_MODEL = "tts_model"
CONF_TTS_VOICE = "tts_voice"
CONF_MAX_TOKENS = "max_tokens"
CONF_WEB_SEARCH = "web_search"
# LLM APIs offered to AI Task data tasks (separate from the conversation agent's
# CONF_LLM_HASS_API, because a large toolset makes every cold request slow).
CONF_AI_TASK_LLM_HASS_API = "ai_task_llm_hass_api"

# OpenRouter web search: "off" leaves requests untouched, "plugin" is the
# legacy always-on web plugin, everything else is an openrouter:web_search
# server-tool engine (the model decides when to search).
WEB_SEARCH_OFF = "off"
WEB_SEARCH_ENGINES = ("auto", "native", "exa", "firecrawl", "parallel", "perplexity")

# Voice requests synthesize / transcribe short utterances, 120s is generous.
DEFAULT_TIMEOUT = 120

# AI Task chat requests can carry a large tool catalogue and run several tool
# rounds on a slow local model; allow ten minutes per request.
AI_TASK_CHAT_TIMEOUT = 600

# Chat completions: keep the reservation small so per-request credit checks on
# gateways like OpenRouter do not reject the call.
DEFAULT_MAX_TOKENS = 2048

# Legacy key used before the integration supported chat models.
CONF_LEGACY_MODEL = "model"

DEFAULT_SIZE = "1024x1024"

PROVIDER_POLLINATIONS = "pollinations"
PROVIDER_SILICONFLOW = "siliconflow"
PROVIDER_VOLCENGINE = "volcengine"
PROVIDER_DASHSCOPE = "dashscope"
PROVIDER_ZHIPU = "zhipu"
PROVIDER_MOONSHOT = "moonshot"
PROVIDER_STEPFUN = "stepfun"
PROVIDER_MINIMAX = "minimax"
PROVIDER_HUNYUAN = "hunyuan"
PROVIDER_SPARK = "spark"
PROVIDER_BAICHUAN = "baichuan"
PROVIDER_OPENAI = "openai"
PROVIDER_OPENROUTER = "openrouter"
PROVIDER_GEMINI = "gemini"
PROVIDER_GROQ = "groq"
PROVIDER_MISTRAL = "mistral"
PROVIDER_TOGETHER = "together"
PROVIDER_DEEPSEEK = "deepseek"
PROVIDER_XAI = "xai"
PROVIDER_FIREWORKS = "fireworks"
PROVIDER_CEREBRAS = "cerebras"
PROVIDER_OLLAMA = "ollama"
PROVIDER_LMSTUDIO = "lmstudio"
PROVIDER_CUSTOM = "openai_compatible"

# Grouped so the dropdown reads China -> overseas -> local -> custom.
PROVIDERS = [
    # China
    PROVIDER_POLLINATIONS,
    PROVIDER_SILICONFLOW,
    PROVIDER_VOLCENGINE,
    PROVIDER_DASHSCOPE,
    PROVIDER_ZHIPU,
    PROVIDER_MOONSHOT,
    PROVIDER_STEPFUN,
    PROVIDER_MINIMAX,
    PROVIDER_HUNYUAN,
    PROVIDER_SPARK,
    PROVIDER_BAICHUAN,
    # International
    PROVIDER_OPENAI,
    PROVIDER_OPENROUTER,
    PROVIDER_GEMINI,
    PROVIDER_GROQ,
    PROVIDER_MISTRAL,
    PROVIDER_TOGETHER,
    PROVIDER_DEEPSEEK,
    PROVIDER_XAI,
    PROVIDER_FIREWORKS,
    PROVIDER_CEREBRAS,
    # Local
    PROVIDER_OLLAMA,
    PROVIDER_LMSTUDIO,
    # Custom
    PROVIDER_CUSTOM,
]

# Providers that run without an API key (free endpoint or a local server).
KEYLESS_PROVIDERS = {
    PROVIDER_POLLINATIONS,
    PROVIDER_OLLAMA,
    PROVIDER_LMSTUDIO,
}

PROVIDER_LABELS = {
    PROVIDER_POLLINATIONS: "China · Pollinations (free, no key needed)",
    PROVIDER_SILICONFLOW: "China · SiliconFlow",
    PROVIDER_VOLCENGINE: "China · Volcano Engine Ark (Doubao / Seedream)",
    PROVIDER_DASHSCOPE: "China · Alibaba Cloud Model Studio DashScope (Qwen)",
    PROVIDER_ZHIPU: "China · Zhipu GLM",
    PROVIDER_MOONSHOT: "China · Moonshot AI Kimi",
    PROVIDER_STEPFUN: "China · StepFun",
    PROVIDER_MINIMAX: "China · MiniMax",
    PROVIDER_HUNYUAN: "China · Tencent Hunyuan",
    PROVIDER_SPARK: "China · iFlytek Spark",
    PROVIDER_BAICHUAN: "China · Baichuan AI",
    PROVIDER_OPENAI: "International · OpenAI",
    PROVIDER_OPENROUTER: "International · OpenRouter (aggregator, includes Chinese models)",
    PROVIDER_GEMINI: "International · Google Gemini (OpenAI-compatible)",
    PROVIDER_GROQ: "International · Groq",
    PROVIDER_MISTRAL: "International · Mistral",
    PROVIDER_TOGETHER: "International · Together AI",
    PROVIDER_DEEPSEEK: "International · DeepSeek (official)",
    PROVIDER_XAI: "International · xAI Grok",
    PROVIDER_FIREWORKS: "International · Fireworks AI",
    PROVIDER_CEREBRAS: "International · Cerebras",
    PROVIDER_OLLAMA: "Local · Ollama (no key needed)",
    PROVIDER_LMSTUDIO: "Local · LM Studio (no key needed)",
    PROVIDER_CUSTOM: "Custom · OpenAI-compatible endpoint",
}

DEFAULTS: dict[str, dict[str, str]] = {
    PROVIDER_POLLINATIONS: {
        "base_url": "https://image.pollinations.ai",
        "chat_model": "",
        "image_model": "flux",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_SILICONFLOW: {
        "base_url": "https://api.siliconflow.cn/v1",
        "chat_model": "",
        "image_model": "Kwai-Kolors/Kolors",
        "stt_model": "FunAudioLLM/SenseVoiceSmall",
        "tts_model": "FunAudioLLM/CosyVoice2-0.5B",
        "tts_voice": "FunAudioLLM/CosyVoice2-0.5B:alex",
    },
    PROVIDER_VOLCENGINE: {
        "base_url": "https://ark.cn-beijing.volces.com/api/v3",
        "chat_model": "",
        "image_model": "doubao-seedream-5-0-260128",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_DASHSCOPE: {
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_ZHIPU: {
        "base_url": "https://open.bigmodel.cn/api/paas/v4",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_MOONSHOT: {
        "base_url": "https://api.moonshot.cn/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_STEPFUN: {
        "base_url": "https://api.stepfun.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_MINIMAX: {
        "base_url": "https://api.minimaxi.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_HUNYUAN: {
        "base_url": "https://api.hunyuan.cloud.tencent.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_SPARK: {
        "base_url": "https://spark-api-open.xf-yun.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_BAICHUAN: {
        "base_url": "https://api.baichuan-ai.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_OPENAI: {
        "base_url": "https://api.openai.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "whisper-1",
        "tts_model": "gpt-4o-mini-tts",
        "tts_voice": "alloy",
    },
    PROVIDER_OPENROUTER: {
        "base_url": "https://openrouter.ai/api/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_GEMINI: {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_GROQ: {
        "base_url": "https://api.groq.com/openai/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "whisper-large-v3",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_MISTRAL: {
        "base_url": "https://api.mistral.ai/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_TOGETHER: {
        "base_url": "https://api.together.xyz/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_DEEPSEEK: {
        "base_url": "https://api.deepseek.com/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_XAI: {
        "base_url": "https://api.x.ai/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_FIREWORKS: {
        "base_url": "https://api.fireworks.ai/inference/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_CEREBRAS: {
        "base_url": "https://api.cerebras.ai/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_OLLAMA: {
        "base_url": "http://localhost:11434/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_LMSTUDIO: {
        "base_url": "http://localhost:1234/v1",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
    PROVIDER_CUSTOM: {
        "base_url": "",
        "chat_model": "",
        "image_model": "",
        "stt_model": "",
        "tts_model": "",
        "tts_voice": "",
    },
}

VOICE_KEYS = (
    CONF_CHAT_MODEL,
    CONF_IMAGE_MODEL,
    CONF_STT_MODEL,
    CONF_TTS_MODEL,
    CONF_TTS_VOICE,
)


def normalize_base_url(value: str | None) -> str:
    """Return an absolute base URL without a trailing slash."""
    value = (value or "").strip().rstrip("/")
    if value and not value.startswith(("http://", "https://")):
        value = f"https://{value}"
    return value


def apply_web_search(
    payload: dict[str, Any], config: dict[str, Any], base_url: str | None
) -> None:
    """Enable OpenRouter web search on a chat completions payload.

    No-op for every other provider: sending ``plugins`` / ``tools`` entries to
    gateways that do not understand them would fail the request.
    """
    mode = str(config.get(CONF_WEB_SEARCH) or WEB_SEARCH_OFF).strip().lower()
    if mode in ("", WEB_SEARCH_OFF, "none", "disabled"):
        return
    if "openrouter.ai" not in normalize_base_url(base_url).lower():
        return
    if mode == "plugin":
        payload["plugins"] = [{"id": "web"}]
        return
    if mode not in WEB_SEARCH_ENGINES:
        mode = "auto"
    tools = payload.get("tools")
    if not isinstance(tools, list):
        tools = []
        payload["tools"] = tools
    tools.append({"type": "openrouter:web_search", "parameters": {"engine": mode}})


def resolve_config(entry: ConfigEntry) -> dict[str, Any]:
    """Merge data and options, falling back to the provider defaults."""
    config: dict[str, Any] = {**entry.data, **entry.options}
    defaults = DEFAULTS.get(config.get(CONF_PROVIDER, ""), {})
    if not (config.get(CONF_BASE_URL) or "").strip():
        config[CONF_BASE_URL] = defaults.get("base_url", "")
    for key in VOICE_KEYS:
        if not (config.get(key) or "").strip():
            config[key] = defaults.get(key, "")
    return config


MANUFACTURER = "RockJesus"
DOCUMENTATION_URL = "https://github.com/RockJesus/ha-ai"


def device_info(entry: ConfigEntry, config: dict[str, Any] | None = None) -> DeviceInfo:
    """Return the device that owns this entry's entities."""
    config = config if config is not None else resolve_config(entry)
    provider = config.get(CONF_PROVIDER, "")
    return DeviceInfo(
        identifiers={(DOMAIN, entry.entry_id)},
        name=f"HA AI · {entry.title}",
        manufacturer=MANUFACTURER,
        model=PROVIDER_LABELS.get(provider, provider) or None,
        entry_type=DeviceEntryType.SERVICE,
        configuration_url=DOCUMENTATION_URL,
    )


# English text for every translated exception. The same keys live under
# "exceptions" in strings.json and translations/*.json, where Home Assistant
# localises them for the UI. This English copy is the exception message itself,
# so logs and the STT ``last_error`` attribute stay readable.
ERROR_MESSAGES: dict[str, str] = {
    "no_chat_model": "This entry has no chat model configured. Choose one in the integration options.",
    "empty_task_instructions": "The task instructions are empty. Enter what you want generated.",
    "no_image_model": "This entry has no image model configured. Choose one in the integration options.",
    "empty_image_prompt": "The image prompt is empty. Enter what you want drawn.",
    "connection_failed": "Could not connect to the provider: {error}",
    "request_timeout": "The request to the provider timed out. Please try again later.",
    "no_image_returned": "The provider returned no image content. Please try again later.",
    "invalid_image_data": "The image data returned by the provider could not be parsed.",
    "no_transcript": "The provider returned no text. The audio may be empty or the language may not match.",
    "provider_insufficient_balance": "The provider account balance or quota is insufficient. Top up and try again, or switch to another provider or key.",
    "provider_invalid_key": "The API key is invalid or does not have access to this model. Re-authenticate or use a different key.",
    "provider_rate_limited": "Too many requests, or the provider is rate limiting you. Please try again later.",
    "provider_payload_too_large": "The prompt exceeds the provider's limit (HTTP 413). Expose fewer entities to the conversation agent, or use a provider or key with a larger context window.",
    "provider_not_found": "The provider does not have this model, or the endpoint does not exist. Pick the model again from the dropdown.",
    "provider_unavailable": "The provider is temporarily unavailable (HTTP {status}). Please try again later.",
    "provider_error": "The provider returned an error (HTTP {status}).",
    "provider_error_detail": "The provider returned an error (HTTP {status}): {detail}",
}


def ha_error(key: str, **placeholders: object) -> HomeAssistantError:
    """Return a translatable HomeAssistantError for ``key``."""
    values = {name: str(value) for name, value in placeholders.items()}
    return HomeAssistantError(
        ERROR_MESSAGES[key].format(**values),
        translation_domain=DOMAIN,
        translation_key=key,
        translation_placeholders=values or None,
    )


def provider_error(status: int, body: str) -> HomeAssistantError:
    """Turn a failed provider response into a short, translatable error."""
    lowered = (body or "").lower()
    if (
        status == 402
        or "30001" in (body or "")
        or "insufficient" in lowered
        or "balance" in lowered
        or "欠费" in (body or "")  # "in arrears", returned by Chinese providers
    ):
        return ha_error("provider_insufficient_balance")
    if status in (401, 403):
        return ha_error("provider_invalid_key")
    if status == 429:
        return ha_error("provider_rate_limited")
    if status == 413 or "payload_too_large" in lowered:
        return ha_error("provider_payload_too_large")
    if status == 404:
        return ha_error("provider_not_found")
    if status >= 500:
        return ha_error("provider_unavailable", status=status)
    snippet = (body or "").strip().replace("\n", " ")[:300]
    if not snippet:
        return ha_error("provider_error", status=status)
    return ha_error("provider_error_detail", status=status, detail=snippet)
