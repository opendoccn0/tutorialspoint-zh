# Pycharm - 改进和编写代码

* * *

PyCharm 包含用于编写具有对 Python 有效的适当缩进的代码的各种标准。这使得提高代码标准并在 PyCharm 编辑器中编写完整代码变得很有趣。

## 提高代码完成度

PyCharm 中的代码完成确实是独一无二的。您可以使用许多其他功能进一步增强它。请注意，编辑器提供了代码块的开始和结束。**考虑一个名为demo.py**的文件，其中包含以下代码 -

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

代码使用以下结构完成 -

![完整代码](img/69280fdd44b1678f2bedd875d51d8c57.png)

如果屏幕上出现此弹出窗口时按 Ctrl + 空格键，您可以看到更多代码完成选项 -

![空格键选项](img/20d34885ccec5d76ca655b63f0112e87.png)

## 意图 行动

PyCharm 包含特定于意图的操作，其快捷键是**Alt+Enter**。工作意图最重要的例子是在字符串中使用语言注入。

下面给出的屏幕截图显示了意图操作的工作原理 -

![意图 行动](img/748a6a1b7d11f541d42a981250ce6a26.png)

请注意，我们可以在 PyCharm Editor 中插入多种不同语言的意图动作。