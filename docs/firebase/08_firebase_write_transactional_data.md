# Firebase - 写入事务数据

* * *

当您需要从数据库返回一些数据然后用它进行一些计算并将其存储回来时，使用事务数据。

假设我们的玩家列表中有一名玩家。

![Firebase 写入事务数据开始](img/15b95b17c605dd67b7d03a9d5d4750a5.png)

我们想要检索财产，添加一岁并将其返回给 Firebase。

amandaRef正在从集合中检索年龄，然后我们可以使用事务方法**。**我们将获取当前年龄，添加一年并更新集合。

```
var ref = new Firebase('https://tutorialsfirebase.firebaseio.com');

var amandaAgeRef = ref.child("players").child("-KGb1Ls-gEErWbAMMnZC").child('age');

amandaAgeRef.transaction(function(currentAge) {
   return currentAge + 1;
});

```

如果运行此代码，我们可以看到年龄值已更新为**21**。

![Firebase 写入事务数据更新](img/104858273b15efa9cd1386bfb211962e.png)