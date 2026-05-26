# JSON 与 Ajax

AJAX 是异步 JavaScript 和 XML，它作为一组相互关联的 Web 开发技术在客户端使用，以创建异步 Web 应用程序。根据 AJAX 模型，Web 应用程序可以异步地从服务器发送和检索数据，而不会干扰现有页面的显示和行为。

许多开发人员使用 JSON 在客户端和服务器之间传递 AJAX 更新。更新现场体育赛事比分的网站可以被视为 AJAX 的一个示例。如果这些分数必须在网站上更新，那么它们必须存储在服务器上，以便网页在需要时可以检索分数。这是我们可以利用 JSON 格式数据的地方。

使用 AJAX 更新的任何数据都可以使用 JSON 格式存储在 Web 服务器上。使用 AJAX 以便 javascript 可以在必要时检索这些 JSON 文件、解析它们并执行以下操作之一：

*   将解析后的值存储在变量中以供进一步处理，然后再将其显示在网页上。
*   它将数据直接分配给网页中的 DOM 元素，以便它们显示在网站上。

## 例子

以下代码显示了使用 AJAX 的 JSON。将其另存为`ajax.htm`文件。这里使用加载函数`loadJSON()`异步上传 JSON 数据。

[现场演示](http://tpcg.io/DAhzyn)

```html
<html>
   <head>
      <meta content = "text/html; charset = ISO-8859-1" http-equiv = "content-type">

<script type = "application/javascript">
         function loadJSON() {
            var data_file = "http://www.tutorialspoint.com/json/data.json";
            var http_request = new XMLHttpRequest();
            try{
               // Opera 8.0+, Firefox, Chrome, Safari
               http_request = new XMLHttpRequest();
            }catch (e) {
               // Internet Explorer Browsers
               try{
                  http_request = new ActiveXObject("Msxml2.XMLHTTP");
               }catch (e) {
                  try{
                     http_request = new ActiveXObject("Microsoft.XMLHTTP");
                  }catch (e) {
                     // Something went wrong
                     alert("Your browser broke!");
                     return false;
                  }
               }
            }

            http_request.onreadystatechange = function() {
               if (http_request.readyState == 4  ) {
                  // Javascript function JSON.parse to parse JSON data
                  var jsonObj = JSON.parse(http_request.responseText);

                  // jsonObj variable now contains the data structure and can
                  // be accessed as jsonObj.name and jsonObj.country.
                  document.getElementById("Name").innerHTML = jsonObj.name;
                  document.getElementById("Country").innerHTML = jsonObj.country;
               }
            }

            http_request.open("GET", data_file, true);
            http_request.send();
         }
      </script>

      <title>tutorialspoint.com JSON</title>
   </head>

   <body>
      <h1>Cricketer Details</h1>

      <table class = "src">
         <tr><th>Name</th><th>Country</th></tr>
         <tr><td><div id = "Name">Sachin</div></td>
         <td><div id = "Country">India</div></td></tr>
      </table>

      <div class = "central">
         <button type = "button" onclick = "loadJSON()">Update Details </button>
      </div>
   </body>
</html>
```

下面给出的是输入文件`data.json`，其中包含 JSON 格式的数据，当我们单击“更新详细信息”按钮时，该数据将异步上传。该文件保存在`http://www.tutorialspoint.com/json/`

```json
{"name": "Brett", "country": "Australia"}
```

上面的 HTML 代码将生成以下屏幕，您可以在其中检查 AJAX 的运行情况：

## 板球运动员详细信息

| 姓名 | 国家 |
| --- | --- |
| 萨钦 | 印度 |

当您单击“更新详细信息”按钮时，您应该得到如下结果。如果您的浏览器支持 Javascript，您可以自己尝试使用 [AJAX 来实现 JSON](/json/ajax.htm)。

## 板球运动员详细信息

| 姓名 | 国家 |
| --- | --- |
| 布雷特 | 澳大利亚 |