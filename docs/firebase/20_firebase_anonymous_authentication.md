# Firebase - 匿名身份验证

* * *

在本章中，我们将对用户进行匿名身份验证。

## 第 1 步 - 启用匿名身份验证

这与我们前面的章节中的过程相同。您需要打开 Firebase 仪表板，单击侧面菜单中的**“身份验证”** ，然后单击选项卡栏中的“**登录方法” 。**您需要启用匿名身份验证。

## 第 2 步 - 登录功能

我们可以使用**signInAnonymously()**方法进行此身份验证。

### 例子

让我们考虑下面的例子。

```
firebase.auth().signInAnonymously()
.then(function() {
   console.log('Logged in as Anonymous!')

   }).catch(function(error) {
   var errorCode = error.code;
   var errorMessage = error.message;
   console.log(errorCode);
   console.log(errorMessage);
});

```