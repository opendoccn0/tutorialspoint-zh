# 鼻子测试 - 工具

* * *

nos.tools 模块提供了许多您可能会觉得有用的测试辅助工具，包括用于限制测试执行时间和测试异常的装饰器，以及在unittest.TestCase 中找到的所有相同的assertX 方法。

*   **ose.tools.ok_(expr, msg = None)** - 断言的简写。

*   **ose.tools.eq_(a, b, msg = None)** - 'assert a == b, “%r != %r” 的简写 % (a, b)

*   **ose.tools.make_decorator(func)** - 包装测试装饰器，以便正确复制装饰函数的元数据，包括nose的附加内容（即设置和拆卸）。

*   **ose.tools.raises(*exceptions)** - 测试必须引发预期异常之一才能通过。

*   **ose.tools.timed(limit)** - 测试必须在指定的时限内完成才能通过

*   **ose.tools.istest(func)** - 将函数或方法标记为测试的装饰器

*   **ose.tools.nottest(func)** - 将函数或方法标记为非测试的装饰器

## 参数化测试

Python 的测试框架unittest 没有一种运行参数化测试用例的简单方法。换句话说，您无法轻松地将参数从外部传递到**unittest.TestCase**中。

然而，pytest 模块端口以几种集成良好的方式测试参数化 -

*   **pytest.fixture()**允许您在夹具函数级别定义参数化。

*   **@pytest.mark.parametrize**允许在函数或类级别定义参数化。它为特定的测试函数或类提供多个参数/夹具集。

*   **pytest_generate_tests**允许实现您自己的自定义动态参数化方案或扩展。

第三方模块“nose-parameterized”允许使​​用任何 Python 测试框架进行参数化测试。可以从此链接下载 - [https://github.com/wolever/nose-parameterized](https://github.com/wolever/nose-parameterized)