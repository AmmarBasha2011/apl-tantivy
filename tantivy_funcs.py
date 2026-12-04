"""مولّد تلقائياً — مكتبة tantivy لـ APL.

مكتبة tantivy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tantivy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TANTIVY_FUNCS = {
    "تانتيفي_تانتيفي_بارس_كويري": "tantivy.tantivy.parse_query",
    "تانتيفي_تانتيفي_بارس_كويري_لينينت": "tantivy.tantivy.parse_query_lenient",
    "تانتيفي_تانتيفي_دوك_ادريس": "tantivy.tantivy.DocAddress",
    "تانتيفي_تانتيفي_دوكومينت": "tantivy.tantivy.Document",
    "تانتيفي_تانتيفي_دوكومينت_أضف_بايتات": "tantivy.tantivy.Document.add_bytes",
    "تانتيفي_تانتيفي_دوكومينت_أضف_بر_توكينيزيد_نص": "tantivy.tantivy.Document.add_pre_tokenized_text",
    "تانتيفي_تانتيفي_دوكومينت_أضف_بولين": "tantivy.tantivy.Document.add_boolean",
    "تانتيفي_تانتيفي_دوكومينت_أضف_تاريخ": "tantivy.tantivy.Document.add_date",
    "تانتيفي_تانتيفي_دوكومينت_أضف_جسون": "tantivy.tantivy.Document.add_json",
    "تانتيفي_تانتيفي_دوكومينت_أضف_عشري": "tantivy.tantivy.Document.add_float",
    "تانتيفي_تانتيفي_دوكومينت_أضف_فاسيت": "tantivy.tantivy.Document.add_facet",
    "تانتيفي_تانتيفي_دوكومينت_أضف_نص": "tantivy.tantivy.Document.add_text",
    "تانتيفي_تانتيفي_دوكومينت_أضف_ونسيجنيد": "tantivy.tantivy.Document.add_unsigned",
    "تانتيفي_تانتيفي_دوكومينت_أضف_يب_ادر": "tantivy.tantivy.Document.add_ip_addr",
    "تانتيفي_تانتيفي_دوكومينت_أضف_ينتيجير": "tantivy.tantivy.Document.add_integer",
    "تانتيفي_تانتيفي_دوكومينت_إلى_قاموس": "tantivy.tantivy.Document.to_dict",
    "تانتيفي_تانتيفي_دوكومينت_جلب_أول": "tantivy.tantivy.Document.get_first",
    "تانتيفي_تانتيفي_دوكومينت_جلب_كل": "tantivy.tantivy.Document.get_all",
    "تانتيفي_تانتيفي_دوكومينت_فروم_قاموس": "tantivy.tantivy.Document.from_dict",
    "تانتيفي_تانتيفي_دوكومينت_مدّد": "tantivy.tantivy.Document.extend",
    "تانتيفي_تانتيفي_ستشيما": "tantivy.tantivy.Schema",
    "تانتيفي_تانتيفي_ستشيما_بويلدير": "tantivy.tantivy.SchemaBuilder",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_بايتات_فيلد": "tantivy.tantivy.SchemaBuilder.add_bytes_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_بولين_فيلد": "tantivy.tantivy.SchemaBuilder.add_boolean_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_تاريخ_فيلد": "tantivy.tantivy.SchemaBuilder.add_date_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_تي_بريكير_فيلد": "tantivy.tantivy.SchemaBuilder.add_tie_breaker_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_جسون_فيلد": "tantivy.tantivy.SchemaBuilder.add_json_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_عشري_فيلد": "tantivy.tantivy.SchemaBuilder.add_float_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_فاسيت_فيلد": "tantivy.tantivy.SchemaBuilder.add_facet_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_نص_فيلد": "tantivy.tantivy.SchemaBuilder.add_text_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_ونسيجنيد_فيلد": "tantivy.tantivy.SchemaBuilder.add_unsigned_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_يب_ادر_فيلد": "tantivy.tantivy.SchemaBuilder.add_ip_addr_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_أضف_ينتيجير_فيلد": "tantivy.tantivy.SchemaBuilder.add_integer_field",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_بويلد": "tantivy.tantivy.SchemaBuilder.build",
    "تانتيفي_تانتيفي_ستشيما_بويلدير_هل_فاليد_فيلد_اسم": "tantivy.tantivy.SchemaBuilder.is_valid_field_name",
    "تانتيفي_تانتيفي_سنيبيت": "tantivy.tantivy.Snippet",
    "تانتيفي_تانتيفي_سنيبيت_إلى_هتمل": "tantivy.tantivy.Snippet.to_html",
    "تانتيفي_تانتيفي_سنيبيت_جينيراتور": "tantivy.tantivy.SnippetGenerator",
    "تانتيفي_تانتيفي_سنيبيت_جينيراتور_إنشاء": "tantivy.tantivy.SnippetGenerator.create",
    "تانتيفي_تانتيفي_سنيبيت_جينيراتور_سنيبيت_فروم_دوك": "tantivy.tantivy.SnippetGenerator.snippet_from_doc",
    "تانتيفي_تانتيفي_سنيبيت_جينيراتور_ضبط_أقصى_نوم_تشارس": "tantivy.tantivy.SnippetGenerator.set_max_num_chars",
    "تانتيفي_تانتيفي_سنيبيت_فراجمينت": "tantivy.tantivy.Snippet.fragment",
    "تانتيفي_تانتيفي_سنيبيت_فراجمينت_مدى": "tantivy.tantivy.Snippet.fragment_range",
    "تانتيفي_تانتيفي_سنيبيت_هيغليغتيد": "tantivy.tantivy.Snippet.highlighted",
    "تانتيفي_تانتيفي_سيرتش_نتيجة": "tantivy.tantivy.SearchResult",
    "تانتيفي_تانتيفي_سيرتشير": "tantivy.tantivy.Searcher",
    "تانتيفي_تانتيفي_سيرتشير_اجريجات": "tantivy.tantivy.Searcher.aggregate",
    "تانتيفي_تانتيفي_سيرتشير_تيرمس_ويث_بريفيكس": "tantivy.tantivy.Searcher.terms_with_prefix",
    "تانتيفي_تانتيفي_سيرتشير_دوك": "tantivy.tantivy.Searcher.doc",
    "تانتيفي_تانتيفي_سيرتشير_دوك_فريق": "tantivy.tantivy.Searcher.doc_freq",
    "تانتيفي_تانتيفي_سيرتشير_سيرتش": "tantivy.tantivy.Searcher.search",
    "تانتيفي_تانتيفي_سيرتشير_فاست_فيلد_قيم": "tantivy.tantivy.Searcher.fast_field_values",
    "تانتيفي_تانتيفي_سيرتشير_كارديناليتي": "tantivy.tantivy.Searcher.cardinality",
    "تانتيفي_تانتيفي_فاسيت": "tantivy.tantivy.Facet",
    "تانتيفي_تانتيفي_فاسيت_إلى_مسار": "tantivy.tantivy.Facet.to_path",
    "تانتيفي_تانتيفي_فاسيت_إلى_مسار_نص": "tantivy.tantivy.Facet.to_path_str",
    "تانتيفي_تانتيفي_فاسيت_روت": "tantivy.tantivy.Facet.root",
    "تانتيفي_تانتيفي_فاسيت_فروم_نص": "tantivy.tantivy.Facet.from_string",
    "تانتيفي_تانتيفي_فاسيت_فروم_ينكوديد": "tantivy.tantivy.Facet.from_encoded",
    "تانتيفي_تانتيفي_فاسيت_هل_بريفيكس_من": "tantivy.tantivy.Facet.is_prefix_of",
    "تانتيفي_تانتيفي_فهرس": "tantivy.tantivy.Index",
    "تانتيفي_تانتيفي_فهرس_إعداد_ريدير": "tantivy.tantivy.Index.config_reader",
    "تانتيفي_تانتيفي_فهرس_افتح": "tantivy.tantivy.Index.open",
    "تانتيفي_تانتيفي_فهرس_بارس_كويري": "tantivy.tantivy.Index.parse_query",
    "تانتيفي_تانتيفي_فهرس_بارس_كويري_لينينت": "tantivy.tantivy.Index.parse_query_lenient",
    "تانتيفي_تانتيفي_فهرس_ريجيستير_توكينيزير": "tantivy.tantivy.Index.register_tokenizer",
    "تانتيفي_تانتيفي_فهرس_ريجيستير_فاست_فيلد_توكينيزير": "tantivy.tantivy.Index.register_fast_field_tokenizer",
    "تانتيفي_تانتيفي_فهرس_ريلود": "tantivy.tantivy.Index.reload",
    "تانتيفي_تانتيفي_فهرس_سيرتشير": "tantivy.tantivy.Index.searcher",
    "تانتيفي_تانتيفي_فهرس_هل_كومباتيبل": "tantivy.tantivy.Index.is_compatible",
    "تانتيفي_تانتيفي_فهرس_وريتير": "tantivy.tantivy.Index.writer",
    "تانتيفي_تانتيفي_فهرس_وريتير_2": "tantivy.tantivy.IndexWriter",
    "تانتيفي_تانتيفي_فهرس_وريتير_أضف_جسون": "tantivy.tantivy.IndexWriter.add_json",
    "تانتيفي_تانتيفي_فهرس_وريتير_أضف_دوكومينت": "tantivy.tantivy.IndexWriter.add_document",
    "تانتيفي_تانتيفي_فهرس_وريتير_احذف_دوكومينتس": "tantivy.tantivy.IndexWriter.delete_documents",
    "تانتيفي_تانتيفي_فهرس_وريتير_احذف_دوكومينتس_حسب_تيرم": "tantivy.tantivy.IndexWriter.delete_documents_by_term",
    "تانتيفي_تانتيفي_فهرس_وريتير_احذف_دوكومينتس_حسب_كويري": "tantivy.tantivy.IndexWriter.delete_documents_by_query",
    "تانتيفي_تانتيفي_فهرس_وريتير_احذف_كل_دوكومينتس": "tantivy.tantivy.IndexWriter.delete_all_documents",
    "تانتيفي_تانتيفي_فهرس_وريتير_انتظار_ميرجينج_ثريدس": "tantivy.tantivy.IndexWriter.wait_merging_threads",
    "تانتيفي_تانتيفي_فهرس_وريتير_جارباج_كوليكت_فيليس": "tantivy.tantivy.IndexWriter.garbage_collect_files",
    "تانتيفي_تانتيفي_فهرس_وريتير_رولباك": "tantivy.tantivy.IndexWriter.rollback",
    "تانتيفي_تانتيفي_فهرس_وريتير_كوميت": "tantivy.tantivy.IndexWriter.commit",
    "تانتيفي_تانتيفي_فهرس_يكسيستس": "tantivy.tantivy.Index.exists",
    "تانتيفي_تانتيفي_فيلد_نوع": "tantivy.tantivy.FieldType",
    "تانتيفي_تانتيفي_كويري": "tantivy.tantivy.Query",
    "تانتيفي_تانتيفي_كويري_اند_موست_طابق": "tantivy.tantivy.Query.and_must_match",
    "تانتيفي_تانتيفي_كويري_اند_موست_نوت_طابق": "tantivy.tantivy.Query.and_must_not_match",
    "تانتيفي_تانتيفي_كويري_بوست_كويري": "tantivy.tantivy.Query.boost_query",
    "تانتيفي_تانتيفي_كويري_بولين_كويري": "tantivy.tantivy.Query.boolean_query",
    "تانتيفي_تانتيفي_كويري_تيرم_ضبط_كويري": "tantivy.tantivy.Query.term_set_query",
    "تانتيفي_تانتيفي_كويري_تيرم_كويري": "tantivy.tantivy.Query.term_query",
    "تانتيفي_تانتيفي_كويري_ديسجونكتيون_أقصى_كويري": "tantivy.tantivy.Query.disjunction_max_query",
    "تانتيفي_تانتيفي_كويري_ريجيكس_فراس_كويري": "tantivy.tantivy.Query.regex_phrase_query",
    "تانتيفي_تانتيفي_كويري_ريجيكس_كويري": "tantivy.tantivy.Query.regex_query",
    "تانتيفي_تانتيفي_كويري_فراس_بريفيكس_كويري": "tantivy.tantivy.Query.phrase_prefix_query",
    "تانتيفي_تانتيفي_كويري_فراس_كويري": "tantivy.tantivy.Query.phrase_query",
    "تانتيفي_تانتيفي_كويري_فوزي_تيرم_كويري": "tantivy.tantivy.Query.fuzzy_term_query",
    "تانتيفي_تانتيفي_كويري_كل_كويري": "tantivy.tantivy.Query.all_query",
    "تانتيفي_تانتيفي_كويري_كونست_سكور_كويري": "tantivy.tantivy.Query.const_score_query",
    "تانتيفي_تانتيفي_كويري_مدى_كويري": "tantivy.tantivy.Query.range_query",
    "تانتيفي_تانتيفي_كويري_مور_ليك_ثيس_دوكومينت_فيلدس_كويري": "tantivy.tantivy.Query.more_like_this_document_fields_query",
    "تانتيفي_تانتيفي_كويري_مور_ليك_ثيس_كويري": "tantivy.tantivy.Query.more_like_this_query",
    "تانتيفي_تانتيفي_كويري_ور_شاولد_طابق": "tantivy.tantivy.Query.or_should_match",
    "تانتيفي_تانتيفي_كويري_يكسبلين": "tantivy.tantivy.Query.explain",
    "تانتيفي_تانتيفي_كويري_يكسيستس_كويري": "tantivy.tantivy.Query.exists_query",
    "تانتيفي_تانتيفي_كويري_يمبتي_كويري": "tantivy.tantivy.Query.empty_query",
    "تانتيفي_تانتيفي_نص_اناليزير": "tantivy.tantivy.TextAnalyzer",
    "تانتيفي_تانتيفي_نص_اناليزير_اناليز": "tantivy.tantivy.TextAnalyzer.analyze",
    "تانتيفي_تانتيفي_نص_اناليزير_بر_توكينيز": "tantivy.tantivy.TextAnalyzer.pre_tokenize",
    "تانتيفي_تانتيفي_وردير": "tantivy.tantivy.Order",
    "تانتيفي_تانتيفي_وكور": "tantivy.tantivy.Occur",
    "تانتيفي_تانتيفي_يكسبلاناتيون": "tantivy.tantivy.Explanation",
    "تانتيفي_تانتيفي_يكسبلاناتيون_إلى_جسون": "tantivy.tantivy.Explanation.to_json",
}

TANTIVY_CONSTS = {
}

IMPORT_MODULES = ['tantivy', 'tantivy.tantivy']
IMPORT_CHECK = r"(?<![\w.])(?:tantivy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TANTIVY_HELP = [
    "# tantivy - مكتبة tantivy للغة APL",
]

_TANTIVY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tantivy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TANTIVY_CONSTS:
        return TANTIVY_CONSTS[word]
    if word in TANTIVY_FUNCS:
        return TANTIVY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TANTIVY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TANTIVY_TOKEN.sub(_tantivy_replace, text)
