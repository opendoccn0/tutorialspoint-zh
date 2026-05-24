# Firebase - 查询

* * *

Firebase 提供了多种数据排序方式。在本章中，我们将展示简单的查询示例。我们将使用前几章中的相同数据。

![Firebase 查询数据](img/5a610f5c90c10a2a3a41d1aab2881d95.png)

## 按儿童订购

要按名称排序数据，我们可以使用以下代码。

### 例子

让我们考虑下面的例子。

```
var playersRef = firebase.database().ref("players/");

playersRef.orderByChild("name").on("child_added", function(data) {
   console.log(data.val().name);
});

```

我们将按字母顺序看到名字。

![Firebase 按子查询顺序](img/945a4c14cea7f412359f607f3ab7fd80.png)

## 按键订购

我们可以以类似的方式按键对数据进行排序。

### 例子

让我们考虑下面的例子。

```
var playersRef = firebase.database().ref("players/");

playersRef.orderByKey().on("child_added", function(data) {
   console.log(data.key);
});

```

输出如下所示。

![Firebase 查询按键排序](img/407d08b9a0767f703f9d909b749f4fa2.png)

## 按价值排序

我们还可以按值对数据进行排序。让我们在 Firebase 中添加评级集合。

![Firebase 查询评级数据](img/6c692df2a397a308dc28f9c69cfef215.png)

现在我们可以按每个玩家的值对数据进行排序。

### 例子

让我们考虑下面的例子。

```
var ratingRef = firebase.database().ref("ratings/");

ratingRef.orderByValue().on("value", function(data) {

   data.forEach(function(data) {
      console.log("The " + data.key + " rating is " + data.val());
   });

});

```

输出如下所示。

![Firebase 查询评级日志](img/ea754d26f11d32870ae302fd52c49e6f.png)