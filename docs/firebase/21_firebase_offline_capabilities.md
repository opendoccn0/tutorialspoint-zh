# Firebase - 离线功能

* * *

在本章中，我们将向您展示如何处理 Firebase 连接状态。

## 检查连接

我们可以使用以下代码检查连接值。

### 索引.js

```
var connectedRef = firebase.database().ref(".info/connected");

connectedRef.on("value", function(snap) {
   if (snap.val() === true) {
      alert("connected");
   } else {
      alert("not connected");
   }
});

```

当我们运行应用程序时，弹出窗口会通知我们有关连接的信息。

![Firebase 离线弹出窗口](img/f39b03e3a161b42d5f07ecb1e31ad6dc.png)

通过使用上面给出的函数，您可以跟踪连接状态并相应地更新您的应用程序。