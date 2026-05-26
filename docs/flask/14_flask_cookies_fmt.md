# 烧瓶 – cookie

cookie 以文本文件的形式存储在客户端的计算机上。其目的是记住和跟踪与客户使用情况相关的数据，以获得更好的访问者体验和网站统计数据。

`Request` 对象包含cookie 的属性。它是客户端传输的所有 cookie 变量及其相应值的字典对象。除此之外，cookie 还存储其到期时间、站点路径和域名。

在 Flask 中，cookie 是在响应对象上设置的。使用 `make_response()` 函数从视图函数的返回值中获取响应对象。之后，使用响应对象的 `set_cookie()` 函数来存储cookie。

读回 cookie 很容易。`request.cookies` 属性的 `get()` 方法用于**读取**cookie。

在以下 Flask 应用程序中，当您访问 `"/"` URL 时，会打开一个简单的表单。

```python
@app.route('/')
def index():
   return render_template('index.html')
```

此 HTML 页面包含一个文本输入。

```html
<html>
   <body>
      <form action = "/setcookie" method = "POST">
         <p><h3>Enter userID</h3></p>
         <p><input type = 'text' name = 'nm'/></p>
         <p><input type = 'submit' value = 'Login'/></p>
      </form>
   </body>
</html>
```

该表单将发布到 `"/setcookie"` URL。关联的视图函数设置 Cookie 名称 `userID` 并呈现另一个页面。

```python
@app.route('/setcookie', methods = ['POST', 'GET'])
def setcookie():
   if request.method == 'POST':
      user = request.form['nm']

   resp = make_response(render_template('readcookie.html'))
   resp.set_cookie('userID', user)

   return resp
```

`"readcookie.html"` 包含指向另一个视图函数 `getcookie()` 的超链接，该函数在浏览器中读回并显示 cookie 值。

```python
@app.route('/getcookie')
def getcookie():
   name = request.cookies.get('userID')
   return '<h1>welcome '+name+'</h1>'
```

运行应用程序并访问 `http://localhost:5000/`

![读取 Cookie HTML](img/1d1c060c06152b371e90ba3228118708.png)

设置 cookie 的结果显示如下 -

![设置Cookie的结果](img/5f14351f08dcbe508ee0a6dc4f87d587.png)

读回cookie的输出如下所示。

![读取 Cookie 返回](img/755ca0390695d23cd46e7042e0ccd419.png)