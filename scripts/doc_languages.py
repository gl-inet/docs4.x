"""Documentation language support, separate from public rollout activation.

A bootstrap language is available to explicit validation/cache commands and
changed-file checks, but not implicit checks, scheduled syncs, or ``mark all``.
The standalone automated patch guard and deployment matrices deliberately keep
their own active-only publication boundaries.
"""

SOURCE_LANG = "en"
ACTIVE_TRANSLATION_LANGS = ("de", "es", "fr", "it", "ja", "nl", "pl", "sv", "uk")
SUPPORTED_TRANSLATION_LANGS = (*ACTIVE_TRANSLATION_LANGS, "ko")
ACTIVE_LANGS = (SOURCE_LANG, *ACTIVE_TRANSLATION_LANGS)
SUPPORTED_LANGS = (SOURCE_LANG, *SUPPORTED_TRANSLATION_LANGS)
