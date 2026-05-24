# 聚合物 - 活动

* * *

事件由可以与父元素进行 DOM 树状态更改通信的元素使用，并使用标准 DOM API 来创建、分派和侦听事件。**带注释的事件侦听器**由Polymer 使用，它将事件侦听器定义为 DOM 模板的小块，并且可以使用模板中的 onevent 注释将其添加到 DOM 子级。

### 例子

以下示例在模板中添加带注释的事件侦听器。创建一个名为index.html的文件并将以下代码放入其中。

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href="bower_components/polymer/polymer.html">
      <link rel = "import" href = "annotated-eventlistners.html">
   </head>

   <body>
      <template id = "myapp" is = "dom-bind">
         //tap event is part of gesture events that fires consistently across both mobile
         //and desktop devices
         <annotated-eventlistners on-tap = "myClick"></annotated-eventlistners>
      </template>

      <script>
         var myval = document.querySelector('#myapp');
         myval.myClick =  function(e) {
            console.log('Hello World!!!');
         };
      </script>
   </body>
</html>

```

### 输出

要运行该应用程序，请导航到创建的项目目录并运行以下命令。

```
polymer serve

```

现在打开浏览器并导航到**http://127.0.0.1:8000/**。以下将是输出。

![聚合物注释事件列表](img/184d1b9e181a668593ec915761bda8ae.png)

单击文本可在控制台中查看结果，如以下屏幕截图所示。

![聚合物注释事件列表](img/71e9b7678e0ec2ac6e73e8bbd8a5757e.png)

## 自定义事件

可以使用标准 CustomEvent 构造函数和宿主元素中的dispatchEvent 方法来触发自定义事件。

请考虑以下从宿主元素触发自定义事件的示例。打开index.html 文件并在其中添加以下代码。

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "custom-event.html">
   </head>

   <body>
      <custom-event></custom-event>
      <script>
         document.querySelector('custom-event').addEventListener('customValue', function (e) {
            console.log(e.detail.customval); // true
         })
      </script>
   </body>
</html>

```

现在，创建另一个名为 custom-event.html 的文件并包含以下代码。

```
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

//it specifies the start of an element's local DOM
<dom-module id = "custom-event">
   <template>
      <h2>Custom Event Example</h2>
      <button on-click = "myClick">Click Here</button>
   </template>

   <script>
      Polymer ({
         is: "custom-event", myClick(e) {
            this.dispatchEvent(new CustomEvent('customValue', {detail: {customval: true}}));
         }
      });
   </script>
</dom-module>

```

### 输出

如上例所示运行应用程序并导航到**http://127.0.0.1:8000/**。以下将是输出。

![聚合物定制活动](img/fec33a8b35630800cf58c4726946ec32.png)

现在单击按钮，打开控制台，然后查看自定义事件的真实值，如以下屏幕截图所示。

![聚合物定制活动](img/9103b0ebe9a2c7e0bcc070cb79f54ca3.png)

现在转向“事件重定向”，它指定事件的目标，其中元素可以在与侦听元素相同的范围内表示。例如，目标可以被视为主文档中的元素，同时在主文档中使用侦听器，而不是在影子树中。您可以参考[Polymer Shadow dom 样式](/polymer/polymer_shadow_dom_and_styling.htm)章节以获取更多说明和示例。

## 手势事件

手势事件可用于用户交互，这定义了触摸和移动设备上更好的交互。例如，点击事件是手势事件的一部分，在移动和桌面设备上一致触发。

您可以参考本章开头解释的手势事件示例，该示例使用**点击**事件在模板中添加带注释的事件侦听器。

下表列出了不同类型的手势事件类型。

| 先生。 | 事件类型和描述 | 特性 |
| 1 | **向下**它指定手指/按钮已向下移动。 |  
*   **x** - 它提供事件的 clientX 坐标。

*   **y** - 它提供事件的客户端Y 坐标。

*   **sourceEvent** - 它指定由 DOM 事件引起的向下操作。

 |
| 2 | **向上**它指定手指/按钮已向上移动。 |  
*   **x** - 它提供事件的 clientX 坐标。

*   **y** - 它提供事件的客户端Y 坐标。

*   **sourceEvent** - 它指定由 DOM 事件引起的向上操作。

 |
| 3 | **轻敲**它指定向上和向下动作的发生。 |  
*   **x** - 它提供事件的 clientX 坐标。

*   **y** - 它提供事件的客户端Y 坐标。

*   **sourceEvent** - 它指定由 DOM 事件引起的点击操作。

 |
| 4 | **追踪**它指定向上和向下动作的发生。 |  
*   **x** - 它提供事件的 clientX 坐标。

*   **y** - 它提供事件的客户端Y 坐标。

*   **state** - 它是指定跟踪状态的类型字符串。

*   **dx** - 当您跟踪第一个事件时，它会水平地以像素为单位进行更改。

*   **dy** - 当您跟踪第一个事件时，它会垂直地以像素为单位进行更改。

*   **ddx** - 当您跟踪最后一个事件时，它会水平地以像素为单位进行更改。

*   **ddy** - 当您跟踪最后一个事件时，它会垂直地以像素为单位进行更改。

*   **hide()** - 用于确定当前悬停的元素。

 |

### 例子

以下示例指定了模板中手势事件类型的使用。创建一个名为index.html 的文件并将以下代码放入其中。

```
<!doctype html>
<html>
   <head>
      <title>Polymer Example</title>
      <script src = "bower_components/webcomponentsjs/webcomponents-lite.js"></script>
      <link rel = "import" href = "bower_components/polymer/polymer.html">
      <link rel = "import" href = "gesture-event.html">
   </head>

   <body>
      <gesture-event></gesture-event>
   </body>
</html>

```

现在，创建另一个名为gesture-event.html的文件并包含以下代码。

```
<link rel = "import" href = "bower_components/polymer/polymer-element.html">

//it specifies the start of an element's local DOM
<dom-module id = "gesture-event">
   <template>
      <style>
         #box {
            width: 200px;
            height: 200px;
            background: #D7D0B7;
         }
      </style>

      <h2>Gesture Event Types Example</h2>
      <div id = "box" on-track = "myClick">{{track_message}}</div>
   </template>

   <script>
      Polymer ({
         is: 'gesture-event', myClick: function(e) {
            switch(e.detail.state) {
               case 'start':
               this.track_message = 'Tracking event started...';
               break;
               case 'track':
                  this.track_message = 'Tracking event is in progress... ' +
                  e.detail.x + ', ' + e.detail.y;
               break;
               case 'end':
                  this.track_message = 'Tracking event ended...';
               break;
            }
         }
      });
   </script>
</dom-module>

```

### 输出

如上例所示运行应用程序并导航到**http://127.0.0.1:8081/**。现在开始在元素中拖动鼠标，它将显示如下屏幕截图所示的状态。

![聚合物手势事件](img/8411743675347aad4736412f7c8ff481.png)

在元素中拖动鼠标后，将显示事件跟踪的进度，如下图所示。

![聚合物手势事件](img/4774782cbd3061bd1edc9b3935525202.png)

当您停止拖动鼠标时，它将结束元素上的跟踪事件，如下面的屏幕截图所示。

![聚合物手势事件](img/72d6e1350be8f1964bf478fe2149744d.png)