# Firebase - 写入数据

* * *

在本章中，我们将向您展示如何将数据保存到 Firebase。

## 放

set方法将写入或替换指定路径上的数据**。**让我们创建对玩家集合的引用并设置两个玩家。

```
var playersRef = firebase.database().ref("players/");

playersRef.set ({
   John: {
      number: 1,
      age: 30
   },

   Amanda: {
      number: 2,
      age: 20
   }
});

```

我们将看到以下结果。

![Firebase 写入数据集](img/263225f307a70d51b3b11e615bdac7fd.png)

## 更新

我们可以用类似的方式更新 Firebase 数据。请注意我们如何使用**players/john**路径。

```
var johnRef = firebase.database().ref("players/John");

johnRef.update ({
   "number": 10
});

```

当我们刷新应用程序时，我们可以看到 Firebase 数据正在更新。

![Firebase 写入数据更新](img/901230231e7d076e0cb52449224c595d.png)