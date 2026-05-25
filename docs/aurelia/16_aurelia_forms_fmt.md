# Aurelia - 表单

在本章中，您将学习如何在 Aurelia 框架中使用表单。

## 文字输入

首先，我们将了解如何提交`input`表单。该视图将有两个用户名和密码输入表单。我们将使用`value.bind`进行数据绑定。

### 应用程序.html

```html
<template>  
   <form role = "form" submit.delegate = "signup()">

      <label for = "email">Email</label>
      <input type = "text" value.bind = "email" placeholder = "Email">

      <label for = "password">Password</label>
      <input type = "password" value.bind = "password" placeholder = "Password">

      <button type = "submit">Signup</button>
   </form>
</template>
```

`signup`函数只会从输入中获取用户名和密码值并将其记录在开发人员的控制台中。

```javascript
export class App {
   email = '';
   password = '';

   signup() {
      var myUser = { email: this.email, password: this.password }
      console.log(myUser);
   };
}
```

![Aurelia 表单输入](img/59a7053c640c1e40681254f3bef6969e.png)

## 复选框

以下示例将演示如何使用 Aurelia 框架提交复选框。我们将创建一个复选框并将`checked`值绑定到我们的视图模型。

### 应用程序.html

```html
<template>
   <form role = "form" submit.delegate = "submit()">

      <label for = "checkbox">Checkbox</label>
      <input type = "checkbox" id = "checkbox" checked.bind = "isChecked"><br/>
      <button type = "submit">SUBMIT</button>

   </form>
</template>
```

表单提交只会在控制台中记录`checked`的值。

### 应用程序.js

```javascript
export class App  {
   constructor() {
      this.isChecked = false;
   }
   submit() {
      console.log("isChecked: " + this.isChecked);
   }
}
```

![Aurelia 表单复选框](img/3c7dce49951ca636f18a71a5485db361.png)

## 单选按钮

以下示例将演示如何提交`radio button`。语法`repeat.for = "option of options"`将重复对象数组并为每个对象创建一个单选按钮。这是在 Aurelia 框架中动态创建元素的一种巧妙方法。其余与前面的示例相同。我们正在绑定`model`和`checked`值。

### 应用程序.html

```html
<template>
   <form role = "form" submit.delegate = "submit()">

      <label repeat.for = "option of options">
         <input type = "radio" name = "myOptions" 
            model.bind = "option" checked.bind = "$parent.selectedOption"/>
            ${option.text}
      </label>
      <br/>

      <button type = "submit">SUBMIT</button>
   </form>
</template>
```

在我们的视图模型中，我们将创建一个对象数组`this.options`并指定选中第一个单选按钮。同样，`submit`按钮将仅登录到选中单选按钮的控制台。

### 应用程序.js

```javascript
export class PeriodPanel {
   options = [];
   selectedOption = {};

   constructor() {
      this.options = [
         {id:1, text:'First'}, 
         {id:2, text:'Second'}, 
         {id:3, text:'Third'}
      ]; 
      this.selectedOption = this.options[0];
   }
   submit() {
      console.log('checked: ' + this.selectedOption.id);
   }
}
```

如果我们选中第三个单选按钮并提交表单，控制台将显示它。

![Aurelia 表单单选按钮](img/60cdf59718f92f394d774c6e1d786e7b.png)