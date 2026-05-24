# Flask – 可变规则

* * *

通过向规则参数添加可变部分，可以动态构建 URL。该变量部分标记为**<variable-name>**。它作为关键字参数传递给与规则关联的函数。

**在下面的示例中， route()**装饰器的规则参数包含附加到 URL **'/hello'的****<name>**变量部分。因此，如果在浏览器中输入**http://localhost:5000/hello/TutorialsPoint作为****URL ，则****“TutorialPoint”**将作为参数提供给**hello()**函数。

 ******```
from flask import Flask
app = Flask(__name__)

@app.route('/hello/<name>')
def hello_name(name):
   return 'Hello %s!' % name

if __name__ == '__main__':
   app.run(debug = True)

```

将上述脚本保存为**hello.py**并从 Python shell 运行它。接下来，打开浏览器并输入 URL **http://localhost:5000/hello/TutorialsPoint。**

以下输出将显示在浏览器中。

```
Hello TutorialsPoint!

```

除了默认的字符串变量部分之外，还可以使用以下转换器构建规则 -

| 先生。 | 转换器及说明 |
| 1 | **整数**接受整数 |
| 2 | **漂浮**对于浮点值 |
| 3 | **小路**接受用作目录分隔符的斜杠 |

在下面的代码中，使用了所有这些构造函数。

```
from flask import Flask
app = Flask(__name__)

@app.route('/blog/<int:postID>')
def show_blog(postID):
   return 'Blog Number %d' % postID

@app.route('/rev/<float:revNo>')
def revision(revNo):
   return 'Revision Number %f' % revNo

if __name__ == '__main__':
   app.run()

```

从 Python Shell 运行上述代码。在浏览器中访问URL **http://localhost:5000/blog/11 。**

给定的数字用作**show_blog()**函数的参数。浏览器显示以下输出 -

```
Blog Number 11

```

在浏览器中输入此 URL - **http://localhost:5000/rev/1.1**

revision **()**函数采用浮点数作为参数。以下结果出现在浏览器窗口中 -

```
Revision Number 1.100000

```

Flask 的 URL 规则基于**Werkzeug 的**路由模块。这可确保形成的 URL 是唯一的，并且基于 Apache 制定的先例。

考虑以下脚本中定义的规则 -

```
from flask import Flask
app = Flask(__name__)

@app.route('/flask')
def hello_flask():
   return 'Hello Flask'

@app.route('/python/')
def hello_python():
   return 'Hello Python'

if __name__ == '__main__':
   app.run()

```

这两个规则看起来很相似，但在第二个规则中，使用了尾部斜杠**(/) 。**结果，它成为规范的 URL。因此，使用**/python**或**/python/**返回相同的输出。但是，在第一条规则的情况下，**/flask/** URL 会导致**404 Not Found**页面。******