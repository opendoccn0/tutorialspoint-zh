# Flask – HTTP 方法

Http协议是万维网数据通信的基础。该协议定义了从指定 URL 检索数据的不同方法。

下表总结了不同的 http 方法：

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | **GET** 以未加密的形式将数据发送到服务器。最常用的方法。 |
| 2 | **HEAD** 与 GET 相同，但没有响应正文。 |
| 3 | **POST** 用于将 HTML 表单数据发送到服务器。服务器不会缓存通过 POST 方法接收的数据。 |
| 4 | **PUT** 将目标资源的所有当前表示替换为上传的内容。 |
| 5 | **DELETE** 删除 URL 给出的目标资源的所有当前表示。 |

默认情况下，Flask 路由响应 `GET` 请求。但是，可以通过向 `route()` 装饰器提供 `methods` 参数来更改此首选项。

## POST 方法示例

为了演示 `POST` 方法在 URL 路由中的使用，首先让我们创建一个 HTML 表单并使用 `POST` 方法将表单数据发送到 URL。

将以下脚本保存为 `login.html`：

```html
<html>
   <body>
      <form action="http://localhost:5000/login" method="post">
         <p>输入名称：</p>
         <p><input type="text" name="nm"/></p>
         <p><input type="submit" value="提交"/></p>
      </form>
   </body>
</html>
```

现在在 Python shell 中输入以下脚本：

```python
from flask import Flask, redirect, url_for, request
app = Flask(__name__)

@app.route('/success/<name>')
def success(name):
   return '欢迎 %s' % name

@app.route('/login',methods = ['POST', 'GET'])
def login():
   if request.method == 'POST':
      user = request.form['nm']
      return redirect(url_for('success', name=user))
   else:
      user = request.args.get('nm')
      return redirect(url_for('success', name=user))

if __name__ == '__main__':
   app.run(debug = True)
```

开发服务器开始运行后，在浏览器中打开 `login.html`，在文本字段中输入名称，然后单击“提交”。

![POST方法示例](img/ef89fa6f7045b3f8cd7661d4b724f20a.png)

表单数据被 POST 到表单标签的 `action` 子句中的 URL。

`http://localhost/login` 映射到 `login()` 函数。由于服务器已通过 `POST` 方法接收数据，因此从表单数据中获取的 `nm` 参数值通过以下方式获得：

```python
user = request.form['nm']
```

它作为变量部分传递到 `"/success"` URL。浏览器在窗口中显示欢迎消息。

![欢迎辞](img/78b4819e535953f3cdb9228ecd90c21e.png)

将 `login.html` 中的方法参数更改为 `"GET"`，然后在浏览器中再次打开。服务器通过 `GET` 方法接收数据。`nm` 参数的值现在通过以下方式获得：

```python
user = request.args.get('nm')
```

这里，`args` 是字典对象，包含表单参数对及其相应值的列表。与之前一样，与 `nm` 参数对应的值将传递到 `/success` URL。