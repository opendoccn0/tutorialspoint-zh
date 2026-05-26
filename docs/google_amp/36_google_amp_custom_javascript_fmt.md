# Google AMP - 自定义 Javascript

## 概述

在前面的章节中，我们学习了许多放大器组件。我们还看到，为了让每个组件正常工作，我们需要添加一个 javascript 文件。

例如，对于 `amp-iframe` 添加的脚本如下：

```
<script async custom-element="amp-iframe"
   src="https://cdn.ampproject.org/v0/amp-iframe-0.1.js">
</script>
```

我们已将 `async` 添加到 `script` 标记中。这是 amp 的标准，因为它们异步加载所有 javascript 文件。添加了一个 `custom-element` 属性，其中包含它所使用的组件的名称。

要使用任何 amp 组件（如果它不是核心 amp javascript 文件的一部分），必须按如上所示添加脚本。

我们大多习惯在页面内编写大量的javascript代码，并且还使用 `script` 标签包含javascript文件。我们怎样才能在放大器中做到这一点？因此，AMP 不允许在外部编写任何脚本代码或加载脚本标签。

Amp 有自己的组件来处理应该由页面上添加的附加脚本完成的工作。这样做基本上是出于性能原因，以便更快地加载页面内容，并且不会让 JavaScript 延迟渲染或对 DOM 进行任何更改。

这是 AMP 根据其[官方网站](https://www.ampproject.org/docs/fundamentals/spec)给出的脚本标签规范：

> 除非类型是 `application/ld+json`，否则禁止。（可以根据需要添加其他不可执行的值。）例外是加载 AMP 运行时的强制脚本标记和加载扩展组件的脚本标记。

这里显示了一个工作示例，我们可以在我们的 amp 页面中使用 `application/ld+json`。请注意，我们使用 `type="application/ld+json"` 的脚本标签作为 `amp-analytics` 组件来触发跟踪器。

同样，我们可以根据需要在其他 amp 组件上使用 `type="application/ld+json"` 的脚本标签。

### 例子

```
<!doctype html>
<html amp>
   <head>
      <meta charset = "utf-8">
      <title>amp-analytics</title>
      <script async src = "https://cdn.ampproject.org/v0.js">
      </script>
      <script async custom-element = "amp-analytics" 
         src = "https://cdn.ampproject.org/v0/amp-analytics-0.1.js">
      </script>
      <link rel = "canonical" href = "ampanalytics.html">
      <meta name = "viewport" content = "width=device-width,
      minimum-scale = 1,initial-scale = 1">

<style amp-boilerplate>
         body{
            -webkit-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
         }
         @-webkit-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
               -webkit-animation:none;
               -moz-animation:none;
               -ms-animation:none;
               animation:none}
         </style>
      </noscript>
   </head>
   <body>
      <h1>Google Amp - Analytics</h1>
      <amp-analytics>
         <script type = "application/json">
            {
            "requests": {
               "event": "http://localhost:8080/googleamp/tracking.php?
               user=test&account=localhost&event=${eventId}"
            },
            "triggers": {
               "trackPageview": {
                  "on": "visible",
                  "request": "event",
                  "vars": {
                     "eventId": "pageview"
                  }
               }
            }
         }
         </script>
      </amp-analytics>
   </body>
</html>
```

当页面在浏览器中被点击时，跟踪器将被触发以进行综合浏览。可以在 Google 网络选项卡中看到，如下所示。

![谷歌网络标签](img/9da97b4ab409db0ad9f1bcc4d0c377ce.png)