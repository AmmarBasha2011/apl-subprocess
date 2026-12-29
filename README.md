Last updated: 2026-12-02

# مكتبة subprocess للغة APL

كلمات عربية إضافية للغة APL (subprocess).

## التثبيت

```
عمار مكتبة تحميل subprocess
```

أو من داخل مشروعك:

```apl
استورد subprocess
```

## الاستخدام

المكتبة مكتوبة بـ Python القياسي بس، مفيش أي حزمة خارجية.

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `عملية` | `subprocess.run` | دالة |
| `حجة_أوامر` | `args` | دالة |
| `قشرة` | `shell` | دالة |
| `انتظر_أوامر` | `timeout` | دالة |
| `ترميز_أوامر` | `encoding` | دالة |
| `ترميز_خطأ` | `errors` | دالة |
| `مدخل` | `stdin` | دالة |
| `مخرج` | `stdout` | دالة |
| `خطأ_أوامر` | `stderr` | دالة |
| `دليل` | `cwd` | دالة |
| `متغيرات_بيئة` | `env` | دالة |
| `تجميع_مخرج` | `text` | دالة |
| `كائن_ثنائي` | `text` | دالة |
| `التقاط` | `capture_output` | دالة |
| `مدخل_نصي` | `input` | دالة |
| `اتصل_أوامر` | `process.communicate` | دالة |
| `أرسل` | `process.communicate` | دالة |
| `انتظر_إنهاء` | `process.wait` | دالة |
| `ألغى_أوامر` | `process.terminate` | دالة |
| `اقتل` | `process.kill` | دالة |
| `أرسل_إشارة` | `process.send_signal` | دالة |
| `إشارة_أوامر` | `process.send_signal` | دالة |
| `رمز_العودة` | `process.returncode` | دالة |
| `pid` | `process.pid` | دالة |
| `معرف` | `process.pid` | دالة |
| `SIGTERM` | `signal.SIGTERM` | دالة |
| `SIGKILL` | `signal.SIGKILL` | دالة |
| `SIGINT` | `signal.SIGINT` | دالة |
| `PIPE` | `subprocess.PIPE` | دالة |
| `STDOUT` | `subprocess.STDOUT` | دالة |
| `DEVNULL` | `subprocess.DEVNULL` | دالة |
| `CreationFlags` | `creationflags` | دالة |
| `تم_إنهاء` | `process.poll` | دالة |
| `انتهى` | `process.poll` | دالة |
| `نشط_أوامر` | `process.poll` | دالة |
| `CalledProcessError` | `subprocess.CalledProcessError` | دالة |
| `ExpiredTimeout` | `subprocess.TimeoutExpired` | دالة |
| `FileNotFoundError` | `FileNotFoundError` | دالة |
| `تحويل_أوامر` | `stderr_to_stdout` | دالة |
| `دمج` | `merge_outputs` | دالة |
| `universal_newlines` | `text` | دالة |
| `creationflags` | `creationflags` | دالة |
| `close_fds` | `close_fds` | دالة |
| `preexec_fn` | `preexec_fn` | دالة |
| `startupinfo` | `startupinfo` | دالة |
| `restore_signals` | `restore_signals` | دالة |
| `start_new_session` | `start_new_session` | دالة |
| `group` | `group` | دالة |
| `extra_groups` | `extra_groups` | دالة |
| `user` | `user` | دالة |
| `umask` | `umask` | دالة |
| `process_group` | `process_group` | دالة |
| `stdin` | `stdin` | دالة |
| `stdout` | `stdout` | دالة |
| `stderr` | `stderr` | دالة |
| `خرج_معياري_أوامر` | `stdout` | دالة |
| `خطأ_معياري_أوامر` | `stderr` | دالة |
| `دخرج_وخطأ` | `stdout_and_stderr` | دالة |
| `نجاح_أوامر` | `returncode == 0` | دالة |
| `فشل_أوامر` | `returncode != 0` | دالة |
| `رمز_نجاح` | `0` | دالة |
| `عمليات_فرعية` | `subprocess` | دالة |
| `Popen` | `subprocess.Popen` | دالة |
| `call` | `subprocess.call` | دالة |
| `getoutput` | `subprocess.getoutput` | دالة |
| `getstatusoutput` | `subprocess.getstatusoutput` | دالة |
| `أنشئ_عملية_أوامر` | `subprocess.Popen` | دالة |
| `نفذ_أوامر` | `subprocess.run` | دالة |

## الملفات

- `apl-library.json` — إعدادات المكتبة اللي مدير الحزم بيقراها.
- `subprocess_funcs.py` — كود المكتبة.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي وحدات من مكتبة Python القياسية، والحقوق هناك لمؤسسة Python وبرخصة PSF.
