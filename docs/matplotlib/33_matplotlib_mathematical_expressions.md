# Matplotlib - 数学表达式

* * *

您可以在任何 Matplotlib 文本字符串中使用 TeXmarkup 子集，方法是将其放置在一对美元符号 ($) 内。

```
# math text
plt.title(r'$\alpha > \beta$')

```

要制作下标和上标，请使用“_”和“^”符号 -

```
r'$\alpha_i> \beta_i$'

import numpy as np
import matplotlib.pyplot as plt
t = np.arange(0.0, 2.0, 0.01)
s = np.sin(2*np.pi*t)

plt.plot(t,s)
plt.title(r'$\alpha_i> \beta_i$', fontsize=20)

plt.text(0.6, 0.6, r'$\mathcal{A}\mathrm{sin}(2 \omega t)$', fontsize = 20)
plt.text(0.1, -0.5, r'$\sqrt{2}$', fontsize=10)
plt.xlabel('time (s)')
plt.ylabel('volts (mV)')
plt.show()

```

上面的代码行将生成以下输出 -

![数学表达式](img/fd7bc2094745a0a5e021466cafda4135.png)