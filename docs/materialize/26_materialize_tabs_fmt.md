# Materialise - 选项卡

Materialise 提供了 `tabs` CSS 类来将 `ul` 元素制作为选项卡。下表提到了可用的类别及其效果。

| 序号 | 类名和描述 |
| --- | --- |
| 1 | `tabs` 将 `ul` 标识为具体化选项卡组件。`ul` 元素必需。 |
| 2 | `active` 使选项卡处于活动状态。 |

## 例子

以下是使用选项卡的示例。

[现场演示](http://tpcg.io/zXHMqtUe)

```html
<!DOCTYPE html>
<html>
   <head>
      <title>The Materialize Tabs Example</title>
         <meta name="viewport" content="width=device-width, initial-scale=1">
         <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons">
         <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/css/materialize.min.css">
         <script type="text/javascript" src="https://code.jquery.com/jquery-2.1.1.min.js"></script>
         <script src="https://cdnjs.cloudflare.com/ajax/libs/materialize/0.97.3/js/materialize.min.js"></script>
   </head>
   <body class="container">
      <h3>Tabs Demo</h3>
         <div class="row">
            <div class="col s12">
            <ul class="tabs">
               <li class="tab col s3"><a href="#inbox">Inbox</a></li>
               <li class="tab col s3"><a class="active" href="#unread">Unread</a></li> 
               <li class="tab col s3 disabled"><a href="#outbox">Outbox (Disabled)</a></li>
               <li class="tab col s3"><a href="#sent">Sent</a></li>
            </ul>
         </div>
         <div id="inbox" class="col s12">Inbox</div>
          <div id="unread" class="col s12">Unread</div>
          <div id="outbox" class="col s12">Outbox (Disabled)</div>
         <div id="sent" class="col s12">Sent</div>
      </div>
   </body>
</html>
```

## 输出

验证输出。

![物化选项卡](img/a5832ccb1eefbd12b406d45cbc807780.png)