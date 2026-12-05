"""مولّد تلقائياً — مكتبة captcha لـ APL.

مكتبة captcha للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية captcha، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAPTCHA_FUNCS = {
    "كابتشا_اوديو_إنشاء_سيلينك": "captcha.audio.create_silence",
    "كابتشا_اوديو_إنشاء_نويس": "captcha.audio.create_noise",
    "كابتشا_اوديو_اوديو_كابتشا": "captcha.audio.AudioCaptcha",
    "كابتشا_اوديو_اوديو_كابتشا_إنشاء_باكجراوند_نويس": "captcha.audio.AudioCaptcha.create_background_noise",
    "كابتشا_اوديو_اوديو_كابتشا_إنشاء_واف_بودي": "captcha.audio.AudioCaptcha.create_wave_body",
    "كابتشا_اوديو_اوديو_كابتشا_اكتب": "captcha.audio.AudioCaptcha.write",
    "كابتشا_اوديو_اوديو_كابتشا_جينيرات": "captcha.audio.AudioCaptcha.generate",
    "كابتشا_اوديو_اوديو_كابتشا_حمّل": "captcha.audio.AudioCaptcha.load",
    "كابتشا_اوديو_اوديو_كابتشا_عشوائي": "captcha.audio.AudioCaptcha.random",
    "كابتشا_اوديو_باتش_واف_هيدير": "captcha.audio.patch_wave_header",
    "كابتشا_اوديو_تشانج_ساوند": "captcha.audio.change_sound",
    "كابتشا_اوديو_تشانج_سبيد": "captcha.audio.change_speed",
    "كابتشا_اوديو_ميكس_واف": "captcha.audio.mix_wave",
    "كابتشا_يماج_عشوائي_كولور": "captcha.image.random_color",
    "كابتشا_يماج_يماج_كابتشا": "captcha.image.ImageCaptcha",
    "كابتشا_يماج_يماج_كابتشا_إنشاء_كابتشا_يماج": "captcha.image.ImageCaptcha.create_captcha_image",
    "كابتشا_يماج_يماج_كابتشا_إنشاء_نويس_دوتس": "captcha.image.ImageCaptcha.create_noise_dots",
    "كابتشا_يماج_يماج_كابتشا_إنشاء_نويس_كورف": "captcha.image.ImageCaptcha.create_noise_curve",
    "كابتشا_يماج_يماج_كابتشا_اكتب": "captcha.image.ImageCaptcha.write",
    "كابتشا_يماج_يماج_كابتشا_جينيرات": "captcha.image.ImageCaptcha.generate",
    "كابتشا_يماج_يماج_كابتشا_جينيرات_يماج": "captcha.image.ImageCaptcha.generate_image",
}

CAPTCHA_CONSTS = {
    "كابتشا_اوديو_DATA_DIR": "captcha.audio.DATA_DIR",
    "كابتشا_اوديو_WAVE_عينة_RATE": "captcha.audio.WAVE_SAMPLE_RATE",
    "كابتشا_اوديو_WAVE_هيدير_طول": "captcha.audio.WAVE_HEADER_LENGTH",
    "كابتشا_يماج_DATA_DIR": "captcha.image.DATA_DIR",
}

IMPORT_MODULES = ['captcha', 'captcha.audio', 'captcha.image']
IMPORT_CHECK = r"(?<![\w.])(?:captcha)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAPTCHA_HELP = [
    "# captcha - مكتبة captcha للغة APL",
]

_CAPTCHA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _captcha_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAPTCHA_CONSTS:
        return CAPTCHA_CONSTS[word]
    if word in CAPTCHA_FUNCS:
        return CAPTCHA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAPTCHA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAPTCHA_TOKEN.sub(_captcha_replace, text)
