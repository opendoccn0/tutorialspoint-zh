# Python - 文本翻译

* * *

从一种语言到另一种语言的文本翻译在各种网站上变得越来越普遍，因为它们迎合了国际受众。帮助我们做到这一点的Python包叫做translate。

该软件包可以通过以下方式安装。它提供主要语言的翻译。

```
pip install translate

```

下面是将一个简单的句子从英语翻译成德语的示例。默认语言为英语。

```
from translate import Translator
translator= Translator(to_lang="German")
translation = translator.translate("Good Morning!")
print translation

```

当我们运行上面的程序时，我们得到以下输出 -

```
Guten Morgen!

```

## 任意两种语言之间

如果我们需要指定源语言和目标语言，那么我们可以像下面的程序一样指定它。

```
from translate import Translator
translator= Translator(from_lang="german",to_lang="spanish")
translation = translator.translate("Guten Morgen")
print translation

```

当我们运行上面的程序时，我们得到以下输出 -

```
Buenos días

```