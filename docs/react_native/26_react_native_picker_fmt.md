# React Native - 选择器

在本章中，我们将创建具有两个可用选项的简单选择器。

## 第 1 步：创建文件

在这里，`App.js`文件夹将用作演示组件。

### 应用程序.js

```javascript
import React from 'react'
import PickerExample from './PickerExample.js'

const App = () => {
   return (
      <PickerExample />
   )
}
export default App
```

## 第二步：逻辑

`this.state.user`用于选择器控制。

当选择用户时将触发`updateUser`函数。

### PickerExample.js

```javascript
import React, { Component } from 'react';
import { View, Text, Picker, StyleSheet } from 'react-native'

class PickerExample extends Component {
   state = {user: ''}
   updateUser = (user) => {
      this.setState({ user: user })
   }
   render() {
      return (
         <View>
            <Picker selectedValue = {this.state.user} onValueChange = {this.updateUser}>
               <Picker.Item label = "Steve" value = "steve" />
               <Picker.Item label = "Ellen" value = "ellen" />
               <Picker.Item label = "Maria" value = "maria" />
            </Picker>
            <Text style = {styles.text}>{this.state.user}</Text>
         </View>
      )
   }
}
export default PickerExample

const styles = StyleSheet.create({
   text: {
      fontSize: 30,
      alignSelf: 'center',
      color: 'red'
   }
})
```

### 输出

![反应本机选择器](img/77437acec7d9ddcd7cd8bde2e99f73c9.png)

如果您单击名称，它会提示您所有三个选项：

![反应本机选择器](img/cc89d75361bc730e34317e7ae3db3f3f.png)

你可以选择其中之一，输出会像这样。

![反应本机选择器](img/64772691f5d59cf17e8b6e7e4cc0653d.png)