"""مولّد تلقائياً — مكتبة robotframework_seleniumtestability لـ APL.

مكتبة SeleniumTestability للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية SeleniumTestability، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTFRAMEWORK_SELENIUMTESTABILITY_FUNCS = {
    "سيلينيوم_تيستابيليتي_أنواع_هل_فيريفوكس": "SeleniumTestability.types.is_firefox",
    "سيلينيوم_تيستابيليتي_بلوجين_سجل_غلاف": "SeleniumTestability.plugin.log_wrapper",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي": "SeleniumTestability.plugin.SeleniumTestability",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_أضف_اوثينتيكاتيون": "SeleniumTestability.plugin.SeleniumTestability.add_authentication",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_احذف_ستوراج_عنصر": "SeleniumTestability.plugin.SeleniumTestability.remove_storage_item",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_امسح_ستوراج": "SeleniumTestability.plugin.SeleniumTestability.clear_storage",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_انتظار_فور_تيستابيليتي_ريدي": "SeleniumTestability.plugin.SeleniumTestability.wait_for_testability_ready",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_انتظار_فور_دوكومينت_ريدي": "SeleniumTestability.plugin.SeleniumTestability.wait_for_document_ready",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_توجل_يليمينت_فيسيبيليتي": "SeleniumTestability.plugin.SeleniumTestability.toggle_element_visibility",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_افتراضي_كابابيليتيس": "SeleniumTestability.plugin.SeleniumTestability.get_default_capabilities",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_تيستابيليتي_خطأ_عند_مهلة": "SeleniumTestability.plugin.SeleniumTestability.get_testability_error_on_timeout",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_تيستابيليتي_مهلة": "SeleniumTestability.plugin.SeleniumTestability.get_testability_timeout",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_ستوراج_طول": "SeleniumTestability.plugin.SeleniumTestability.get_storage_length",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_ستوراج_عنصر": "SeleniumTestability.plugin.SeleniumTestability.get_storage_item",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_ستوراج_مفاتيح": "SeleniumTestability.plugin.SeleniumTestability.get_storage_keys",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_سجل": "SeleniumTestability.plugin.SeleniumTestability.get_log",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_بروتوكول": "SeleniumTestability.plugin.SeleniumTestability.get_location_protocol",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_بورت": "SeleniumTestability.plugin.SeleniumTestability.get_location_port",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_سيرتش": "SeleniumTestability.plugin.SeleniumTestability.get_location_search",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_هاش": "SeleniumTestability.plugin.SeleniumTestability.get_location_hash",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_هريف": "SeleniumTestability.plugin.SeleniumTestability.get_location_href",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_هوست": "SeleniumTestability.plugin.SeleniumTestability.get_location_host",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_هوستنام": "SeleniumTestability.plugin.SeleniumTestability.get_location_hostname",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_لوكاتيون_وريجين": "SeleniumTestability.plugin.SeleniumTestability.get_location_origin",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_اب_كود_اسم": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_appCodeName",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_ابفيرسيون": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_appversion",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_ابنام": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_appname",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_بلاتفورم": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_platform",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_ضرب": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_product",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_كوكينابليد": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_cookieenabled",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_لانجواج": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_language",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_وسيراجينت": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_useragent",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_نافيجاتور_ونلين": "SeleniumTestability.plugin.SeleniumTestability.get_navigator_online",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جلب_ويبيليمينت_عند": "SeleniumTestability.plugin.SeleniumTestability.get_webelement_at",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_جينيرات_فيريفوكس_بروفيل": "SeleniumTestability.plugin.SeleniumTestability.generate_firefox_profile",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_دراج_اند_أسقط": "SeleniumTestability.plugin.SeleniumTestability.drag_and_drop",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ديسابل_تيستابيليتي_اوتوماتيك_انتظار": "SeleniumTestability.plugin.SeleniumTestability.disable_testability_automatic_wait",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ديسابل_تيستابيليتي_اوتوماتيك_ينجيكتيون": "SeleniumTestability.plugin.SeleniumTestability.disable_testability_automatic_injection",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_سكرول_إلى_بوتوم": "SeleniumTestability.plugin.SeleniumTestability.scroll_to_bottom",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_سكرول_إلى_توب": "SeleniumTestability.plugin.SeleniumTestability.scroll_to_top",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_شو_يليمينت": "SeleniumTestability.plugin.SeleniumTestability.show_element",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_تيستابيليتي_إعداد": "SeleniumTestability.plugin.SeleniumTestability.set_testability_config",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_تيستابيليتي_اوتوماتيك_انتظار": "SeleniumTestability.plugin.SeleniumTestability.set_testability_automatic_wait",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_تيستابيليتي_اوتوماتيك_ينجيكتيون": "SeleniumTestability.plugin.SeleniumTestability.set_testability_automatic_injection",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_تيستابيليتي_خطأ_عند_مهلة": "SeleniumTestability.plugin.SeleniumTestability.set_testability_error_on_timeout",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_تيستابيليتي_مهلة": "SeleniumTestability.plugin.SeleniumTestability.set_testability_timeout",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_ستوراج_عنصر": "SeleniumTestability.plugin.SeleniumTestability.set_storage_item",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ضبط_يليمينت_اتريبوت": "SeleniumTestability.plugin.SeleniumTestability.set_element_attribute",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_قسّم_ورل_إلى_هوست_اند_مسار": "SeleniumTestability.plugin.SeleniumTestability.split_url_to_host_and_path",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_كوكيس_إلى_قاموس": "SeleniumTestability.plugin.SeleniumTestability.cookies_to_dict",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_هل_تيستابيليتي_ينستاليد": "SeleniumTestability.plugin.SeleniumTestability.is_testability_installed",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_هل_يليمينت_بلوكيد": "SeleniumTestability.plugin.SeleniumTestability.is_element_blocked",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_هيد_يليمينت": "SeleniumTestability.plugin.SeleniumTestability.hide_element",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_يليمينت_شاولد_بي_بلوكيد": "SeleniumTestability.plugin.SeleniumTestability.element_should_be_blocked",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_يليمينت_شاولد_نوت_بي_بلوكيد": "SeleniumTestability.plugin.SeleniumTestability.element_should_not_be_blocked",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_يمين_كليك_يليمينت": "SeleniumTestability.plugin.SeleniumTestability.right_click_element",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ينابل_تيستابيليتي_اوتوماتيك_انتظار": "SeleniumTestability.plugin.SeleniumTestability.enable_testability_automatic_wait",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ينابل_تيستابيليتي_اوتوماتيك_ينجيكتيون": "SeleniumTestability.plugin.SeleniumTestability.enable_testability_automatic_injection",
    "سيلينيوم_تيستابيليتي_بلوجين_سيلينيوم_تيستابيليتي_ينسترومينت_بروسير": "SeleniumTestability.plugin.SeleniumTestability.instrument_browser",
    "سيلينيوم_تيستابيليتي_لوجير_ارجستر": "SeleniumTestability.logger.argstr",
    "سيلينيوم_تيستابيليتي_لوجير_كوارجستر": "SeleniumTestability.logger.kwargstr",
    "سيلينيوم_تيستابيليتي_ليستينير_اوتو_ينجيكتيون": "SeleniumTestability.listener.auto_injection",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير": "SeleniumTestability.listener.TestabilityListener",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_أغلق": "SeleniumTestability.listener.TestabilityListener.after_close",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_تشانج_قيمة_من": "SeleniumTestability.listener.TestabilityListener.after_change_value_of",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_جد": "SeleniumTestability.listener.TestabilityListener.after_find",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_كليك": "SeleniumTestability.listener.TestabilityListener.after_click",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_كويت": "SeleniumTestability.listener.TestabilityListener.after_quit",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_نافيجات_إلى": "SeleniumTestability.listener.TestabilityListener.after_navigate_to",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_نافيجات_باك": "SeleniumTestability.listener.TestabilityListener.after_navigate_back",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_نافيجات_فوروارد": "SeleniumTestability.listener.TestabilityListener.after_navigate_forward",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_بعد_يكسيكوت_سكريبت": "SeleniumTestability.listener.TestabilityListener.after_execute_script",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_عند_استثناء": "SeleniumTestability.listener.TestabilityListener.on_exception",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_أغلق": "SeleniumTestability.listener.TestabilityListener.before_close",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_تشانج_قيمة_من": "SeleniumTestability.listener.TestabilityListener.before_change_value_of",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_جد": "SeleniumTestability.listener.TestabilityListener.before_find",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_كليك": "SeleniumTestability.listener.TestabilityListener.before_click",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_كويت": "SeleniumTestability.listener.TestabilityListener.before_quit",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_نافيجات_إلى": "SeleniumTestability.listener.TestabilityListener.before_navigate_to",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_نافيجات_باك": "SeleniumTestability.listener.TestabilityListener.before_navigate_back",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_نافيجات_فوروارد": "SeleniumTestability.listener.TestabilityListener.before_navigate_forward",
    "سيلينيوم_تيستابيليتي_ليستينير_تيستابيليتي_ليستينير_قبل_يكسيكوت_سكريبت": "SeleniumTestability.listener.TestabilityListener.before_execute_script",
    "سيلينيوم_تيستابيليتي_ليستينير_سجل_غلاف": "SeleniumTestability.listener.log_wrapper",
}

ROBOTFRAMEWORK_SELENIUMTESTABILITY_CONSTS = {
}

IMPORT_MODULES = ['SeleniumTestability', 'SeleniumTestability.listener', 'SeleniumTestability.logger', 'SeleniumTestability.plugin', 'SeleniumTestability.types']
IMPORT_CHECK = r"(?<![\w.])(?:SeleniumTestability)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTFRAMEWORK_SELENIUMTESTABILITY_HELP = [
    "# robotframework_seleniumtestability - مكتبة SeleniumTestability للغة APL",
]

_ROBOTFRAMEWORK_SELENIUMTESTABILITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotframework_seleniumtestability_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTFRAMEWORK_SELENIUMTESTABILITY_CONSTS:
        return ROBOTFRAMEWORK_SELENIUMTESTABILITY_CONSTS[word]
    if word in ROBOTFRAMEWORK_SELENIUMTESTABILITY_FUNCS:
        return ROBOTFRAMEWORK_SELENIUMTESTABILITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTFRAMEWORK_SELENIUMTESTABILITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTFRAMEWORK_SELENIUMTESTABILITY_TOKEN.sub(_robotframework_seleniumtestability_replace, text)
