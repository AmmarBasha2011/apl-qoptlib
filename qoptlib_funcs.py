"""مولّد تلقائياً — مكتبة qoptlib لـ APL.

مكتبة qoptlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qoptlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QOPTLIB_FUNCS = {
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير": "qoptlib.adapters.torch.TorchAdapter",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_باوندس": "qoptlib.adapters.torch.TorchAdapter.get_bounds",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_ويغت_إحصاءات": "qoptlib.adapters.torch.TorchAdapter.get_weight_statistics",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_ويغتس": "qoptlib.adapters.torch.TorchAdapter.get_weights",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_ويغتس_قائمة": "qoptlib.adapters.torch.TorchAdapter.get_weights_list",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_ضبط_ويغتس": "qoptlib.adapters.torch.TorchAdapter.set_weights",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_وبتيميز": "qoptlib.adapters.torch.TorchAdapter.optimize",
    "قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_يفالوات": "qoptlib.adapters.torch.TorchAdapter.evaluate",
    "قوبتليب_بينتشماركس_فونكتيونس_اكلي": "qoptlib.benchmarks.functions.Ackley",
    "قوبتليب_بينتشماركس_فونكتيونس_اكلي_جرادينت": "qoptlib.benchmarks.functions.Ackley.gradient",
    "قوبتليب_بينتشماركس_فونكتيونس_بيل": "qoptlib.benchmarks.functions.Beale",
    "قوبتليب_بينتشماركس_فونكتيونس_بيل_جرادينت": "qoptlib.benchmarks.functions.Beale.gradient",
    "قوبتليب_بينتشماركس_فونكتيونس_بينتشمارك_فونكتيون": "qoptlib.benchmarks.functions.BenchmarkFunction",
    "قوبتليب_بينتشماركس_فونكتيونس_بينتشمارك_فونكتيون_إلى_تينسور": "qoptlib.benchmarks.functions.BenchmarkFunction.to_tensor",
    "قوبتليب_بينتشماركس_فونكتيونس_بينتشمارك_فونكتيون_جرادينت": "qoptlib.benchmarks.functions.BenchmarkFunction.gradient",
    "قوبتليب_بينتشماركس_فونكتيونس_جلب_بينتشمارك_فونكتيونس": "qoptlib.benchmarks.functions.get_benchmark_functions",
    "قوبتليب_بينتشماركس_فونكتيونس_راستريجين": "qoptlib.benchmarks.functions.Rastrigin",
    "قوبتليب_بينتشماركس_فونكتيونس_راستريجين_جرادينت": "qoptlib.benchmarks.functions.Rastrigin.gradient",
    "قوبتليب_بينتشماركس_فونكتيونس_روسينبروك": "qoptlib.benchmarks.functions.Rosenbrock",
    "قوبتليب_بينتشماركس_فونكتيونس_روسينبروك_جرادينت": "qoptlib.benchmarks.functions.Rosenbrock.gradient",
    "قوبتليب_بينتشماركس_فونكتيونس_ستشويفيل": "qoptlib.benchmarks.functions.Schwefel",
    "قوبتليب_بينتشماركس_فونكتيونس_ستشويفيل_جرادينت": "qoptlib.benchmarks.functions.Schwefel.gradient",
    "قوبتليب_بينتشماركس_فونكتيونس_سفير": "qoptlib.benchmarks.functions.Sphere",
    "قوبتليب_بينتشماركس_فونكتيونس_سفير_جرادينت": "qoptlib.benchmarks.functions.Sphere.gradient",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير": "qoptlib.opt.base.BaseOptimizer",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير_جلب_لر": "qoptlib.opt.base.BaseOptimizer.get_lr",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير_حالة_قاموس": "qoptlib.opt.base.BaseOptimizer.state_dict",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير_حمّل_حالة_قاموس": "qoptlib.opt.base.BaseOptimizer.load_state_dict",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير_زيرو_جراد": "qoptlib.opt.base.BaseOptimizer.zero_grad",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير_ستيب": "qoptlib.opt.base.BaseOptimizer.step",
    "قوبتليب_وبت_أساس_أساس_وبتيميزير_ضبط_لر": "qoptlib.opt.base.BaseOptimizer.set_lr",
    "قوبتليب_وبت_ادام_كوانتوم_ادام": "qoptlib.opt.adam.QuantumAdam",
    "قوبتليب_وبت_ادام_كوانتوم_ادام_حالة_قاموس": "qoptlib.opt.adam.QuantumAdam.state_dict",
    "قوبتليب_وبت_ادام_كوانتوم_ادام_حمّل_حالة_قاموس": "qoptlib.opt.adam.QuantumAdam.load_state_dict",
    "قوبتليب_وبت_تونيلينج_كوانتوم_تونيلينج": "qoptlib.opt.tunneling.QuantumTunneling",
    "قوبتليب_وبت_تونيلينج_كوانتوم_تونيلينج_حالة_قاموس": "qoptlib.opt.tunneling.QuantumTunneling.state_dict",
    "قوبتليب_وبت_تونيلينج_كوانتوم_تونيلينج_حمّل_حالة_قاموس": "qoptlib.opt.tunneling.QuantumTunneling.load_state_dict",
    "قوبتليب_وبت_رمسبروب_كوانتوم_RM_سبروب": "qoptlib.opt.rmsprop.QuantumRMSprop",
    "قوبتليب_وبت_رمسبروب_كوانتوم_RM_سبروب_حالة_قاموس": "qoptlib.opt.rmsprop.QuantumRMSprop.state_dict",
    "قوبتليب_وبت_رمسبروب_كوانتوم_RM_سبروب_حمّل_حالة_قاموس": "qoptlib.opt.rmsprop.QuantumRMSprop.load_state_dict",
    "قوبتليب_وبت_سجد_كوانتوم_SGD": "qoptlib.opt.sgd.QuantumSGD",
    "قوبتليب_وبت_سجد_كوانتوم_SGD_حالة_قاموس": "qoptlib.opt.sgd.QuantumSGD.state_dict",
    "قوبتليب_وبت_سجد_كوانتوم_SGD_حمّل_حالة_قاموس": "qoptlib.opt.sgd.QuantumSGD.load_state_dict",
}

QOPTLIB_CONSTS = {
}

IMPORT_MODULES = ['qoptlib', 'qoptlib.adapters.torch', 'qoptlib.benchmarks.functions', 'qoptlib.opt.adam', 'qoptlib.opt.base', 'qoptlib.opt.rmsprop', 'qoptlib.opt.sgd', 'qoptlib.opt.tunneling']
IMPORT_CHECK = r"(?<![\w.])(?:qoptlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QOPTLIB_HELP = [
    "# qoptlib - مكتبة qoptlib للغة APL",
]

_QOPTLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qoptlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QOPTLIB_CONSTS:
        return QOPTLIB_CONSTS[word]
    if word in QOPTLIB_FUNCS:
        return QOPTLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QOPTLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QOPTLIB_TOKEN.sub(_qoptlib_replace, text)
