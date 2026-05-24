# Firebase - 读取数据

* * *

在本章中，我们将向您展示如何读取 Firebase 数据。下图就是我们要读取的数据。

![Firebase 读取数据数据库](img/869017ce76a5ba306dd1049ed45a72f5.png)

我们可以使用**on()**方法来检索数据。此方法将事件类型作为**“值”**，然后检索数据的**快照。**当我们将**val()**方法添加到快照时，我们将获得数据的 JavaScript 表示。

## 例子

让我们考虑下面的例子。

```
var ref = firebase.database().ref();

ref.on("value", function(snapshot) {
   console.log(snapshot.val());
}, function (error) {
   console.log("Error: " + error.code);
});

```

如果我们运行以下代码，我们的控制台将显示数据。

![Firebase 读取数据日志](img/e7a3417bc53030c19b792c13ad89d0fe.png)

在下一章中，我们将解释可用于读取数据的其他事件类型。