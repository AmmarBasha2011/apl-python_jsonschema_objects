"""مولّد تلقائياً — مكتبة python_jsonschema_objects لـ APL.

مكتبة python_jsonschema_objects للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية python_jsonschema_objects، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_JSONSCHEMA_OBJECTS_FUNCS = {
    "بيثون_جسونستشيما_وبجيكتس_باتيرن_بروبيرتيس_باتيرن_ديف": "python_jsonschema_objects.pattern_properties.PatternDef",
    "بيثون_جسونستشيما_وبجيكتس_باتيرن_بروبيرتيس_يكستينسيبل_فاليداتور": "python_jsonschema_objects.pattern_properties.ExtensibleValidator",
    "بيثون_جسونستشيما_وبجيكتس_باتيرن_بروبيرتيس_يكستينسيبل_فاليداتور_ينستانتيات": "python_jsonschema_objects.pattern_properties.ExtensibleValidator.instantiate",
    "بيثون_جسونستشيما_وبجيكتس_ديسكريبتورس_اتريبوت_ديسكريبتور": "python_jsonschema_objects.descriptors.AttributeDescriptor",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف": "python_jsonschema_objects.wrapper_types.ArrayWrapper",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_أدرج": "python_jsonschema_objects.wrapper_types.ArrayWrapper.insert",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_إنشاء": "python_jsonschema_objects.wrapper_types.ArrayWrapper.create",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_سيرياليز": "python_jsonschema_objects.wrapper_types.ArrayWrapper.serialize",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_فاليدات": "python_jsonschema_objects.wrapper_types.ArrayWrapper.validate",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_فاليدات_طول": "python_jsonschema_objects.wrapper_types.ArrayWrapper.validate_length",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_فاليدات_عناصر": "python_jsonschema_objects.wrapper_types.ArrayWrapper.validate_items",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_فاليدات_ونيكوينيس": "python_jsonschema_objects.wrapper_types.ArrayWrapper.validate_uniqueness",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_فروم_جسون": "python_jsonschema_objects.wrapper_types.ArrayWrapper.from_json",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_فور_جسون": "python_jsonschema_objects.wrapper_types.ArrayWrapper.for_json",
    "بيثون_جسونستشيما_وبجيكتس_غلاف_أنواع_اري_غلاف_مارك_ور_ريفاليدات": "python_jsonschema_objects.wrapper_types.ArrayWrapper.mark_or_revalidate",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_أدنى_طول": "python_jsonschema_objects.validators.minLength",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_أقصى_طول": "python_jsonschema_objects.validators.maxLength",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_باتيرن": "python_jsonschema_objects.validators.pattern",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_اري_نوع": "python_jsonschema_objects.validators.check_array_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_بولين_نوع": "python_jsonschema_objects.validators.check_boolean_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_رقم_نوع": "python_jsonschema_objects.validators.check_number_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_نص_نوع": "python_jsonschema_objects.validators.check_string_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_نوع": "python_jsonschema_objects.validators.check_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_نول_نوع": "python_jsonschema_objects.validators.check_null_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_وبجيكت_نوع": "python_jsonschema_objects.validators.check_object_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_تشيك_ينتيجير_نوع": "python_jsonschema_objects.validators.check_integer_type",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_فاليداتور_ريجيستري": "python_jsonschema_objects.validators.ValidatorRegistry",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_فاليداتور_ريجيستري_ريجيستير": "python_jsonschema_objects.validators.ValidatorRegistry.register",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_فاليداتيون_خطأ": "python_jsonschema_objects.validators.ValidationError",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_فورمات": "python_jsonschema_objects.validators.format",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_كونست": "python_jsonschema_objects.validators.const",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_ماكسيموم": "python_jsonschema_objects.validators.maximum",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_مولتيبل_من": "python_jsonschema_objects.validators.multipleOf",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_مينيموم": "python_jsonschema_objects.validators.minimum",
    "بيثون_جسونستشيما_وبجيكتس_فاليداتورس_ينوم": "python_jsonschema_objects.validators.enum",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس": "python_jsonschema_objects.classbuilder.ProtocolBase",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_اس_قاموس": "python_jsonschema_objects.classbuilder.ProtocolBase.as_dict",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_بروبينفو": "python_jsonschema_objects.classbuilder.ProtocolBase.propinfo",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_سيرياليز": "python_jsonschema_objects.classbuilder.ProtocolBase.serialize",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_فاليدات": "python_jsonschema_objects.classbuilder.ProtocolBase.validate",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_فروم_جسون": "python_jsonschema_objects.classbuilder.ProtocolBase.from_json",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_فور_جسون": "python_jsonschema_objects.classbuilder.ProtocolBase.for_json",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_بروتوكول_أساس_ميسينج_بروبيرتي_ناميس": "python_jsonschema_objects.classbuilder.ProtocolBase.missing_property_names",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_كلاس_بويلدير": "python_jsonschema_objects.classbuilder.ClassBuilder",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_كلاس_بويلدير_خيارات": "python_jsonschema_objects.classbuilder.ClassBuilderOptions",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_كلاس_بويلدير_ريسولف_نوع": "python_jsonschema_objects.classbuilder.ClassBuilder.resolve_type",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_كلاس_بويلدير_كونستروكت": "python_jsonschema_objects.classbuilder.ClassBuilder.construct",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_كلاس_بويلدير_كونستروكت_وبجيكتس": "python_jsonschema_objects.classbuilder.ClassBuilder.construct_objects",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_كلاس_بويلدير_يكسباند_ريفيرينسيس": "python_jsonschema_objects.classbuilder.ClassBuilder.expand_references",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_ماك_بروبيرتي": "python_jsonschema_objects.classbuilder.make_property",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_نوع_بروكسي": "python_jsonschema_objects.classbuilder.TypeProxy",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_نوع_بروكسي_فروم_جسون": "python_jsonschema_objects.classbuilder.TypeProxy.from_json",
    "بيثون_جسونستشيما_وبجيكتس_كلاسبويلدير_نوع_ريف": "python_jsonschema_objects.classbuilder.TypeRef",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ديسباتش_إلى_قيمة": "python_jsonschema_objects.literals.dispatch_to_value",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة": "python_jsonschema_objects.literals.LiteralValue",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_اس_قاموس": "python_jsonschema_objects.literals.LiteralValue.as_dict",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_افتراضي": "python_jsonschema_objects.literals.LiteralValue.default",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_بروبينفو": "python_jsonschema_objects.literals.LiteralValue.propinfo",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_سيرياليز": "python_jsonschema_objects.literals.LiteralValue.serialize",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_فاليدات": "python_jsonschema_objects.literals.LiteralValue.validate",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_فور_جسون": "python_jsonschema_objects.literals.LiteralValue.for_json",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ليتيرال_قيمة_كونست": "python_jsonschema_objects.literals.LiteralValue.const",
    "بيثون_جسونستشيما_وبجيكتس_ليتيرالس_ماك_ليتيرال": "python_jsonschema_objects.literals.MakeLiteral",
    "بيثون_جسونستشيما_وبجيكتس_ماركدون_سوبورت_سبيسيال_فينسيد_كود_يكستينسيون": "python_jsonschema_objects.markdown_support.SpecialFencedCodeExtension",
    "بيثون_جسونستشيما_وبجيكتس_ماركدون_سوبورت_سبيسيال_فينسيد_كود_يكستينسيون_مدّد_ماركدون": "python_jsonschema_objects.markdown_support.SpecialFencedCodeExtension.extendMarkdown",
    "بيثون_جسونستشيما_وبجيكتس_ماركدون_سوبورت_سبيسيال_فينك_بريبروسيسور": "python_jsonschema_objects.markdown_support.SpecialFencePreprocessor",
    "بيثون_جسونستشيما_وبجيكتس_ماركدون_سوبورت_سبيسيال_فينك_بريبروسيسور_شغّل": "python_jsonschema_objects.markdown_support.SpecialFencePreprocessor.run",
    "بيثون_جسونستشيما_وبجيكتس_ماركدون_سوبورت_يكستراكت_كود_بلوكس": "python_jsonschema_objects.markdown_support.extract_code_blocks",
    "بيثون_جسونستشيما_وبجيكتس_وبجيكت_بويلدير": "python_jsonschema_objects.ObjectBuilder",
    "بيثون_جسونستشيما_وبجيكتس_وبجيكت_بويلدير_بويلد_كلاسيس": "python_jsonschema_objects.ObjectBuilder.build_classes",
    "بيثون_جسونستشيما_وبجيكتس_وبجيكت_بويلدير_جلب_كلاس": "python_jsonschema_objects.ObjectBuilder.get_class",
    "بيثون_جسونستشيما_وبجيكتس_وبجيكت_بويلدير_ريلاتيف_ملف_ريسولفير": "python_jsonschema_objects.ObjectBuilder.relative_file_resolver",
    "بيثون_جسونستشيما_وبجيكتس_وبجيكت_بويلدير_فاليدات": "python_jsonschema_objects.ObjectBuilder.validate",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_اس_ناميسباك": "python_jsonschema_objects.util.as_namespace",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_بروبميرج": "python_jsonschema_objects.util.propmerge",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_بروتوكول_JSON_ينكودير": "python_jsonschema_objects.util.ProtocolJSONEncoder",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_بروتوكول_JSON_ينكودير_افتراضي": "python_jsonschema_objects.util.ProtocolJSONEncoder.default",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ريسولف_ريف_وري": "python_jsonschema_objects.util.resolve_ref_uri",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ساف_يسوبكلاس": "python_jsonschema_objects.util.safe_issubclass",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_كسول_فورمات": "python_jsonschema_objects.util.lazy_format",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك": "python_jsonschema_objects.util.Namespace",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_جيتاتر": "python_jsonschema_objects.util.Namespace.getattr",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_ديلاتر": "python_jsonschema_objects.util.Namespace.delattr",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_سيتاتر": "python_jsonschema_objects.util.Namespace.setattr",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_فروم_تسلسل": "python_jsonschema_objects.util.Namespace.from_sequence",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_فروم_مابينج": "python_jsonschema_objects.util.Namespace.from_mapping",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_فروم_وبجيكت": "python_jsonschema_objects.util.Namespace.from_object",
    "بيثون_جسونستشيما_وبجيكتس_وتيل_ناميسباك_هاساتر": "python_jsonschema_objects.util.Namespace.hasattr",
}

PYTHON_JSONSCHEMA_OBJECTS_CONSTS = {
    "بيثون_جسونستشيما_وبجيكتس_FILE": "python_jsonschema_objects.FILE",
}

IMPORT_MODULES = ['python_jsonschema_objects', 'python_jsonschema_objects.classbuilder', 'python_jsonschema_objects.descriptors', 'python_jsonschema_objects.literals', 'python_jsonschema_objects.markdown_support', 'python_jsonschema_objects.pattern_properties', 'python_jsonschema_objects.util', 'python_jsonschema_objects.validators', 'python_jsonschema_objects.wrapper_types']
IMPORT_CHECK = r"(?<![\w.])(?:python_jsonschema_objects)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_JSONSCHEMA_OBJECTS_HELP = [
    "# python_jsonschema_objects - مكتبة python_jsonschema_objects للغة APL",
]

_PYTHON_JSONSCHEMA_OBJECTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_jsonschema_objects_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_JSONSCHEMA_OBJECTS_CONSTS:
        return PYTHON_JSONSCHEMA_OBJECTS_CONSTS[word]
    if word in PYTHON_JSONSCHEMA_OBJECTS_FUNCS:
        return PYTHON_JSONSCHEMA_OBJECTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_JSONSCHEMA_OBJECTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_JSONSCHEMA_OBJECTS_TOKEN.sub(_python_jsonschema_objects_replace, text)
