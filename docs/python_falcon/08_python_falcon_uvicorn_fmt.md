# 蟒蛇Falcon - Uvicorn

## Uvicorn 特性

Uvicorn 使用`uvloop`和`httptools`库。它还提供对 HTTP/2 和 WebSockets 的支持，这是 WSGI 无法处理的。`uvloop`类似于内置的`asyncio`事件循环。`httptools`库处理 http 协议。

## 启动 Falcon 应用

Falcon 的 ASGI 兼容应用程序使用以下命令在 Uvicorn 服务器上启动：

```
Uvicorn hellofalcon:app – reload
```

`--reload`选项启用调试模式，这样`app.py`中的任何更改都会自动反映，并且客户端浏览器上的显示会自动刷新。此外，可以使用以下命令行选项：

| 选项 | 描述 |
| :--- | :--- |
| `--host` 文本 | 将套接字绑定到该主机。[默认127.0.0.1] |
| `--port` 整数 | 将套接字绑定到此端口。[默认8000] |
| `--uds` 文本 | 绑定到 UNIX 域套接字。 |
| `--fd` 整数 | 从此文件描述符绑定到套接字。 |
| `--reload` | 启用自动重新加载。 |
| `--reload-dir` 路径 | 显式设置重新加载目录，默认当前工作目录。 |
| `--reload-include` 文本 | 观看时包含文件。默认情况下包含`*.py`。 |
| `--reload-exclude` 文本 | 监视文件时排除。 |
| `--reload-delay` 浮点 | 上一次检查和下一次检查之间的延迟默认 0.25 |
| `--loop` [auto|asyncio|uvloop] | 事件循环实现。[默认 auto] |
| `--http` [auto|h11|httptools] | HTTP协议的实现。[默认 auto] |
| `--interface` [auto|asgi|wsgi] | 选择应用程序界面。[默认 auto] |
| `--env-file` 路径 | 环境配置文件。 |
| `--log-config` 路径 | 记录配置文件。支持的格式`.ini`、`.json`、`.yaml`。 |
| `--version` | 显示 Uvicorn 版本并退出。 |
| `--app-dir` 文本 | 在指定目录（默认当前目录）下查找APP。 |
| `--help` | 显示此消息并退出。 |

## 从程序内部启动

Uvicorn 服务器也可以从程序内部启动，而不是通过上面的命令行。为此，导入`uvicorn`模块并调用`uvicorn.run()`方法，如下所示：

```
import uvicorn
if __name__ == "__main__":
   uvicorn.run("hellofalcon:app", host="0.0.0.0", port=8000, reload=True)
```

相应地更改`hellofalcon.py`代码，并从命令提示符执行相同的代码。结果可以通过`curl`命令或在浏览器中验证，如前所述。