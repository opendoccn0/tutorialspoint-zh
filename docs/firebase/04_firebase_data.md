# Firebase - 数据

* * *

Firebase 数据表示 JSON 对象。如果您从 Firebase 仪表板打开应用程序，则可以通过单击**+**号手动添加数据。

我们将创建一个简单的数据结构。您可以检查下面的图片。

![Firebase 数据简单](img/ec83390a09e24094766905324ec4bdf8.png)

在上一章中，我们将 Firebase 连接到我们的应用程序。现在，我们可以将 Firebase 登录到控制台。

```
console.log(firebase)

```

![Firebase 数据日志](img/a60c92f7e5d67b8ce0ff84a3d1ced0bd.png)

我们可以创建对玩家收藏的引用。

```

var ref = firebase.database().ref('players');

console.log(ref);

```

我们可以在控制台看到如下结果。

![Firebase 数据播放器日志](img/bd0f4640c85f3d247d519502ef871f9f.png)