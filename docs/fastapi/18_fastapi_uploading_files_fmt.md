# FastAPI - 上传文件

## HTML 表单

首先，要将文件发送到服务器，您需要使用 HTML 表单的 `enctype` 作为 `multipart/form-data`，并使用输入类型作为文件来呈现一个按钮，单击该按钮时您可以从文件系统选择文件。

```html
<html>
   <body>
      <form action="http://localhost:8000/uploader" method="POST" enctype="multipart/form-data">
         <input type="file" name="file" />
         <input type="submit"/>
      </form>
   </body>
</html>
```

请注意，表单的 `action` 参数为端点 `http://localhost:8000/uploader`，方法设置为 `POST`。

此 HTML 表单使用以下代码呈现为模板：

```python
from fastapi import FastAPI, File, UploadFile, Request
import uvicorn
import shutil
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/upload/", response_class=HTMLResponse)
async def upload(request: Request):
   return templates.TemplateResponse("uploadfile.html", {"request": request})
```

访问 `http://localhost:8000/upload/`。您应该通过“选择文件”按钮获取表格。单击它可以打开要上传的文件。

![FastAPI上传文件](img/2683a7bf2dde2cadcbb66aa379a94cb7.png)

## FastAPI 处理

上传操作由 FastAPI 中的 `UploadFile` 函数处理。

```python
from fastapi import FastAPI, File, UploadFile
import shutil

@app.post("/uploader/")
async def create_upload_file(file: UploadFile = File(...)):
   with open("destination.png", "wb") as buffer:
      shutil.copyfileobj(file.file, buffer)
   return {"filename": file.filename}
```

我们将使用 Python 中的 `shutil` 库将接收到的文件复制到服务器位置，名称为 `destination.png`。