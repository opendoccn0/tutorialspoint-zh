# Firebase - 分离回调

* * *

本章将向您展示如何在 Firebase 中分离回调。

## 分离事件类型的回调

假设我们想要分离具有**值**事件类型的函数的回调。

### 例子

```
var PlayersRef = firebase.database().ref("players/");

ref.on("值", 函数(数据) {
   console.log(data.val());
}，函数（错误）{
   console.log("错误：" + error.code);
});

```

我们需要使用**off()**方法。这将删除所有**具有值**事件类型的回调。

```
playersRef.off("value");

```

## 分离所有回调

当我们想要分离所有回调时，我们可以使用 -

```
playersRef.off();

```