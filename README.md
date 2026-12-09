# مكتبة qoptlib للغة APL

مكتبة qoptlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qoptlib`.

## التثبيت

```
عمار مكتبة تحميل qoptlib
```

أو من داخل مشروعك:

```apl
استورد qoptlib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qoptlib`، فلازم تكون متسطبة:

```
pip install qoptlib
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 43، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير` | `qoptlib.adapters.torch.TorchAdapter` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_باوندس` | `qoptlib.adapters.torch.TorchAdapter.get_bounds` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_ويغت_إحصاءات` | `qoptlib.adapters.torch.TorchAdapter.get_weight_statistics` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_ويغتس` | `qoptlib.adapters.torch.TorchAdapter.get_weights` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_جلب_ويغتس_قائمة` | `qoptlib.adapters.torch.TorchAdapter.get_weights_list` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_ضبط_ويغتس` | `qoptlib.adapters.torch.TorchAdapter.set_weights` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_وبتيميز` | `qoptlib.adapters.torch.TorchAdapter.optimize` | دالة |
| `قوبتليب_ادابتيرس_تورتش_تورتش_ادابتير_يفالوات` | `qoptlib.adapters.torch.TorchAdapter.evaluate` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_اكلي` | `qoptlib.benchmarks.functions.Ackley` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_اكلي_جرادينت` | `qoptlib.benchmarks.functions.Ackley.gradient` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_بيل` | `qoptlib.benchmarks.functions.Beale` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_بيل_جرادينت` | `qoptlib.benchmarks.functions.Beale.gradient` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_بينتشمارك_فونكتيون` | `qoptlib.benchmarks.functions.BenchmarkFunction` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_بينتشمارك_فونكتيون_إلى_تينسور` | `qoptlib.benchmarks.functions.BenchmarkFunction.to_tensor` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_بينتشمارك_فونكتيون_جرادينت` | `qoptlib.benchmarks.functions.BenchmarkFunction.gradient` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_جلب_بينتشمارك_فونكتيونس` | `qoptlib.benchmarks.functions.get_benchmark_functions` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_راستريجين` | `qoptlib.benchmarks.functions.Rastrigin` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_راستريجين_جرادينت` | `qoptlib.benchmarks.functions.Rastrigin.gradient` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_روسينبروك` | `qoptlib.benchmarks.functions.Rosenbrock` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_روسينبروك_جرادينت` | `qoptlib.benchmarks.functions.Rosenbrock.gradient` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_ستشويفيل` | `qoptlib.benchmarks.functions.Schwefel` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_ستشويفيل_جرادينت` | `qoptlib.benchmarks.functions.Schwefel.gradient` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_سفير` | `qoptlib.benchmarks.functions.Sphere` | دالة |
| `قوبتليب_بينتشماركس_فونكتيونس_سفير_جرادينت` | `qoptlib.benchmarks.functions.Sphere.gradient` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير` | `qoptlib.opt.base.BaseOptimizer` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير_جلب_لر` | `qoptlib.opt.base.BaseOptimizer.get_lr` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير_حالة_قاموس` | `qoptlib.opt.base.BaseOptimizer.state_dict` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير_حمّل_حالة_قاموس` | `qoptlib.opt.base.BaseOptimizer.load_state_dict` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير_زيرو_جراد` | `qoptlib.opt.base.BaseOptimizer.zero_grad` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير_ستيب` | `qoptlib.opt.base.BaseOptimizer.step` | دالة |
| `قوبتليب_وبت_أساس_أساس_وبتيميزير_ضبط_لر` | `qoptlib.opt.base.BaseOptimizer.set_lr` | دالة |
| `قوبتليب_وبت_ادام_كوانتوم_ادام` | `qoptlib.opt.adam.QuantumAdam` | دالة |
| `قوبتليب_وبت_ادام_كوانتوم_ادام_حالة_قاموس` | `qoptlib.opt.adam.QuantumAdam.state_dict` | دالة |
| `قوبتليب_وبت_ادام_كوانتوم_ادام_حمّل_حالة_قاموس` | `qoptlib.opt.adam.QuantumAdam.load_state_dict` | دالة |
| `قوبتليب_وبت_تونيلينج_كوانتوم_تونيلينج` | `qoptlib.opt.tunneling.QuantumTunneling` | دالة |
| `قوبتليب_وبت_تونيلينج_كوانتوم_تونيلينج_حالة_قاموس` | `qoptlib.opt.tunneling.QuantumTunneling.state_dict` | دالة |
| `قوبتليب_وبت_تونيلينج_كوانتوم_تونيلينج_حمّل_حالة_قاموس` | `qoptlib.opt.tunneling.QuantumTunneling.load_state_dict` | دالة |
| `قوبتليب_وبت_رمسبروب_كوانتوم_RM_سبروب` | `qoptlib.opt.rmsprop.QuantumRMSprop` | دالة |
| `قوبتليب_وبت_رمسبروب_كوانتوم_RM_سبروب_حالة_قاموس` | `qoptlib.opt.rmsprop.QuantumRMSprop.state_dict` | دالة |
| `قوبتليب_وبت_رمسبروب_كوانتوم_RM_سبروب_حمّل_حالة_قاموس` | `qoptlib.opt.rmsprop.QuantumRMSprop.load_state_dict` | دالة |
| `قوبتليب_وبت_سجد_كوانتوم_SGD` | `qoptlib.opt.sgd.QuantumSGD` | دالة |
| `قوبتليب_وبت_سجد_كوانتوم_SGD_حالة_قاموس` | `qoptlib.opt.sgd.QuantumSGD.state_dict` | دالة |
| `قوبتليب_وبت_سجد_كوانتوم_SGD_حمّل_حالة_قاموس` | `qoptlib.opt.sgd.QuantumSGD.load_state_dict` | دالة |
