"""مولّد تلقائياً — مكتبة aiomqtt لـ APL.

مكتبة aiomqtt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiomqtt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOMQTT_FUNCS = {
    "يومقت_توبيك_توبيك": "aiomqtt.topic.Topic",
    "يومقت_توبيك_توبيك_مطابقات": "aiomqtt.topic.Topic.matches",
    "يومقت_توبيك_ويلدكارد": "aiomqtt.topic.Wildcard",
    "يومقت_كلينت_TLS_باراميتيرس": "aiomqtt.client.TLSParameters",
    "يومقت_كلينت_بروتوكول_فيرسيون": "aiomqtt.client.ProtocolVersion",
    "يومقت_كلينت_بروكسي_سيتينجس": "aiomqtt.client.ProxySettings",
    "يومقت_كلينت_كلينت": "aiomqtt.client.Client",
    "يومقت_كلينت_كلينت_بوبليش": "aiomqtt.client.Client.publish",
    "يومقت_كلينت_كلينت_سوبسكريب": "aiomqtt.client.Client.subscribe",
    "يومقت_كلينت_كلينت_ونسوبسكريب": "aiomqtt.client.Client.unsubscribe",
    "يومقت_كلينت_ميساجيس_مكرر": "aiomqtt.client.MessagesIterator",
    "يومقت_كلينت_ويل": "aiomqtt.client.Will",
    "يومقت_ميساج_ميساج": "aiomqtt.message.Message",
    "يومقت_يكسيبتيونس_مقت_خطأ": "aiomqtt.exceptions.MqttError",
    "يومقت_يكسيبتيونس_مقت_رينترانت_خطأ": "aiomqtt.exceptions.MqttReentrantError",
    "يومقت_يكسيبتيونس_مقت_كود_خطأ": "aiomqtt.exceptions.MqttCodeError",
    "يومقت_يكسيبتيونس_مقت_كونيكت_خطأ": "aiomqtt.exceptions.MqttConnectError",
}

AIOMQTT_CONSTS = {
    "يومقت_توبيك_MAX_TOPIC_طول": "aiomqtt.topic.MAX_TOPIC_LENGTH",
    "يومقت_كلينت_بروتوكول_فيرسيون_V31": "aiomqtt.client.ProtocolVersion.V31",
    "يومقت_كلينت_بروتوكول_فيرسيون_V311": "aiomqtt.client.ProtocolVersion.V311",
    "يومقت_كلينت_بروتوكول_فيرسيون_V5": "aiomqtt.client.ProtocolVersion.V5",
}

IMPORT_MODULES = ['aiomqtt', 'aiomqtt.client', 'aiomqtt.exceptions', 'aiomqtt.message', 'aiomqtt.topic']
IMPORT_CHECK = r"(?<![\w.])(?:aiomqtt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOMQTT_HELP = [
    "# aiomqtt - مكتبة aiomqtt للغة APL",
]

_AIOMQTT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiomqtt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOMQTT_CONSTS:
        return AIOMQTT_CONSTS[word]
    if word in AIOMQTT_FUNCS:
        return AIOMQTT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOMQTT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOMQTT_TOKEN.sub(_aiomqtt_replace, text)
