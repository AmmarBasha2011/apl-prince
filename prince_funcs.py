"""مولّد تلقائياً — مكتبة prince لـ APL.

مكتبة prince للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prince، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRINCE_FUNCS = {
    "برينك_بجا_PGA": "prince.pga.PGA",
    "برينك_بجا_PGA_بلوت": "prince.pga.PGA.plot",
    "برينك_بجا_PGA_ترانسفورم": "prince.pga.PGA.transform",
    "برينك_بجا_PGA_رو_كورديناتيس": "prince.pga.PGA.row_coordinates",
    "برينك_بجا_PGA_ضبط_فيت_ريكويست": "prince.pga.PGA.set_fit_request",
    "برينك_بجا_PGA_فيت": "prince.pga.PGA.fit",
    "برينك_بجا_PGA_ينفيرس_ترانسفورم": "prince.pga.PGA.inverse_transform",
    "برينك_بكا_PCA": "prince.pca.PCA",
    "برينك_بكا_PCA_بلوت": "prince.pca.PCA.plot",
    "برينك_بكا_PCA_ترانسفورم": "prince.pca.PCA.transform",
    "برينك_بكا_PCA_رو_ستاندارد_كورديناتيس": "prince.pca.PCA.row_standard_coordinates",
    "برينك_بكا_PCA_رو_كورديناتيس": "prince.pca.PCA.row_coordinates",
    "برينك_بكا_PCA_رو_كوسين_سيميلاريتيس": "prince.pca.PCA.row_cosine_similarities",
    "برينك_بكا_PCA_ضبط_ترانسفورم_ريكويست": "prince.pca.PCA.set_transform_request",
    "برينك_بكا_PCA_ضبط_فيت_ريكويست": "prince.pca.PCA.set_fit_request",
    "برينك_بكا_PCA_ضبط_ينفيرس_ترانسفورم_ريكويست": "prince.pca.PCA.set_inverse_transform_request",
    "برينك_بكا_PCA_فيت": "prince.pca.PCA.fit",
    "برينك_بكا_PCA_فيت_ترانسفورم": "prince.pca.PCA.fit_transform",
    "برينك_بكا_PCA_ينفيرس_ترانسفورم": "prince.pca.PCA.inverse_transform",
    "برينك_بكا_سيليكت_اكتيف_فاريابليس": "prince.pca.select_active_variables",
    "برينك_بلوت_ستيليز_اكسيس": "prince.plot.stylize_axis",
    "برينك_بلوت_كونفيدينك_يليبس": "prince.plot.confidence_ellipse",
    "برينك_جبا_GPA": "prince.gpa.GPA",
    "برينك_جبا_GPA_ترانسفورم": "prince.gpa.GPA.transform",
    "برينك_جبا_GPA_فيت": "prince.gpa.GPA.fit",
    "برينك_جبا_GPA_فيت_ترانسفورم": "prince.gpa.GPA.fit_transform",
    "برينك_جبا_ونسكاليد_بروكروستيس": "prince.gpa.unscaled_procrustes",
    "برينك_داتاسيتس_حمّل_بريمير_ليجوي": "prince.datasets.load_premier_league",
    "برينك_داتاسيتس_حمّل_بورجوندي_وينيس": "prince.datasets.load_burgundy_wines",
    "برينك_داتاسيتس_حمّل_بونكتواتيون_ماركس": "prince.datasets.load_punctuation_marks",
    "برينك_داتاسيتس_حمّل_بويسون": "prince.datasets.load_poison",
    "برينك_داتاسيتس_حمّل_بيرس": "prince.datasets.load_beers",
    "برينك_داتاسيتس_حمّل_ديكاثلون": "prince.datasets.load_decathlon",
    "برينك_داتاسيتس_حمّل_روتاتيونس": "prince.datasets.load_rotations",
    "برينك_داتاسيتس_حمّل_فرينتش_يليكتيونس": "prince.datasets.load_french_elections",
    "برينك_داتاسيتس_حمّل_هيرثستون_كاردس": "prince.datasets.load_hearthstone_cards",
    "برينك_داتاسيتس_حمّل_ينيرجي_ميكس": "prince.datasets.load_energy_mix",
    "برينك_سفد_SVD": "prince.svd.SVD",
    "برينك_سفد_كومبوت_سفد": "prince.svd.compute_svd",
    "برينك_فامد_FAMD": "prince.famd.FAMD",
    "برينك_فامد_FAMD_رو_ستاندارد_كورديناتيس": "prince.famd.FAMD.row_standard_coordinates",
    "برينك_فامد_FAMD_رو_كورديناتيس": "prince.famd.FAMD.row_coordinates",
    "برينك_فامد_FAMD_رو_كوسين_سيميلاريتيس": "prince.famd.FAMD.row_cosine_similarities",
    "برينك_فامد_FAMD_ضبط_ترانسفورم_ريكويست": "prince.famd.FAMD.set_transform_request",
    "برينك_فامد_FAMD_ضبط_فيت_ريكويست": "prince.famd.FAMD.set_fit_request",
    "برينك_فامد_FAMD_ضبط_ينفيرس_ترانسفورم_ريكويست": "prince.famd.FAMD.set_inverse_transform_request",
    "برينك_فامد_FAMD_فيت": "prince.famd.FAMD.fit",
    "برينك_فامد_FAMD_ينفيرس_ترانسفورم": "prince.famd.FAMD.inverse_transform",
    "برينك_كا_CA": "prince.ca.CA",
    "برينك_كا_CA_بلوت": "prince.ca.CA.plot",
    "برينك_كا_CA_رو_كورديناتيس": "prince.ca.CA.row_coordinates",
    "برينك_كا_CA_رو_كوسين_سيميلاريتيس": "prince.ca.CA.row_cosine_similarities",
    "برينك_كا_CA_فيت": "prince.ca.CA.fit",
    "برينك_كا_CA_كولومن_كورديناتيس": "prince.ca.CA.column_coordinates",
    "برينك_كا_CA_كولومن_كوسين_سيميلاريتيس": "prince.ca.CA.column_cosine_similarities",
    "برينك_كا_سيليكت_اكتيف_روس": "prince.ca.select_active_rows",
    "برينك_كا_سيليكت_اكتيف_كولومنس": "prince.ca.select_active_columns",
    "برينك_مانيفولدس_SO3": "prince.manifolds.SO3",
    "برينك_مانيفولدس_SO3_سجل": "prince.manifolds.SO3.log",
    "برينك_مانيفولدس_SO3_فريتشيت_متوسط": "prince.manifolds.SO3.frechet_mean",
    "برينك_مانيفولدس_SO3_يكسب": "prince.manifolds.SO3.exp",
    "برينك_مانيفولدس_مانيفولد": "prince.manifolds.Manifold",
    "برينك_مانيفولدس_مانيفولد_سجل": "prince.manifolds.Manifold.log",
    "برينك_مانيفولدس_مانيفولد_فريتشيت_متوسط": "prince.manifolds.Manifold.frechet_mean",
    "برينك_مانيفولدس_مانيفولد_يكسب": "prince.manifolds.Manifold.exp",
    "برينك_مفا_MFA": "prince.mfa.MFA",
    "برينك_مفا_MFA_بارتيال_رو_كورديناتيس": "prince.mfa.MFA.partial_row_coordinates",
    "برينك_مفا_MFA_بلوت": "prince.mfa.MFA.plot",
    "برينك_مفا_MFA_بلوت_بارتيال": "prince.mfa.MFA.plot_partial",
    "برينك_مفا_MFA_رو_ستاندارد_كورديناتيس": "prince.mfa.MFA.row_standard_coordinates",
    "برينك_مفا_MFA_رو_كورديناتيس": "prince.mfa.MFA.row_coordinates",
    "برينك_مفا_MFA_رو_كوسين_سيميلاريتيس": "prince.mfa.MFA.row_cosine_similarities",
    "برينك_مفا_MFA_ضبط_ترانسفورم_ريكويست": "prince.mfa.MFA.set_transform_request",
    "برينك_مفا_MFA_ضبط_فيت_ريكويست": "prince.mfa.MFA.set_fit_request",
    "برينك_مفا_MFA_ضبط_ينفيرس_ترانسفورم_ريكويست": "prince.mfa.MFA.set_inverse_transform_request",
    "برينك_مفا_MFA_فيت": "prince.mfa.MFA.fit",
    "برينك_مفا_MFA_ينفيرس_ترانسفورم": "prince.mfa.MFA.inverse_transform",
    "برينك_مفا_جمّع_نوع": "prince.mfa.GroupType",
    "برينك_مكا_MCA": "prince.mca.MCA",
    "برينك_مكا_MCA_ترانسفورم": "prince.mca.MCA.transform",
    "برينك_مكا_MCA_جلب_فيتور_ناميس_اوت": "prince.mca.MCA.get_feature_names_out",
    "برينك_مكا_MCA_رو_كورديناتيس": "prince.mca.MCA.row_coordinates",
    "برينك_مكا_MCA_رو_كوسين_سيميلاريتيس": "prince.mca.MCA.row_cosine_similarities",
    "برينك_مكا_MCA_فيت": "prince.mca.MCA.fit",
    "برينك_مكا_MCA_كولومن_كورديناتيس": "prince.mca.MCA.column_coordinates",
    "برينك_مكا_MCA_كولومن_كوسين_سيميلاريتيس": "prince.mca.MCA.column_cosine_similarities",
    "برينك_وتيلس_اس_بانداس_داتافرام": "prince.utils.as_pandas_dataframe",
    "برينك_وتيلس_اس_ناروهالس_داتافرام": "prince.utils.as_narwhals_dataframe",
    "برينك_وتيلس_تشيك_هل_داتافرام_ينبوت": "prince.utils.check_is_dataframe_input",
    "برينك_وتيلس_تشيك_هل_فيتيد": "prince.utils.check_is_fitted",
    "برينك_وتيلس_ماك_لابيلس_اند_ناميس": "prince.utils.make_labels_and_names",
    "برينك_وتيلس_يجينفالويس_ميكسين": "prince.utils.EigenvaluesMixin",
    "برينك_وتيلس_يجينفالويس_ميكسين_سكري_بلوت": "prince.utils.EigenvaluesMixin.scree_plot",
}

PRINCE_CONSTS = {
    "برينك_بكا_TYPE_تشيكينج": "prince.pca.TYPE_CHECKING",
    "برينك_سفد_FBPCA_ينستاليد": "prince.svd.FBPCA_INSTALLED",
}

IMPORT_MODULES = ['prince', 'prince.ca', 'prince.datasets', 'prince.famd', 'prince.gpa', 'prince.manifolds', 'prince.mca', 'prince.mfa', 'prince.pca', 'prince.pga', 'prince.plot', 'prince.svd', 'prince.utils']
IMPORT_CHECK = r"(?<![\w.])(?:prince)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRINCE_HELP = [
    "# prince - مكتبة prince للغة APL",
]

_PRINCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prince_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRINCE_CONSTS:
        return PRINCE_CONSTS[word]
    if word in PRINCE_FUNCS:
        return PRINCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRINCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRINCE_TOKEN.sub(_prince_replace, text)
