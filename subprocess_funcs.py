"""
APL - Subprocess Library
Full subprocess wrapper with Arabic keywords
"""

SUBPROCESS_FUNCS = {
    # الإنشاء الأساسي
    "عملية": "subprocess.run",
    
    # العملية الأساسية
    
    # الخصائص
    
    # العمليات
    "اتصل_أوامر": "process.communicate",
    "أرسل": "process.communicate",
    "انتظر_إنهاء": "process.wait",
    "ألغى_أوامر": "process.terminate",
    "اقتل": "process.kill",
    "أرسل_إشارة": "process.send_signal",
    "إشارة_أوامر": "process.send_signal",
    
    # الإشارات
    
    # الأجهزة
    
    # الخصائص الخاصة
    
    # التحقق
    "تم_إنهاء": "process.poll",
    "انتهى": "process.poll",
    "نشط_أوامر": "process.poll",
    
    # الأخطاء
    "CalledProcessError": "subprocess.CalledProcessError",
    "ExpiredTimeout": "subprocess.TimeoutExpired",
    "FileNotFoundError": "FileNotFoundError",
    
    # التوجيه
    
    # الخصائص الإضافية
    
    # المدخلات
    
    # المخرجات
    
    # التحقق من الحالة
    
    # إدارة العمليات
    "Popen": "subprocess.Popen",
    "call": "subprocess.call",
    "getoutput": "subprocess.getoutput",
    "getstatusoutput": "subprocess.getstatusoutput",
    "أنشئ_عملية_أوامر": "subprocess.Popen",
    "نفذ_أوامر": "subprocess.run",
    "ناتج_أوامر": "subprocess.check_output",
    "تحقق_أوامر": "subprocess.check_call",
}

SUBPROCESS_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(SUBPROCESS_FUNCS.keys(), key=len, reverse=True)) + r")\s*\("

SUBPROCESS_HELP = [
    "# === الإنشاء ===",
    "أنشئ_عملية_أوامر(أمر)        - تشغيل أمر",
    "عملية(أمر)              - عملية (مختصر)",
    "نفذ_أوامر(أمر)                - تنفيذ أمر",
    "ناتج_أوامر(أمر)               - مخرجات الأمر (check_output)",
    "تحقق_أوامر(أمر)               - تشغيل مع فحص النجاح (check_call)",
    "# === التنفيذ ===",
    "اتصل_أوامر()                  - تواصل مع العملية",
    "انتظر_إنهاء()            - انتظار الإنهاء",
    "ألغى_أوامر()                  - إنهاء العملية",
    "اقتل()                  - قتل العملية",
    "أرسل_إشارة(إشارة_أوامر)       - إرسال إشارة_أوامر",
    "# === الحالة ===",
    "تم_إنهاء()              - هل انتهت العملية",
]

IMPORT_NAME = "subprocess"
IMPORT_CHECK = r"subprocess\."
IMPORT_STATEMENT = "import subprocess"
