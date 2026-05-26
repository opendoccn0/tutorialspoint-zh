# IPython - 导入 Python Shell 代码

## 从标准 Python Shell 导入代码

IPython 可以使用默认`>>>`提示符和另一个 IPython 会话从标准 Python 控制台读取数据。以下屏幕截图显示了用标准 Python shell 编写的 for 循环 -

![标准 Python Shell 循环](img/6a8064632996ee48f83926da26a04a59.png)

```
for i in range(3):
    print(i)
```

复制代码（以及 Python 提示符）并将其粘贴到 IPython 输入单元中。IPython 智能过滤掉输入提示（`>>>`和`...`）或 IPython 提示（`In [N]:`和`...:`）

![IPython 输入单元](img/56d3176f8d8f4378dbc5a9b72dde3c18.png)

## 在 IPython 会话间导入代码

同样，一个 IPython 会话中的代码可以粘贴到另一个会话中。下面给出的第一个屏幕截图显示了一个 IPython 窗口中`SayHello()`函数的定义 -

![IPython窗口](img/ab8e4057287d79a523ab3009da3fe555.png)

现在，让我们选择代码并粘贴到另一个 IPython shell 中并调用`SayHello()`函数。

![IPython shell Cmd](img/1d3362dbba6e62f32d6fbcf634725aac.png)