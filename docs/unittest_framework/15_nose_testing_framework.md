# 鼻子测试 - 框架

* * *

**py.test**获得现代外观的第二年，nose 项目于 2005 年发布。它由 Jason Pellerin 编写，支持 py.test 开创的相同测试习惯，但在一个更易于安装和维护的包中。

鼻子模块可以在 pip 实用程序**的**帮助下安装

```
pip install nose

```

这将在当前的Python发行版中安装nose模块以及nosetest.exe，这意味着可以使用此实用程序以及使用-m开关来运行测试。

```
C:\python>nosetests –v test_sample.py
Or
C:\python>python –m nose test_sample.py

```

**当然，**nose从****unittest.TestCase**子类收集测试。我们还可以编写简单的测试函数，以及不是unittest.TestCase子类的测试类。鼻子还提供了许多有用的功能来编写定时测试、异常测试和其他常见用例。**

 ****鼻子**自动收集测试。无需手动将测试用例收集到测试套件中。运行测试是有响应的，因为一旦加载第一个测试模块，**nose就开始运行测试。**

与单元测试模块一样，**nose**支持包、模块、类和测试用例级别的固定装置，因此可以尽可能少地进行昂贵的初始化。

## 基本用法

让我们考虑一下nosetest.py，它与之前使用的脚本类似 -

```
# content of nosetest.py
def func(x):
   return x + 1

def test_answer():
   assert func(3) == 5

```

为了运行上述测试，请使用以下命令行语法 -

```
C:\python>nosetests –v nosetest.py

```

控制台上显示的输出如下 -

```
nosetest.test_answer ... FAIL
================================================================
FAIL: nosetest.test_answer
----------------------------------------------------------------------
Traceback (most recent call last):
   File "C:\Python34\lib\site-packages\nose\case.py", line 198, in runTest
      self.test(*self.arg)
   File "C:\Python34\nosetest.py", line 6, in test_answer
      assert func(3) == 5
AssertionError
----------------------------------------------------------------------
Ran 1 test in 0.000s
FAILED (failures = 1)

```

**通过在上面的命令行中使用**with-doctest选项，** **nose**可以与 DocTest 集成。**

 **```
\nosetests --with-doctest -v nosetest.py

```

您可以在测试脚本中使用**鼻子-**

```
import nose
nose.main()

```

如果您不希望测试脚本在成功时以 0 退出，在失败时以 1 退出（如unittest.main），请使用nose.run() 代替 -

```
import nose
result = nose.run()

```

如果测试运行成功，结果将为 true；如果失败或引发未捕获的异常，结果将为 false。

**鼻子**支持包、模块、类和测试级别的固定装置（设置和拆卸方法）。与 py.test 或 unittest 固定装置一样，安装程序始终在任何测试（或测试包和模块的测试集合）之前运行；如果安装成功完成，则拆卸将运行，无论测试运行的状态如何。****