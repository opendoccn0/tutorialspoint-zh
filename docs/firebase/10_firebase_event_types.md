# Firebase - 事件类型

* * *

Firebase 提供了多种不同的事件类型来读取数据。下面描述了一些最常用的。

## 价值

第一个事件类型是**value**。我们在上一章中向您展示了如何使用价值。每次数据更改时都会触发此事件类型，并且它将检索包括子项在内的所有数据。

## 子添加

此事件类型将为每个玩家触发一次，并且每次将新玩家添加到我们的数据中时都会触发一次。它对于读取列表数据很有用，因为我们可以从列表中访问添加的玩家和上一个玩家。

### 例子

让我们考虑下面的例子。

```
var playersRef = firebase.database().ref("players/");

playersRef.on("child_added", function(data, prevChildKey) {
   var newPlayer = data.val();
   console.log("name: " + newPlayer.name);
   console.log("age: " + newPlayer.age);
   console.log("number: " + newPlayer.number);
   console.log("Previous Player: " + prevChildKey);
});

```

我们将得到以下结果。

![事件类型子添加日志](img/e044fd178b3132105a22f66bb870a001.png)

如果我们添加一个名为 Bob 的新玩家，我们将获得更新的数据。

![事件类型 子项添加 更新日志](img/d722f8b9312c52397979a79daed251c8.png)

## 孩子改变了

当数据发生更改时会触发此事件类型。

### 例子

让我们考虑下面的例子。

```
var playersRef = firebase.database().ref("players/");

playersRef.on("child_changed", function(data) {
   var player = data.val();
   console.log("The updated player name is " + player.name);
});

```

我们可以在 Firebase 中将**Bob**更改为**Maria**来获取更新。

![事件类型子项更改日志](img/4022419a1b003cb91e4ffe9aefba3000.png)

## 子节点已移除

如果我们想访问已删除的数据，我们可以使用**child_removed**事件类型。

### 例子

```
var playersRef = firebase.database().ref("players/");

playersRef.on("child_removed", function(data) {
   var deletedPlayer = data.val();
   console.log(deletedPlayer.name + " has been deleted");
});

```

现在，我们可以从 Firebase 中删除 Maria 以获取通知。

![事件类型 子项删除日志](img/17fa70f0b5b96778560fae0544acc3ac.png)