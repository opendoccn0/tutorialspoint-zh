# React Native - 警报

在本章中，我们将了解如何创建自定义`警报`组件。

## 第1步：App.js

```javascript
import React from 'react'
import AlertExample from './alert_example.js'

const App = () => {
   return (
      <AlertExample />
   )
}
export default App
```

## 第2步：alert_example.js

我们将创建一个用于触发`showAlert()`函数的按钮。

```javascript
import React from 'react'
import { Alert, Text, TouchableOpacity, StyleSheet } from 'react-native'

const AlertExample = () => {
   const showAlert = () =>{
      Alert.alert(
         'You need to...'
      )
   }
   return (
      <TouchableOpacity onPress = {showAlert} style = {styles.button}>
         <Text>Alert</Text>
      </TouchableOpacity>
   )
}
export default AlertExample

const styles = StyleSheet.create ({
   button: {
      backgroundColor: '#4ba37b',
      width: 100,
      borderRadius: 50,
      alignItems: 'center',
      marginTop: 100
   }
})
```

### 输出

![反应本机警报](img/ad127767587ae241404190577307de60.png)

当您单击按钮时，您将看到以下内容 -

![反应本机警报按钮](img/6addfd5733c1e3b3e143331d6fbdaf3b.png)