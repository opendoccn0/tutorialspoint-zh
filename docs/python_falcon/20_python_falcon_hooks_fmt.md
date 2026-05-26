# Python Falcon - 钩子

挂钩是用户定义的函数，当调用资源类中的特定响应程序方法以响应客户端请求时，这些函数会自动执行。Falcon支持前后挂钩。

除了可能需要的任何可选参数之外，还使用`req`、`resp`和`resource`类作为参数来定义要用作挂钩的函数。

```python
def hookfunction(req, resp, resource):
   . . . . .
   . . . . .
```

通过应用以下装饰器之一，这样的函数可以附加到单个响应程序或整个资源类 -

*   `@falcon.before(钩子函数)`
*   `@falcon.after(钩子函数)`

将 before 钩子应用到`on_post()`响应者 -

```python
@falcon.before(hookfunction)
def on_post(self, req, resp):
   . . .
   . . .
```

应用后钩 -

```python
@falcon.after(hookfunction)
def on_get(self, req, resp):
   . . .
   . . .
```

要装饰整个资源类，请使用类声明上方的装饰器 -

```python
@falcon.after(hookfunction)
class SomeResource:
 def on_get(self, req, resp):
   . . .
   . . .
   def on_post(self, req, resp):
   . . .
   . . .
```

在下面的示例中，我们有`StudentResource`类，其中定义了`on_get()`和`on_post()`响应程序。当 POST 请求发送一些数据时，将调用`on_post()`响应程序，并将用它创建的新`dict`对象添加到`students`列表中。

接收到的数据在处理之前需要进行验证。为此，定义了以下函数。它检查`percent`参数的值是否在 0 到 100 之间。只有当数据满足此条件时，才会将其传递给响应方。

```python
def checkinput(req, resp, resource,params):
   student = json.load(req.bounded_stream)
   if "name" not in student:
      raise falcon.HTTPBadRequest(
         title="Bad request", description="Bad input, name must be provided."
      )

   per=int(student['percent'])
   if per<0 or per>100:
      raise falcon.HTTPBadRequest(
         title="Bad request", description="Bad input, invalid percentage"
      )
   req.context.data = student
```

该函数作为`StudentResource`类的`on_post()`响应程序的挂钩应用。

```python
import falcon
import json
from waitress import serve
students = [
   {"id": 1, "name": "Ravi", "percent": 75.50},
   {"id": 2, "name": "Mona", "percent": 80.00},
   {"id": 3, "name": "Mathews", "percent": 65.25},
]
class StudentResource:
   def on_get(self, req, resp):
      resp.text = json.dumps(students)
      resp.status = falcon.HTTP_OK
      resp.content_type = falcon.MEDIA_JSON
   @falcon.before(checkinput)
   def on_post(self, req, resp):
      student = json.load(req.context.data)
      students.append(student)
      resp.text = "Student added successfully."
      resp.status = falcon.HTTP_OK
      resp.content_type = falcon.MEDIA_TEXT

   def on_get_student(self, req, resp, id):
      resp.text = json.dumps(students[id-1])
      resp.status = falcon.HTTP_OK
      resp.content_type = falcon.MEDIA_JSON
app = falcon.App()
app.add_route("/students", StudentResource())
if __name__ == '__main__':
   serve(app, host='0.0.0.0', port=8000)
```

让我们运行`Waitress`服务器并发起 POST 请求。

```bash
http POST localhost:8000/students id=4 percent=50
HTTP/1.1 400 Bad Request
Content-Length: 76
Content-Type: application/json
Date: Tue, 26 Apr 2022 14:49:07 GMT
Server: waitress
Vary: Accept {
   "description": "Bad input, name must be provided.",
   "title": "Bad request"
}
```

由于数据不包含`name`参数的值，因此会引发异常。

在另一个如下所示的 POST 请求中，`percent`参数的值无法满足所需的条件，因此出现异常。

```bash
http POST localhost:8000/students id=4 name="aaa" percent=500
HTTP/1.1 400 Bad Request
Content-Length: 72
Content-Type: application/json
Date: Tue, 26 Apr 2022 15:01:20 GMT
Server: waitress
Vary: Accept {
   "description": "Bad input, invalid percentage",
   "title": "Bad request"
}
```