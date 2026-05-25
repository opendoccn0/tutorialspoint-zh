# React Native - 列表视图

* * *

在本章中，我们将向您展示如何在 React Native 中创建列表。我们将在**Home**组件中导入**List**并将其显示在屏幕上。

 ****应用程序.js**

```
import React from 'react'
import List from './List.js'

const App = () => {
   return (
      <List />
   )
}
export default App

```

要创建列表，我们将使用**map()**方法。这将迭代一系列项目并渲染每个项目。

**列表.js**

```
import React, { Component } from 'react'
import { Text, View, TouchableOpacity, StyleSheet } from 'react-native'

class List extends Component {
   state = {
      names: [
         {
            id: 0,
            name: 'Ben',
         },
         {
            id: 1,
            name: 'Susan',
         },
         {
            id: 2,
            name: 'Robert',
         },
         {
            id: 3,
            name: 'Mary',
         }
      ]
   }
   alertItemName = (item) => {
      alert(item.name)
   }
   render() {
      return (
         <View>
            {
               this.state.names.map((item, index) => (
                  <TouchableOpacity
                     key = {item.id}
                     style = {styles.container}
                     onPress = {() => this.alertItemName(item)}>
                     <Text style = {styles.text}>
                        {item.name}
                     </Text>
                  </TouchableOpacity>
               ))
            }
         </View>
      )
   }
}
export default List

const styles = StyleSheet.create ({
   container: {
      padding: 10,
      marginTop: 3,
      backgroundColor: '#d9f9b1',
      alignItems: 'center',
   },
   text: {
      color: '#4f603c'
   }
})

```

当我们运行该应用程序时，我们将看到名称列表。

![列表显示](img/6f990afec43730c15b5b430044ea875c.png)

您可以单击列表中的每个项目来触发带有名称的警报。

![反应本机列表视图](img/044f856515043fcfddd89a2fc98ae3c2.png)**