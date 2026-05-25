# Python Falcon - 测试

* * *

Falcon 的测试模块是 Falcon 应用程序的功能测试框架。它包含各种测试类和实用函数来支持功能测试。测试框架支持**unittest**和**pytest**。

我们将使用以下脚本（**myapp.py**）来演示测试功能。它包含一个**HelloResource**类，该类带有一个**on_get()**响应程序，该响应程序呈现 Hello World 的 JSON 响应。create **()函数返回 Falcon 的 Application 对象，该对象添加了通过****“/”** URL注册的路由。

```
from waitress import serve
import falcon
import json
class HelloResource:
   def on_get(self, req, resp):
      """Handles GET requests"""
      resp.text=json.dumps({"message":"Hello World"})

   # This is the default status
   resp.status = falcon.HTTP_200

   # Default is JSON, so override
   resp.content_type = falcon.MEDIA_JSON 
def create():
   app = falcon.App()
   hello = HelloResource()
   app.add_route('/', hello)
   return app
app=create()
if __name__ == '__main__':
   serve(app, host='0.0.0.0', port=8000)

```

## 使用单元测试

test.TestCase扩展了**unittest，以促进****使用**Falcon 编写的WSGI/ASGI 应用程序的功能测试。我们需要继承这个基类并编写测试。

 **TestCase子类中的测试函数的名称为**simulate_*()**，其中**“*”**代表HTTP方法，如GET、POST等。这意味着我们必须获取**simulate_get()**函数的结果并将其与预期结果进行比较通过断言函数。

Simulate **_*()**函数接收两个参数。

```
simulate_*(app, route)

```

**以下是test-myapp.py**的代码。它执行**simulate_get()**函数并用预期结果断言其结果，并指示测试是否失败或通过。

```
from falcon import testing
import myapp
class MyTestCase(testing.TestCase):
   def setUp(self):
      super(MyTestCase, self).setUp()
      self.app = myapp.create()
class TestMyApp(MyTestCase):
   def test_get_message(self):
      doc = {'message': 'Hello world!'}
      result = self.simulate_get('/')
      self.assertEqual(result.json, doc)
if '__name__'=='__main__':
   unittest.main()

```

在以下命令的帮助下运行上述测试 -

```
python -m unittest test-myapp.py
F
==============================================================
FAIL: test_get_message (test-myapp.TestMyApp)
--------------------------------------------------------------
Traceback (most recent call last):
   File "E:\falconenv\test-myapp.py", line 17, in test_get_message
   self.assertEqual(result.json, doc)
AssertionError: {'message': 'Hello World'} != {'message':
'Hello world!'}
- {'message': 'Hello World'}
? ^
+ {'message': 'Hello world!'}
? ^ +
--------------------------------------------------------------
Ran 1 test in 0.019s
FAILED (failures=1)

```

## 使用 Pytest

要使用 PyTest 框架执行测试，您需要使用 PIP 实用程序安装它。

```
pip3 install pytest

```

要运行**测试**函数，我们需要一个**testing.TestClient**类的对象。它模拟 WSGI 和 ASGI 应用程序的请求。该对象首先通过将 Falcon 应用程序对象作为参数来获得。

我们运行**simulate_*()**函数并用预期输出断言其结果来决定测试是失败还是通过。在这两个示例中，测试都失败，因为 Hello World 消息中“W”的大小写不同。响应者返回大写“W”，而测试函数则返回小写。

```
from falcon import testing
import pytest
import myapp
@pytest.fixture()
def client():
   return testing.TestClient(myapp.create())
def test_get_message(client):
   doc = {'message': 'Hello world!'}
   result = client.simulate_get('/')
   assert result.json == doc

```

使用以下命令运行上述测试 -

```
pytest test-myapp.py –v
=========== test session starts ==========================
platform win32 -- Python 3.8.6, pytest-7.1.2, pluggy-1.0.0 --
e:\falconenv\scripts\python.exe
cachedir: .pytest_cache
rootdir: E:\falconenv
plugins: anyio-3.5.0
collected 1 item
test-myapp.py::test_get_message FAILED
[100%]
==================== FAILURES =======================
_____________________________________________________
test_get_message
_____________________________________________________
client = <falcon.testing.client.TestClient object at 0x0000000003EAA6A0>
def test_get_message(client):
   doc = {'message': 'Hello world!'}
   result = client.simulate_get('/')
> assert result.json == doc
E AssertionError: assert {'message': 'Hello World'} ==
{'message': 'Hello world!'}
E Differing items:
E {'message': 'Hello World'} != {'message': 'Hello world!'}
E Full diff:
E - {'message': 'Hello world!'}
E ? ^ -
E + {'message': 'Hello World'}
E ? ^
test-myapp.py:42: AssertionError
============ short test summary info ==================
FAILED test-myapp.py::test_get_message - AssertionError:
assert {'message': 'Hello World'} == {'message': 'Hello
world!'}
============ 1 failed in 4.11s ========================

```**