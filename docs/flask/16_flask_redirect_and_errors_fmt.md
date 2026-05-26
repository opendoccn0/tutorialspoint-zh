# Flask – 重定向和错误

Flask 类有一个 `redirect()` 函数。调用时，它返回一个响应对象，并将用户重定向到具有指定状态代码的另一个目标位置。

`redirect()` 函数的原型如下：

```python
Flask.redirect(location, statuscode, response)
```

在上面的函数中：

*   `location` 参数是应将响应重定向到的 URL。
*   `statuscode` 是发送到浏览器标头的状态码，默认为 302。
*   `response` 参数用于实例化响应。

以下状态代码是标准化的：

*   `HTTP_300_MULTIPLE_CHOICES`
*   `HTTP_301_MOVED_PERMANENTLY`
*   `HTTP_302_FOUND`
*   `HTTP_303_SEE_OTHER`
*   `HTTP_304_NOT_MODIFIED`
*   `HTTP_305_USE_PROXY`
*   `HTTP_306_RESERVED`
*   `HTTP_307_TEMPORARY_REDIRECT`

默认状态代码是 `302`，代表 `'found'`。

在以下示例中，`redirect()` 函数用于在登录尝试失败时再次显示登录页面。

```python
from flask import Flask, redirect, url_for, render_template, request
# Initialize the Flask application
app = Flask(__name__)

@app.route('/')
def index():
   return render_template('log_in.html')

@app.route('/login',methods = ['POST', 'GET']) 
def login(): 
   if request.method == 'POST' and request.form['username'] == 'admin' :
      return redirect(url_for('success'))
   else:
      return redirect(url_for('index'))

@app.route('/success')
def success():
   return 'logged in successfully'

if __name__ == '__main__':
   app.run(debug = True)
```

## 错误处理

Flask 类具有带有错误代码的 `abort()` 函数。

```python
Flask.abort(code)
```

`code` 参数采用以下值之一：

*   `400` - 错误请求
*   `401` - 未经身份验证
*   `403` - 禁止
*   `404` - 未找到
*   `406` - 不可接受
*   `415` - 不支持的媒体类型
*   `429` - 请求太多

让我们对上面代码中的 `login()` 函数稍作修改。如果要显示“未经授权”页面，请将其替换为对 `abort(401)` 的调用，而不是重新显示登录页面。

```python
from flask import Flask, redirect, url_for, render_template, request, abort
app = Flask(__name__)

@app.route('/')
def index():
   return render_template('log_in.html')

@app.route('/login',methods = ['POST', 'GET'])
def login():
   if request.method == 'POST':
      if request.form['username'] == 'admin' :
         return redirect(url_for('success'))
      else:
         abort(401)
   else:
      return redirect(url_for('index'))

@app.route('/success')
def success():
   return 'logged in successfully'

if __name__ == '__main__':
   app.run(debug = True)
```