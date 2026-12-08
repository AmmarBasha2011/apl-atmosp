"""مولّد تلقائياً — مكتبة atmosp لـ APL.

مكتبة atmosp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atmosp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATMOSP_FUNCS = {
    "اتموسب_ديكوراتورس_اسوميس": "atmosp.decorators.assumes",
    "اتموسب_ديكوراتورس_وفيريدين_حسب_اسومبتيونس": "atmosp.decorators.overridden_by_assumptions",
    "اتموسب_ديكوراتورس_يكواتيون_دوكسترينج": "atmosp.decorators.equation_docstring",
    "اتموسب_سولف_أساس_سولفير": "atmosp.solve.BaseSolver",
    "اتموسب_سولف_أساس_سولفير_كالكولات": "atmosp.solve.BaseSolver.calculate",
    "اتموسب_سولف_استثناء_خطأ": "atmosp.solve.ExcludeError",
    "اتموسب_سولف_جلب_كالكولاتابل_كوانتيتيس": "atmosp.solve.get_calculatable_quantities",
    "اتموسب_سولف_سولفير_ميتا": "atmosp.solve.SolverMeta",
    "اتموسب_سولف_فلويد_سولفير": "atmosp.solve.FluidSolver",
    "اتموسب_سولف_كالكولات": "atmosp.solve.calculate",
    "اتموسب_وتيل_اري_بولي_سفير": "atmosp.util.area_poly_sphere",
    "اتموسب_وتيل_اسومبتيون_قائمة_نص": "atmosp.util.assumption_list_string",
    "اتموسب_وتيل_بارس_ديريفاتيف_نص": "atmosp.util.parse_derivative_string",
    "اتموسب_وتيل_د_كس": "atmosp.util.d_x",
    "اتموسب_وتيل_دكس": "atmosp.util.ddx",
    "اتموسب_وتيل_دوك_باراجراف": "atmosp.util.doc_paragraph",
    "اتموسب_وتيل_سترينجس_إلى_قائمة_نص": "atmosp.util.strings_to_list_string",
    "اتموسب_وتيل_سما": "atmosp.util.sma",
    "اتموسب_وتيل_كلوسيست_فال": "atmosp.util.closest_val",
    "اتموسب_وتيل_كوانتيتي_سبيك_نص": "atmosp.util.quantity_spec_string",
    "اتموسب_وتيل_كوانتيتي_نص": "atmosp.util.quantity_string",
    "اتموسب_يكواتيونس_AH_فروم_قف_رهو": "atmosp.equations.AH_from_qv_rho",
    "اتموسب_يكواتيونس_DSE_فروم_T_ز": "atmosp.equations.DSE_from_T_z",
    "اتموسب_يكواتيونس_DSE_فروم_T_في": "atmosp.equations.DSE_from_T_Phi",
    "اتموسب_يكواتيونس_MSE_فروم_DSE_قف": "atmosp.equations.MSE_from_DSE_qv",
    "اتموسب_يكواتيونس_RH_فروم_رف_رفس": "atmosp.equations.RH_from_rv_rvs",
    "اتموسب_يكواتيونس_RH_فروم_قف_قفس_لوف": "atmosp.equations.RH_from_qv_qvs_lwv",
    "اتموسب_يكواتيونس_R_هي_فروم_رف_رفسي": "atmosp.equations.RHi_from_rv_rvsi",
    "اتموسب_يكواتيونس_R_هي_فروم_قف_قفسي_لوف": "atmosp.equations.RHi_from_qv_qvsi_lwv",
    "اتموسب_يكواتيونس_T_فروم_ب_ثيتا": "atmosp.equations.T_from_p_theta",
    "اتموسب_يكواتيونس_T_فروم_ب_ي_تف": "atmosp.equations.T_from_p_e_Tv",
    "اتموسب_يكواتيونس_T_فروم_تف_اسومينج_تف_يكوالس_T": "atmosp.equations.T_from_Tv_assuming_Tv_equals_T",
    "اتموسب_يكواتيونس_T_فروم_تف_رف": "atmosp.equations.T_from_Tv_rv",
    "اتموسب_يكواتيونس_T_فروم_تف_رف_لوف": "atmosp.equations.T_from_Tv_rv_lwv",
    "اتموسب_يكواتيونس_T_فروم_يس_بولتون": "atmosp.equations.T_from_es_Bolton",
    "اتموسب_يكواتيونس_اوتودوك": "atmosp.equations.autodoc",
    "اتموسب_يكواتيونس_ب_فروم_رهو_تف_يديل_جاس": "atmosp.equations.p_from_rho_Tv_ideal_gas",
    "اتموسب_يكواتيونس_بلكل_فروم_ب_T_تلكل": "atmosp.equations.plcl_from_p_T_Tlcl",
    "اتموسب_يكواتيونس_تد_فروم_ي_بولتون": "atmosp.equations.Td_from_e_Bolton",
    "اتموسب_يكواتيونس_تف_فروم_T_اسومينج_تف_يكوالس_T": "atmosp.equations.Tv_from_T_assuming_Tv_equals_T",
    "اتموسب_يكواتيونس_تف_فروم_T_رف": "atmosp.equations.Tv_from_T_rv",
    "اتموسب_يكواتيونس_تف_فروم_T_رف_لوف": "atmosp.equations.Tv_from_T_rv_lwv",
    "اتموسب_يكواتيونس_تف_فروم_ب_رهو_يديل_جاس": "atmosp.equations.Tv_from_p_rho_ideal_gas",
    "اتموسب_يكواتيونس_تف_فروم_ب_ي_T": "atmosp.equations.Tv_from_p_e_T",
    "اتموسب_يكواتيونس_تلكل_فروم_T_RH": "atmosp.equations.Tlcl_from_T_RH",
    "اتموسب_يكواتيونس_تلكل_فروم_T_تد": "atmosp.equations.Tlcl_from_T_Td",
    "اتموسب_يكواتيونس_تلكل_فروم_T_ي": "atmosp.equations.Tlcl_from_T_e",
    "اتموسب_يكواتيونس_تو_فروم_T_RH_ستول": "atmosp.equations.Tw_from_T_RH_Stull",
    "اتموسب_يكواتيونس_ثيتا_فروم_ب_T": "atmosp.equations.theta_from_p_T",
    "اتموسب_يكواتيونس_ثيتاي_فروم_T_RH_رف_لوف": "atmosp.equations.thetae_from_T_RH_rv_lwv",
    "اتموسب_يكواتيونس_ثيتاي_فروم_ب_T_تلكل_رف_بولتون": "atmosp.equations.thetae_from_p_T_Tlcl_rv_Bolton",
    "اتموسب_يكواتيونس_ثيتاي_فروم_ب_ي_T_RH_رف_رت": "atmosp.equations.thetae_from_p_e_T_RH_rv_rt",
    "اتموسب_يكواتيونس_ثيتايس_فروم_ب_T_رفس_بولتون": "atmosp.equations.thetaes_from_p_T_rvs_Bolton",
    "اتموسب_يكواتيونس_جامام_فروم_رفس_T": "atmosp.equations.Gammam_from_rvs_T",
    "اتموسب_يكواتيونس_رت_فروم_رف": "atmosp.equations.rt_from_rv",
    "اتموسب_يكواتيونس_رت_فروم_رف_رل": "atmosp.equations.rt_from_rv_rl",
    "اتموسب_يكواتيونس_رت_فروم_رف_ري": "atmosp.equations.rt_from_rv_ri",
    "اتموسب_يكواتيونس_رت_فروم_ري_رف_رل": "atmosp.equations.rt_from_ri_rv_rl",
    "اتموسب_يكواتيونس_رف_فروم_RH_رفس": "atmosp.equations.rv_from_RH_rvs",
    "اتموسب_يكواتيونس_رف_فروم_R_هي_رفسي": "atmosp.equations.rv_from_RHi_rvsi",
    "اتموسب_يكواتيونس_رف_فروم_ب_ي": "atmosp.equations.rv_from_p_e",
    "اتموسب_يكواتيونس_رف_فروم_تف_T": "atmosp.equations.rv_from_Tv_T",
    "اتموسب_يكواتيونس_رف_فروم_تف_T_لوف": "atmosp.equations.rv_from_Tv_T_lwv",
    "اتموسب_يكواتيونس_رف_فروم_رت": "atmosp.equations.rv_from_rt",
    "اتموسب_يكواتيونس_رف_فروم_رت_رل": "atmosp.equations.rv_from_rt_rl",
    "اتموسب_يكواتيونس_رف_فروم_رت_رل_ري": "atmosp.equations.rv_from_rt_rl_ri",
    "اتموسب_يكواتيونس_رف_فروم_رت_ري": "atmosp.equations.rv_from_rt_ri",
    "اتموسب_يكواتيونس_رف_فروم_قف": "atmosp.equations.rv_from_qv",
    "اتموسب_يكواتيونس_رف_فروم_قف_لوف": "atmosp.equations.rv_from_qv_lwv",
    "اتموسب_يكواتيونس_رفس_فروم_ب_يس": "atmosp.equations.rvs_from_p_es",
    "اتموسب_يكواتيونس_رفس_فروم_قفس": "atmosp.equations.rvs_from_qvs",
    "اتموسب_يكواتيونس_رفس_فروم_قفس_لوف": "atmosp.equations.rvs_from_qvs_lwv",
    "اتموسب_يكواتيونس_رفسي_فروم_ب_يسي": "atmosp.equations.rvsi_from_p_esi",
    "اتموسب_يكواتيونس_رفسي_فروم_قفسي": "atmosp.equations.rvsi_from_qvsi",
    "اتموسب_يكواتيونس_رفسي_فروم_قفسي_لوف": "atmosp.equations.rvsi_from_qvsi_lwv",
    "اتموسب_يكواتيونس_رل_فروم_رت_رف": "atmosp.equations.rl_from_rt_rv",
    "اتموسب_يكواتيونس_رل_فروم_رت_رف_ري": "atmosp.equations.rl_from_rt_rv_ri",
    "اتموسب_يكواتيونس_رهو_فروم_ب_تف_يديل_جاس": "atmosp.equations.rho_from_p_Tv_ideal_gas",
    "اتموسب_يكواتيونس_رهو_فروم_قف_AH": "atmosp.equations.rho_from_qv_AH",
    "اتموسب_يكواتيونس_ري_فروم_رت_رف": "atmosp.equations.ri_from_rt_rv",
    "اتموسب_يكواتيونس_ري_فروم_رت_رف_رل": "atmosp.equations.ri_from_rt_rv_rl",
    "اتموسب_يكواتيونس_ز_فروم_في": "atmosp.equations.z_from_Phi",
    "اتموسب_يكواتيونس_ف_فروم_لات": "atmosp.equations.f_from_lat",
    "اتموسب_يكواتيونس_في_فروم_ز": "atmosp.equations.Phi_from_z",
    "اتموسب_يكواتيونس_قت_فروم_قف": "atmosp.equations.qt_from_qv",
    "اتموسب_يكواتيونس_قت_فروم_قف_قل": "atmosp.equations.qt_from_qv_ql",
    "اتموسب_يكواتيونس_قت_فروم_قف_قي": "atmosp.equations.qt_from_qv_qi",
    "اتموسب_يكواتيونس_قت_فروم_قي_قف_قل": "atmosp.equations.qt_from_qi_qv_ql",
    "اتموسب_يكواتيونس_قف_فروم_AH_رهو": "atmosp.equations.qv_from_AH_rho",
    "اتموسب_يكواتيونس_قف_فروم_ب_ي": "atmosp.equations.qv_from_p_e",
    "اتموسب_يكواتيونس_قف_فروم_ب_ي_لوف": "atmosp.equations.qv_from_p_e_lwv",
    "اتموسب_يكواتيونس_قف_فروم_رف": "atmosp.equations.qv_from_rv",
    "اتموسب_يكواتيونس_قف_فروم_رف_لوف": "atmosp.equations.qv_from_rv_lwv",
    "اتموسب_يكواتيونس_قف_فروم_قت": "atmosp.equations.qv_from_qt",
    "اتموسب_يكواتيونس_قف_فروم_قت_قل": "atmosp.equations.qv_from_qt_ql",
    "اتموسب_يكواتيونس_قف_فروم_قت_قل_قي": "atmosp.equations.qv_from_qt_ql_qi",
    "اتموسب_يكواتيونس_قف_فروم_قت_قي": "atmosp.equations.qv_from_qt_qi",
    "اتموسب_يكواتيونس_قفس_فروم_ب_يس": "atmosp.equations.qvs_from_p_es",
    "اتموسب_يكواتيونس_قفس_فروم_ب_يس_لوف": "atmosp.equations.qvs_from_p_es_lwv",
    "اتموسب_يكواتيونس_قفس_فروم_رفس": "atmosp.equations.qvs_from_rvs",
    "اتموسب_يكواتيونس_قفس_فروم_رفس_لوف": "atmosp.equations.qvs_from_rvs_lwv",
    "اتموسب_يكواتيونس_قفسي_فروم_ب_يسي": "atmosp.equations.qvsi_from_p_esi",
    "اتموسب_يكواتيونس_قفسي_فروم_ب_يسي_لوف": "atmosp.equations.qvsi_from_p_esi_lwv",
    "اتموسب_يكواتيونس_قل_فروم_قت_قف": "atmosp.equations.ql_from_qt_qv",
    "اتموسب_يكواتيونس_قل_فروم_قت_قف_قي": "atmosp.equations.ql_from_qt_qv_qi",
    "اتموسب_يكواتيونس_قي_فروم_قت_قف": "atmosp.equations.qi_from_qt_qv",
    "اتموسب_يكواتيونس_قي_فروم_قت_قف_قل": "atmosp.equations.qi_from_qt_qv_ql",
    "اتموسب_يكواتيونس_و_فروم_وميجا_رهو_هيدروستاتيك": "atmosp.equations.w_from_omega_rho_hydrostatic",
    "اتموسب_يكواتيونس_وميجا_فروم_و_رهو_هيدروستاتيك": "atmosp.equations.omega_from_w_rho_hydrostatic",
    "اتموسب_يكواتيونس_ي_فروم_ب_T_تو_بولتون": "atmosp.equations.e_from_p_T_Tw_Bolton",
    "اتموسب_يكواتيونس_ي_فروم_ب_T_تو_جوف_جراتش": "atmosp.equations.e_from_p_T_Tw_Goff_Gratch",
    "اتموسب_يكواتيونس_ي_فروم_ب_T_تو_فروزين_بولب_بولتون": "atmosp.equations.e_from_p_T_Tw_frozen_bulb_Bolton",
    "اتموسب_يكواتيونس_ي_فروم_ب_T_تو_فروزين_بولب_جوف_جراتش": "atmosp.equations.e_from_p_T_Tw_frozen_bulb_Goff_Gratch",
    "اتموسب_يكواتيونس_ي_فروم_ب_قف": "atmosp.equations.e_from_p_qv",
    "اتموسب_يكواتيونس_ي_فروم_تد_بولتون": "atmosp.equations.e_from_Td_Bolton",
    "اتموسب_يكواتيونس_ي_فروم_تد_جوف_جراتش": "atmosp.equations.e_from_Td_Goff_Gratch",
    "اتموسب_يكواتيونس_يس_فروم_T_بولتون": "atmosp.equations.es_from_T_Bolton",
    "اتموسب_يكواتيونس_يس_فروم_T_جوف_جراتش": "atmosp.equations.es_from_T_Goff_Gratch",
    "اتموسب_يكواتيونس_يسي_فروم_T_CIMO": "atmosp.equations.esi_from_T_CIMO",
    "اتموسب_يكواتيونس_يسي_فروم_T_جوف_جراتش": "atmosp.equations.esi_from_T_Goff_Gratch",
}

ATMOSP_CONSTS = {
}

IMPORT_MODULES = ['atmosp', 'atmosp.decorators', 'atmosp.equations', 'atmosp.solve', 'atmosp.util']
IMPORT_CHECK = r"(?<![\w.])(?:atmosp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATMOSP_HELP = [
    "# atmosp - مكتبة atmosp للغة APL",
]

_ATMOSP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atmosp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATMOSP_CONSTS:
        return ATMOSP_CONSTS[word]
    if word in ATMOSP_FUNCS:
        return ATMOSP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATMOSP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATMOSP_TOKEN.sub(_atmosp_replace, text)
