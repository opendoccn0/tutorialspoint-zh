# React Native - Flexbox

为了适应不同的屏幕尺寸，React Native 提供了`Flexbox`支持。

我们将使用与**React Native - 样式**章节中使用的代码相同的代码。我们只会更改`PresentationalComponent`。

## 布局

为了实现所需的布局，flexbox 提供了三个主要属性 - `flexDirection`、`justifyContent`和`alignItems`。

下表显示了可能的选项。

| 属性 | 值 | 描述 |
| :--- | :--- | :--- |
| `flexDirection` | `'column'`、`'row'` | 用于指定元素是垂直对齐还是水平对齐。 |
| `justifyContent` | `'center'`、`'flex-start'`、`'flex-end'`、`'space-around'`、`'space-between'` | 用于确定元素应如何在容器内分布。 |
| `alignItems` | `'center'`、`'flex-start'`、`'flex-end'`、`'stretch'` | 用于确定元素应如何沿辅助轴（与`flexDirection`相反）分布在容器内 |

如果你想垂直对齐项目并将它们居中，那么你可以使用以下代码。

**App.js**

```javascript
import React, { Component } from 'react'
import { View, StyleSheet } from 'react-native'

const Home = (props) => {
   return (
      <View style = {styles.container}>
         <View style = {styles.redbox} />
         <View style = {styles.bluebox} />
         <View style = {styles.blackbox} />
      </View>
   )
}

export default Home

const styles = StyleSheet.create ({
   container: {
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: 'center',
      backgroundColor: 'grey',
      height: 600
   },
   redbox: {
      width: 100,
      height: 100,
      backgroundColor: 'red'
   },
   bluebox: {
      width: 100,
      height: 100,
      backgroundColor: 'blue'
   },
   blackbox: {
      width: 100,
      height: 100,
      backgroundColor: 'black'
   },
})
```

**输出**

![React Native Flexbox 中心](img/4994b66ef4bf47ca7f58adb7f3839c07.png)

如果需要将项目移到右侧，并且项目之间需要添加空格，那么我们可以使用以下代码。

**App.js**

```javascript
import React, { Component } from 'react'
import { View, StyleSheet } from 'react-native'

const App = (props) => {
   return (
      <View style = {styles.container}>
         <View style = {styles.redbox} />
         <View style = {styles.bluebox} />
         <View style = {styles.blackbox} />
      </View>
   )
}

export default App

const styles = StyleSheet.create ({
   container: {
      flexDirection: 'column',
      justifyContent: 'space-between',
      alignItems: 'flex-end',
      backgroundColor: 'grey',
      height: 600
   },
   redbox: {
      width: 100,
      height: 100,
      backgroundColor: 'red'
   },
   bluebox: {
      width: 100,
      height: 100,
      backgroundColor: 'blue'
   },
   blackbox: {
      width: 100,
      height: 100,
      backgroundColor: 'black'
   },
})
```

![React Native Flexbox 正确](img/6d1cbded58d3c03d9ee3110dfabdbfc6.png)