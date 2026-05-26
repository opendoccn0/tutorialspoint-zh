# FastAPI - 安装子应用程序

如果您有两个独立的 FastAPI 应用程序，则可以将其中一个安装在另一个之上。挂载的应用程序称为子应用程序。`app.mount()`方法在主应用程序的特定路径中添加另一个完全“独立”的应用程序。然后，它负责处理该路径下的所有内容，并在该子应用程序中声明路径操作。

让我们首先声明一个简单的 FastAPI 应用程序对象，用作顶级应用程序。

```python
from fastapi import FastAPI
app = FastAPI()
@app.get("/app")
def mainindex():
   return {"message": "Hello World from Top level app"}
```

然后创建另一个应用程序对象`subapp`并添加自己的路径操作。

```python
subapp = FastAPI()
@subapp.get("/sub")
def subindex():
   return {"message": "Hello World from sub app"}
```

使用`mount()`方法将此子应用程序对象安装到主应用程序上。需要的两个参数是 URL 路由和子应用程序的名称。

```python
app.mount("/subapp", subapp)
```

主应用程序和子应用程序都将拥有自己的文档，可以使用 Swagger UI 检查。

![FastAPI挂载子应用](img/20f645c531e79c100fbaf994938d9f61.png)

子应用程序的文档位于 http://localhost:8000/subapp/docs

![FastAPI挂载子应用](img/ec9e78a0decbbe08ac0de1c6b48428cd.png)