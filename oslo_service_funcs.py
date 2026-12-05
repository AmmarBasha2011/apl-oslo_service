"""مولّد تلقائياً — مكتبة oslo_service لـ APL.

مكتبة oslo_service للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_service، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_SERVICE_FUNCS = {
    "وسلو_سيرفيك_باكيند_أساس_أساس_باكيند": "oslo_service.backend.base.BaseBackend",
    "وسلو_سيرفيك_باكيند_أساس_أساس_باكيند_جلب_سيرفيك_كومبونينتس": "oslo_service.backend.base.BaseBackend.get_service_components",
    "وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس": "oslo_service.backend.base.ServiceBase",
    "وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_إيقاف": "oslo_service.backend.base.ServiceBase.stop",
    "وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_انتظار": "oslo_service.backend.base.ServiceBase.wait",
    "وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_بدء": "oslo_service.backend.base.ServiceBase.start",
    "وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_ريسيت": "oslo_service.backend.base.ServiceBase.reset",
    "وسلو_سيرفيك_باكيند_أساس_كومبونينت_ريجيستري": "oslo_service.backend.base.ComponentRegistry",
    "وسلو_سيرفيك_باكيند_باكيند_نوع": "oslo_service.backend.BackendType",
    "وسلو_سيرفيك_باكيند_جلب_باكيند": "oslo_service.backend.get_backend",
    "وسلو_سيرفيك_باكيند_جلب_باكيند_نوع": "oslo_service.backend.get_backend_type",
    "وسلو_سيرفيك_باكيند_جلب_كومبونينت": "oslo_service.backend.get_component",
    "وسلو_سيرفيك_باكيند_ريجيستير_باكيند_افتراضي_هوك": "oslo_service.backend.register_backend_default_hook",
    "وسلو_سيرفيك_باكيند_يكسيبتيونس_باكيند_الريدي_سيليكتيد": "oslo_service.backend.exceptions.BackendAlreadySelected",
    "وسلو_سيرفيك_باكيند_يكسيبتيونس_باكيند_كومبونينت_نوت_افيلابل": "oslo_service.backend.exceptions.BackendComponentNotAvailable",
    "وسلو_سيرفيك_باكيند_يكسيبتيونس_ونسوبورتيد_باكيند_خطأ": "oslo_service.backend.exceptions.UnsupportedBackendError",
    "وسلو_سيرفيك_باكيند_ينيت_باكيند": "oslo_service.backend.init_backend",
    "وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسك": "oslo_service.periodic_task.periodic_task",
    "وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس": "oslo_service.periodic_task.PeriodicTasks",
    "وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس_أضف_بيريوديك_تاسك": "oslo_service.periodic_task.PeriodicTasks.add_periodic_task",
    "وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس_شغّل_بيريوديك_تاسكس": "oslo_service.periodic_task.PeriodicTasks.run_periodic_tasks",
    "وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس_شغّل_بيريوديك_تاسكس_ين_باراليل": "oslo_service.periodic_task.PeriodicTasks.run_periodic_tasks_in_parallel",
    "وسلو_سيرفيك_بيريوديك_تاسك_قائمة_وبتس": "oslo_service.periodic_task.list_opts",
    "وسلو_سيرفيك_بيريوديك_تاسك_ينفاليد_بيريوديك_تاسك_ارج": "oslo_service.periodic_task.InvalidPeriodicTaskArg",
    "وسلو_سيرفيك_سلوتيلس_ريجيستير_وبتس": "oslo_service.sslutils.register_opts",
    "وسلو_سيرفيك_سلوتيلس_قائمة_وبتس": "oslo_service.sslutils.list_opts",
    "وسلو_سيرفيك_سلوتيلس_هل_ينابليد": "oslo_service.sslutils.is_enabled",
    "وسلو_سيرفيك_سلوتيلس_وراب": "oslo_service.sslutils.wrap",
    "وسلو_سيرفيك_سيستيمد_نوتيفي": "oslo_service.systemd.notify",
    "وسلو_سيرفيك_سيستيمد_نوتيفي_ونك": "oslo_service.systemd.notify_once",
    "وسلو_سيرفيك_سيستيمد_ونريدي": "oslo_service.systemd.onready",
    "وسلو_سيرفيك_فيكستور_نوم_فيكستور": "oslo_service.fixture.SleepFixture",
    "وسلو_سيرفيك_وبتس_ريجيستير_سيرفيك_وبتس": "oslo_service.opts.register_service_opts",
    "وسلو_سيرفيك_وبتس_ضبط_سيرفيك_وبتس_ديفاولتس": "oslo_service.opts.set_service_opts_defaults",
    "وسلو_سيرفيك_وبتس_قائمة_بيريوديك_تاسك_وبتس": "oslo_service.opts.list_periodic_task_opts",
    "وسلو_سيرفيك_وبتس_قائمة_سل_وبتس": "oslo_service.opts.list_ssl_opts",
    "وسلو_سيرفيك_وبتس_قائمة_سيرفيك_وبتس": "oslo_service.opts.list_service_opts",
    "وسلو_سيرفيك_وبتس_قائمة_وسجي_وبتس": "oslo_service.opts.list_wsgi_opts",
}

OSLO_SERVICE_CONSTS = {
    "وسلو_سيرفيك_باكيند_TYPE_تشيكينج": "oslo_service.backend.TYPE_CHECKING",
    "وسلو_سيرفيك_بيريوديك_تاسك_افتراضي_ينتيرفال": "oslo_service.periodic_task.DEFAULT_INTERVAL",
}

IMPORT_MODULES = ['oslo_service', 'oslo_service.backend', 'oslo_service.backend.base', 'oslo_service.backend.exceptions', 'oslo_service.fixture', 'oslo_service.opts', 'oslo_service.periodic_task', 'oslo_service.sslutils', 'oslo_service.systemd']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_service)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_SERVICE_HELP = [
    "# oslo_service - مكتبة oslo_service للغة APL",
]

_OSLO_SERVICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_service_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_SERVICE_CONSTS:
        return OSLO_SERVICE_CONSTS[word]
    if word in OSLO_SERVICE_FUNCS:
        return OSLO_SERVICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_SERVICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_SERVICE_TOKEN.sub(_oslo_service_replace, text)
