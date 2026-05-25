# React Native - 样式

* * *

有几种方法可以在 React Native 中设置元素的样式。

您可以使用**style**属性来添加内联样式。然而，这不是最佳实践，因为它可能很难阅读代码。

在本章中，我们将使用**样式表**进行样式设置。

## 容器组件

在本节中，我们将简化上一章中的容器组件。

**应用程序.js**

```
import React from 'react';
import { StyleSheet, Text, View } from 'react-native';
import PresentationalComponent from './PresentationalComponent'

export default class App extends React.Component {
   state = {
      myState: 'This is my state'
   }
   render() {
      return (
         <View>
            <PresentationalComponent myState = {this.state.myState}/>
         </View>
      );
   }
}

```

## 展示组件

在下面的示例中，我们将导入**StyleSheet**。在文件的底部，我们将创建样式表并将其分配给**样式**常量。请注意，我们的样式采用**驼峰命名法**，并且我们不使用**px**或 % 进行样式设置。

要将样式应用于文本，我们需要向**Text元素添加****style = {styles.myText}**属性。

 ****展示组件.js**

```
import React, { Component } from 'react'
import { Text, View, StyleSheet } from 'react-native'

const PresentationalComponent = (props) => {
   return (
      <View>
         <Text style = {styles.myState}>
            {props.myState}
         </Text>
      </View>
   )
}
export default PresentationalComponent

const styles = StyleSheet.create ({
   myState: {
      marginTop: 20,
      textAlign: 'center',
      color: 'blue',
      fontWeight: 'bold',
      fontSize: 20
   }
})

```

当我们运行该应用程序时，我们将收到以下输出。

![反应本机样式](img/07160207987695d18161c22912133268.png)**