# Python-路由

* * *

路由是将 URL 直接映射到创建网页的代码的机制。它有助于更​​好地管理网页的结构，并显着提高网站的性能，并且进一步的增强或修改变得非常简单。在Python中，路由在大多数Web框架中都是实现的。我们将在本章中 看到来自**Flask** Web 框架的示例。

# Flask 中的路由

Flask 中的route **()**装饰器用于将 URL 绑定到函数。因此，当浏览器中提到 URL 时，就会执行该函数以给出结果。这里，URL **'/hello'**规则绑定到**hello_world()**函数。因此，如果用户访问**http://localhost:5000/ URL，** **hello_world()**函数的输出将在浏览器中呈现。

```
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
   return 'Hello Tutorialspoint'

if __name__ == '__main__':
   app.run()

```

当我们运行上面的程序时，我们得到以下输出 -

```
 * Serving Flask app "flask_route" (lazy loading)
 * Environment: production
   WARNING: Do not use the development server in a production environment.
   Use a production WSGI server instead.
 * Debug mode: off
 * Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
127.0.0.1 - - [06/Aug/2018 08:48:45] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [06/Aug/2018 08:48:46] "GET /favicon.ico HTTP/1.1" 404 -
127.0.0.1 - - [06/Aug/2018 08:48:46] "GET /favicon.ico HTTP/1.1" 404 -

```

我们打开浏览器并指向 URL **http://localhost:5000/**以查看函数执行的结果。

![路由_1.png](img/41ca728fd91176ce1d30dffa9b6d6cbb.png)

# 使用 URL 变量

我们可以使用路由传递 URL 变量来动态构建 URL。为此，我们使用 url_for() 函数，该函数接受函数名称作为第一个参数，其余参数作为 URL 规则的变量部分。

在下面的示例中，我们将函数名称作为参数传递给 url_for 函数，并在执行这些行时打印出结果。

```
from flask import Flask, url_for
app = Flask(__name__)

@app.route('/')
def index(): pass

@app.route('/login')
def login(): pass

@app.route('/user/')
def profile(username): pass

with app.test_request_context():
    print url_for('index')
    print url_for('index', _external=True)
    print url_for('login')
    print url_for('login', next='/')
    print url_for('profile', username='Tutorials Point') 
```

当我们运行上面的程序时，我们得到以下输出 -

```
/
http://localhost/
/login
/login?next=%2F
/user/Tutorials%20Point

```

# 重定向

我们可以使用重定向功能，通过路由将用户重定向到另一个 URL。我们提到新的 URL 作为函数的返回值，该函数应该重定向用户。当我们在修改现有网页时暂时将用户转移到其他页面时，这非常有用。

```
from flask import Flask, abort, redirect, url_for
app = Flask(__name__)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login')
def login():
    abort(401)
#    this_is_never_executed()

```

当执行上述代码时，基本 URL 会转到使用 abort 函数的登录页面，以便登录页面的代码永远不会被执行。