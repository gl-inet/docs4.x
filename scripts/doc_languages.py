"""Documentation language support, separate from public rollout activation.

Supported languages are accepted by explicit validation/cache commands and
changed-file checks. Active languages also participate in implicit checks,
scheduled syncs, and ``mark all``. All currently supported languages are active.
The standalone automated patch guard and deployment matrices keep matching
active-only publication boundaries.
"""

SOURCE_LANG = "en"
ACTIVE_TRANSLATION_LANGS = ("de", "es", "fr", "it", "ja", "nl", "pl", "sv", "uk", "ko")
SUPPORTED_TRANSLATION_LANGS = ACTIVE_TRANSLATION_LANGS
ACTIVE_LANGS = (SOURCE_LANG, *ACTIVE_TRANSLATION_LANGS)
SUPPORTED_LANGS = (SOURCE_LANG, *SUPPORTED_TRANSLATION_LANGS)
