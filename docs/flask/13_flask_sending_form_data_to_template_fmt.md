# Flask – 将表单数据发送到模板

## 概念介绍

我们已经看到可以在 URL 规则中指定 http 方法。触发的函数接收到的表单数据可以以字典对象的形式收集并转发到模板以呈现在相应的网页上。

在以下示例中，`/` URL 呈现一个具有表单的网页 (`student.html`)。填写的数据将发布到触发 `result()` 函数的 `/result` URL。

`result()` 函数收集字典对象中 `request.form` 中存在的表单数据，并将其发送到 `result.html` 进行渲染。

该模板动态呈现表单数据的 HTML 表。

## Python 代码

下面给出的是应用程序的 Python 代码：

```python
from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def student():
   return render_template('student.html')

@app.route('/result',methods = ['POST', 'GET'])
def result():
   if request.method == 'POST':
      result = request.form
      return render_template("result.html",result = result)

if __name__ == '__main__':
   app.run(debug = True)
```

## HTML 模板

下面给出的是 `student.html` 的 HTML 脚本：

```html
<html>
   <body>
      <form action = "http://localhost:5000/result" method = "POST">
         <p>Name <input type = "text" name = "Name" /></p>
         <p>Physics <input type = "text" name = "Physics" /></p>
         <p>Chemistry <input type = "text" name = "chemistry" /></p>
         <p>Maths <input type ="text" name = "Mathematics" /></p>
         <p><input type = "submit" value = "submit" /></p>
      </form>
   </body>
</html>
```

模板代码 (`result.html`) 如下：

```html
<!doctype html>
<html>
   <body>
      <table border = 1>
         {% for key, value in result.items() %}
            <tr>
               <th> {{ key }} </th>
               <td> {{ value }} </td>
            </tr>
         {% endfor %}
      </table>
   </body>
</html>
```

## 运行与结果

运行 Python 脚本并在浏览器中输入 URL `http://localhost:5000/`。

![提交分数](img/90cca162d65059f205b34b2d1f9059ae.png)

单击“提交”按钮后，表单数据将以 HTML 表格的形式呈现在 `result.html` 上。

![分数表](img/7375477a83e1e3b5935d4bdd74b4d882.png)