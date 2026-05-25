# Pycharm - 控制台

* * *

PyCharm 有一个成熟的 Python 控制台，具有完整的代码完成功能，可在选项菜单**“工具”->“运行 Python 控制台”中找到。**

![运行控制台](img/c787cc4bf85feec3513132375ce40835.png)

考虑上一章中提到的代码，如下所示 -

```
message = 'GIEWIVrGMTLIVrHIQS' #encrypted message
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
for key in range(len(LETTERS)):
   translated = ''
   for symbol in message:
      if symbol in LETTERS:
         num = LETTERS.find(symbol)
         num = num - key
         if num < 0:
            num = num + len(LETTERS)
         translated = translated + LETTERS[num]
      else:
         translated = translated + symbol
   print('Hacking key #%s: %s' % (key, translated))

```

现在，让我们在控制台的帮助下运行代码来执行脚本以获得所需的输出，如下所示。

![所需输出](img/f50e294819fb1ba7fec540b0cd3c70ab.png)

您可以观察输出，如下所示 -

![最终输出](img/9e83a4ec213f14dce6f5852f0cbbcc2d.png)