# Behave - 排除测试

* * *

我们可以通过文件名将正在执行的文件排除在执行之外。

假设，features 文件夹中有多个特征文件。在计算机上可以看到以下屏幕 -

![排除测试](img/2ee832c3c0c8740515604204bf21efbf.png)

执行命令behave时，输出将如下 -

![支付功能](img/9aadca950cce5d9f48bd7c39a9a53f15.png)

如果我们必须只运行功能文件**Payment.feature**并排除**Payment1.feature**，则必须传递命令行参数**--e**或**--exclude**，后跟正则表达式的模式。

执行命令**behave --exclude *1.feature**时，输出如下 -

![执行中](img/1bc8ecfe1ec92431c9fe3e0f29a1c49f.png)

输出显示与**Payment.feature文件名一起****传递的一项功能**。此外，Payment1.feature 不包含在运行中。