# FastAPI-开放API

* * *

在浏览器中输入以下 URL，即可自动生成交互式文档。

```
http://127.0.0.1:8000/docs

```

FastAPI 使用 Swagger UI 来生成此文档。浏览器将显示以下内容 -

![FastAPI 开放API](img/e7909a749b357a71686a1fc4fe4b8fe4.png)

单击**“尝试”**按钮，然后单击随后出现的**“执行”按钮。**

![FastAPI OpenAPI1](img/f5910a69e040916085034456becc9283.png)

您可以看到内部执行的**Curl**命令、请求 URL、响应标头以及服务器响应的 JSON 格式。

**FastAPI 使用OpenAPI**规范生成架构。规范决定了如何定义API路径、路径参数等。OpenAPI标准定义的API schema决定了如何使用JSON Schema发送数据。从浏览器访问 http://127.0.0.1:8000/openapi.json。将显示格式整齐的 JSON 响应，如下所示 -

```
{
   "openapi": "3.0.2",
   "info": {
      "title": "FastAPI",
      "version": "0.1.0"
   },
   "paths": {
      "/": {
         "get": {
            "summary": "Index",
            "operationId": "index__get",
            "responses": {
               "200": {
                  "description": "Successful Response",
                  "content": {
                     "application/json": {
                        "schema": {}
                     }
                  }
               }
            }
         }
      }
   }
}

```

**FastAPI还支持Redoc**提供的另一种自动文档方法（[https://github.com/Redocly/redoc](https://github.com/Redocly/redoc)）。

在浏览器地址栏中输入 http://localhost:8000/redoc 作为 URL。

![FastAPI GitHub](img/6355c112468d7eadb17e537635718109.png)