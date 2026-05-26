# React Native - 按钮

在本章中，我们将向您展示 React Native 中的可触摸组件。我们称它们为“可触摸”，因为它们提供内置动画，我们可以使用`onPress`属性来处理触摸事件。

## Button 组件

Facebook 提供了`Button`组件，它可以用作通用按钮。请考虑以下示例来理解这一点。

### `应用程序.js`

```javascript
import React, { Component } from 'react'
import { Button } from 'react-native'

const App = () => {
   const handlePress = () => false
   return (
      <Button
         onPress = {handlePress}
         title = "Red button!"
         color = "red"
      />
   )
}
export default App
```

如果默认的`Button`组件不能满足您的需求，您可以使用以下组件之一代替。

![按钮 红色按钮](img/6650e60d596408376d0a48279c7e3dc7.png)

## TouchableOpacity

当触摸该元素时，该元素将改变元素的不透明度。

### `应用程序.js`

```javascript
import React from 'react'
import { TouchableOpacity, StyleSheet, View, Text } from 'react-native'

const App = () => {
   return (
      <View style = {styles.container}>
         <TouchableOpacity>
            <Text style = {styles.text}>
               Button
            </Text>
         </TouchableOpacity>
      </View>
   )
}
export default App

const styles = StyleSheet.create ({
   container: {
      alignItems: 'center',
   },
   text: {
      borderWidth: 1,
      padding: 25,
      borderColor: 'black',
      backgroundColor: 'red'
   }
})
```

![按钮 触摸不透明度](img/91d03d27b72f62e768b017d8ccc8439e.png)

## TouchableHighlight

当用户按下该元素时，它会变暗，并且底层颜色将显示出来。

### `应用程序.js`

```javascript
import React from 'react'
import { View, TouchableHighlight, Text, StyleSheet } from 'react-native'

const App = (props) => {
   return (
      <View style = {styles.container}>
         <TouchableHighlight>
            <Text style = {styles.text}>
               Button
            </Text>
         </TouchableHighlight>
      </View>
   )
}
export default App

const styles = StyleSheet.create ({
   container: {
      alignItems: 'center',
   },
   text: {
      borderWidth: 1,
      padding: 25,
      borderColor: 'black',
      backgroundColor: 'red'
   }
})
```

## TouchableNativeFeedback

这将在按下元素时模拟墨迹动画。

### `应用程序.js`

```javascript
import React from 'react'
import { View, TouchableNativeFeedback, Text, StyleSheet } from 'react-native'

const Home = (props) => {
   return (
      <View style = {styles.container}>
         <TouchableNativeFeedback>
            <Text style = {styles.text}>
               Button
            </Text>
         </TouchableNativeFeedback>
      </View>
   )
}
export default Home

const styles = StyleSheet.create ({
   container: {
      alignItems: 'center',
   },
   text: {
      borderWidth: 1,
      padding: 25,
      borderColor: 'black',
      backgroundColor: 'red'
   }
})
```

## TouchableWithoutFeedback

当你想要处理没有任何动画的触摸事件时应该使用这个组件。通常，这个组件使用得不多。

```jsx
<TouchableWithoutFeedback>
   <Text>
      Button
   </Text>
</TouchableWithoutFeedback>
```