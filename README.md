# مكتبة oslo_service للغة APL

مكتبة oslo_service للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_service`.

## التثبيت

```
عمار مكتبة تحميل oslo_service
```

أو من داخل مشروعك:

```apl
استورد oslo_service
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslo_service`، فلازم تكون متسطبة:

```
pip install oslo.service
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 38، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلو_سيرفيك_باكيند_أساس_أساس_باكيند` | `oslo_service.backend.base.BaseBackend` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_أساس_باكيند_جلب_سيرفيك_كومبونينتس` | `oslo_service.backend.base.BaseBackend.get_service_components` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس` | `oslo_service.backend.base.ServiceBase` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_إيقاف` | `oslo_service.backend.base.ServiceBase.stop` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_انتظار` | `oslo_service.backend.base.ServiceBase.wait` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_بدء` | `oslo_service.backend.base.ServiceBase.start` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_سيرفيك_أساس_ريسيت` | `oslo_service.backend.base.ServiceBase.reset` | دالة |
| `وسلو_سيرفيك_باكيند_أساس_كومبونينت_ريجيستري` | `oslo_service.backend.base.ComponentRegistry` | دالة |
| `وسلو_سيرفيك_باكيند_باكيند_نوع` | `oslo_service.backend.BackendType` | دالة |
| `وسلو_سيرفيك_باكيند_جلب_باكيند` | `oslo_service.backend.get_backend` | دالة |
| `وسلو_سيرفيك_باكيند_جلب_باكيند_نوع` | `oslo_service.backend.get_backend_type` | دالة |
| `وسلو_سيرفيك_باكيند_جلب_كومبونينت` | `oslo_service.backend.get_component` | دالة |
| `وسلو_سيرفيك_باكيند_ريجيستير_باكيند_افتراضي_هوك` | `oslo_service.backend.register_backend_default_hook` | دالة |
| `وسلو_سيرفيك_باكيند_يكسيبتيونس_باكيند_الريدي_سيليكتيد` | `oslo_service.backend.exceptions.BackendAlreadySelected` | دالة |
| `وسلو_سيرفيك_باكيند_يكسيبتيونس_باكيند_كومبونينت_نوت_افيلابل` | `oslo_service.backend.exceptions.BackendComponentNotAvailable` | دالة |
| `وسلو_سيرفيك_باكيند_يكسيبتيونس_ونسوبورتيد_باكيند_خطأ` | `oslo_service.backend.exceptions.UnsupportedBackendError` | دالة |
| `وسلو_سيرفيك_باكيند_ينيت_باكيند` | `oslo_service.backend.init_backend` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسك` | `oslo_service.periodic_task.periodic_task` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس` | `oslo_service.periodic_task.PeriodicTasks` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس_أضف_بيريوديك_تاسك` | `oslo_service.periodic_task.PeriodicTasks.add_periodic_task` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس_شغّل_بيريوديك_تاسكس` | `oslo_service.periodic_task.PeriodicTasks.run_periodic_tasks` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_بيريوديك_تاسكس_شغّل_بيريوديك_تاسكس_ين_باراليل` | `oslo_service.periodic_task.PeriodicTasks.run_periodic_tasks_in_parallel` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_قائمة_وبتس` | `oslo_service.periodic_task.list_opts` | دالة |
| `وسلو_سيرفيك_بيريوديك_تاسك_ينفاليد_بيريوديك_تاسك_ارج` | `oslo_service.periodic_task.InvalidPeriodicTaskArg` | دالة |
| `وسلو_سيرفيك_سلوتيلس_ريجيستير_وبتس` | `oslo_service.sslutils.register_opts` | دالة |
| `وسلو_سيرفيك_سلوتيلس_قائمة_وبتس` | `oslo_service.sslutils.list_opts` | دالة |
| `وسلو_سيرفيك_سلوتيلس_هل_ينابليد` | `oslo_service.sslutils.is_enabled` | دالة |
| `وسلو_سيرفيك_سلوتيلس_وراب` | `oslo_service.sslutils.wrap` | دالة |
| `وسلو_سيرفيك_سيستيمد_نوتيفي` | `oslo_service.systemd.notify` | دالة |
| `وسلو_سيرفيك_سيستيمد_نوتيفي_ونك` | `oslo_service.systemd.notify_once` | دالة |
| `وسلو_سيرفيك_سيستيمد_ونريدي` | `oslo_service.systemd.onready` | دالة |
| `وسلو_سيرفيك_فيكستور_نوم_فيكستور` | `oslo_service.fixture.SleepFixture` | دالة |
| `وسلو_سيرفيك_وبتس_ريجيستير_سيرفيك_وبتس` | `oslo_service.opts.register_service_opts` | دالة |
| `وسلو_سيرفيك_وبتس_ضبط_سيرفيك_وبتس_ديفاولتس` | `oslo_service.opts.set_service_opts_defaults` | دالة |
| `وسلو_سيرفيك_وبتس_قائمة_بيريوديك_تاسك_وبتس` | `oslo_service.opts.list_periodic_task_opts` | دالة |
| `وسلو_سيرفيك_وبتس_قائمة_سل_وبتس` | `oslo_service.opts.list_ssl_opts` | دالة |
| `وسلو_سيرفيك_وبتس_قائمة_سيرفيك_وبتس` | `oslo_service.opts.list_service_opts` | دالة |
| `وسلو_سيرفيك_وبتس_قائمة_وسجي_وبتس` | `oslo_service.opts.list_wsgi_opts` | دالة |
| `وسلو_سيرفيك_باكيند_TYPE_تشيكينج` | `oslo_service.backend.TYPE_CHECKING` | ثابت |
| `وسلو_سيرفيك_بيريوديك_تاسك_افتراضي_ينتيرفال` | `oslo_service.periodic_task.DEFAULT_INTERVAL` | ثابت |
