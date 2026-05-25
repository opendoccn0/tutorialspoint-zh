# Erlang - 网络编程

* * *

在 Erlang 中，**inets 库**可用于在 Erlang 中构建 Web 服务器。让我们看一下 Erlang 中可用于 Web 编程的一些函数。可以实现 HTTP 服务器（也称为 httpd）来处理 HTTP 请求。

服务器实现了许多功能，例如 -

*   安全套接字层 (SSL)
*   Erlang 脚本接口 (ESI)
*   通用网关接口 (CGI)
*   用户身份验证（使用 Mnesia、Dets 或纯文本数据库）
*   通用日志文件格式（带或不带 disk_log(3) 支持）
*   URL别名
*   动作映射
*   目录列表

第一项工作是通过命令启动网络库。

```
inets:start()

```

下一步就是实现inets库的start函数，这样就可以实现web服务器了。

以下是在 Erlang 中创建 Web 服务器进程的示例。

### 例如

```
-module(helloworld). 
-export([start/0]). 

start() ->
   inets:start(), 
   Pid = inets:start(httpd, [{port, 8081}, {server_name,"httpd_test"}, 
   {server_root,"D://tmp"},{document_root,"D://tmp/htdocs"},
   {bind_address, "localhost"}]), io:fwrite("~p",[Pid]).

```

上述程序需要注意以下几点。

*   端口号必须是唯一的并且不被任何其他程序使用。httpd**服务**将在此端口号上启动。

*   server_root和**document_root****是**强制参数。

### 输出

以下是上述程序的输出。

```
{ok,<0.42.0>}

```

要在 Erlang 中实现**Hello world Web 服务器**，请执行以下步骤 -

**步骤 1** - 实现以下代码 -

```
-module(helloworld). 
-export([start/0,service/3]). 

start() ->
   inets:start(httpd, [ 
      {modules, [ 
         mod_alias, 
         mod_auth, 
         mod_esi, 
         mod_actions, 
         mod_cgi, 
         mod_dir,
         mod_get, 
         mod_head, 
         mod_log, 
         mod_disk_log 
      ]}, 

      {port,8081}, 
      {server_name,"helloworld"}, 
      {server_root,"D://tmp"}, 
      {document_root,"D://tmp/htdocs"}, 
      {erl_script_alias, {"/erl", [helloworld]}}, 
      {error_log, "error.log"}, 
      {security_log, "security.log"}, 
      {transfer_log, "transfer.log"}, 

      {mime_types,[ 
         {"html","text/html"}, {"css","text/css"}, {"js","application/x-javascript"} ]} 
   ]). 

service(SessionID, _Env, _Input) -> mod_esi:deliver(SessionID, [ 
   "Content-Type: text/html\r\n\r\n", "<html><body>Hello, World!</body></html>" ]).

```

**步骤 2** - 运行代码如下。**编译上述文件，然后在erl**中运行以下命令。

```
c(helloworld).

```

您将得到以下输出。

```
{ok,helloworld}

```

下一个命令是 -

```
inets:start().

```

您将得到以下输出。

```
ok

```

下一个命令是 -

```
helloworld:start().

```

您将得到以下输出。

```
{ok,<0.50.0>}

```

**步骤 3** - 您现在可以访问 url - **http://localhost:8081/erl/hello_world:service**。