# Flutter - Widget 简介

正如我们在前面的章节中了解到的，小部件就是 Flutter 框架中的一切。我们已经在前面的章节中学习了如何创建新的小部件。

在本章中，让我们了解创建小部件背后的实际概念以及`Flutter`框架中可用的不同类型的小部件。

让我们检查一下`Hello World`应用程序的`MyHomePage`小部件。用于此目的的代码如下所示：

```dart
class MyHomePage extends StatelessWidget { 
   MyHomePage({Key key, this.title}) : super(key: key); 

   final String title; 
   @override 
   Widget build(BuildContext context) {
      return Scaffold( 
         appBar: AppBar(title: Text(this.title), ), 
         body: Center(child: Text( 'Hello World',)),
      );
   }
}
```

在这里，我们通过扩展`StatelessWidget`创建了一个新的小部件。

请注意，`StatelessWidget`仅需要在其派生类中实现一个方法`build`。`build`方法通过`BuildContext`参数获取构建widget所需的上下文环境，并返回它构建的widget。

在代码中，我们使用`title`作为构造函数参数之一，并使用`Key`作为另一个参数。`title`用于显示标题，`Key`用于在构建环境中标识widget。

这里，`build`方法调用`Scaffold`的`build`方法，`Scaffold`又调用`AppBar`和`Center`的`build`方法来构建其用户界面。

最后，`Center`构建方法调用`Text`构建方法。

为了更好地理解，下面给出了相同的视觉表示：

![视觉表现](img/e3c8b684eb2f1f84a7bac2f1b3be69fa.png)

## 小部件构建可视化

在`Flutter`中，小部件可以根据其功能分为多个类别，如下所示：

- 平台特定的小部件
- 布局小部件
- 状态维护小部件
- 平台独立/基本小部件

现在让我们详细讨论每一个。

### 平台特定的小部件

Flutter 具有特定于特定平台（Android 或 iOS）的小部件。

Android 特定的小部件是根据Android 操作系统的材料设计指南设计的。Android 特定的小部件称为`Material`小部件。

iOS 特定的小部件是根据Apple 的人机界面指南设计的，它们被称为`Cupertino`小部件。

一些最常用的材质小部件如下：

- `Scaffold`
- `AppBar`
- `BottomNavigationBar`
- `TabBar`
- `TabBarView`
- `ListTile`
- `RaisedButton`
- `FloatingActionButton`
- `FlatButton`
- `IconButton`
- `DropdownButton`
- `PopupMenuButton`
- `ButtonBar`
- `TextField`
- `Checkbox`
- `Radio`
- `Transition`
- `Slider`
- `DatePicker`和`TimePicker`
- `SimpleDialog`
- `AlertDialog`

一些最常用的`Cupertino`小部件如下：

- `CupertinoButton`
- `CupertinoPicker`
- `CupertinoDatePicker`
- `CupertinoTimerPicker`
- `CupertinoNavigationBar`
- `CupertinoTabBar`
- `CupertinoTabScaffold`
- `CupertinoTabView`
- `CupertinoTextField`
- `CupertinoDialog`
- `CupertinoDialogAction`
- `CupertinoFullscreenDialogTransition`
- `CupertinoPageScaffold`
- `CupertinoPageTransition`
- `CupertinoActionSheet`
- `CupertinoActivityIndicator`
- `CupertinoAlertDialog`
- `CupertinoPopupSurface`
- `CupertinoSlider`

### 布局小部件

在 Flutter 中，可以通过组合一个或多个 widget 来创建一个 widget。为了将多个 Widget 组合成一个 Widget，`Flutter`提供了大量具有布局功能的 Widget。例如，可以使用`Center` widget 将子 widget 居中。

一些流行的布局小部件如下：

- `Container` - 使用具有背景、边框和阴影的`BoxDecoration`小部件装饰的矩形框。
- `Center` - 居中其子部件。
- `Row` - 在水平方向排列其子项。
- `Column` - 在垂直方向排列其子项。
- `Stack` - 将一个排列在另一个之上。

我们将在即将到来的布局小部件简介章节中详细检查布局小部件。

### 状态维护小部件

在 Flutter 中，所有 widget 都派生自`StatelessWidget`或`StatefulWidget`。

从`StatelessWidget`派生的 Widget没有任何状态信息，但它可能包含从`StatefulWidget`派生的 Widget。应用程序的动态本质是通过小部件的交互以及交互过程中状态的变化来实现的。例如，点击计数器按钮将使计数器的内部状态增加/减少 1，`Flutter`小部件的反应性质将使用新的状态信息自动重新渲染小部件。

我们将在接下来的状态管理章节中详细学习`StatefulWidget`小部件的概念。

### 平台独立/基本小部件

`Flutter`提供了大量的基本小部件，以独立于平台的方式创建简单和复杂的用户界面。让我们看看本章中的一些基本小部件。

**文本**

`Text`小部件用于显示一段字符串。字符串的样式可以通过使用`style`属性和`TextStyle`类来设置。用于此目的的示例代码如下：

```dart
Text('Hello World!', style: TextStyle(fontWeight: FontWeight.bold))
```

`Text`小部件有一个特殊的构造函数`Text.rich`，它接受`TextSpan`类型的子代来指定具有不同样式的字符串。`TextSpan`小部件本质上是递归的，它接受`TextSpan`作为其子项。用于此目的的示例代码如下：

```dart
Text.rich( 
   TextSpan( 
      children: <TextSpan>[ 
         TextSpan(text: "Hello ", style:  
         TextStyle(fontStyle: FontStyle.italic)),  
         TextSpan(text: "World", style: 
         TextStyle(fontWeight: FontWeight.bold)),  
      ], 
   ), 
)
```

`Text`小部件最重要的属性如下：

- `maxLines`, `int` - 要显示的最大行数
- `overflow`, `TextOverflow` - 指定如何使用`TextOverflow`类处理视觉溢出
- `style`, `TextStyle` - 使用`TextStyle`类指定字符串的样式
- `textAlign`, `TextAlign` - 使用`TextAlign`类进行文本对齐，如右对齐、左对齐、对齐等
- `textDirection`, `TextDirection` - 文本流动的方向，从左到右或从右到左

**图像**

`Image`小部件用于在应用程序中显示图像。`Image`小部件提供了不同的构造函数来从多个源加载图像，它们如下：

- `Image` - 使用`ImageProvider`的通用图像加载器
- `Image.asset` - 从 flutter 项目的资产加载图像
- `Image.file` - 从系统文件夹加载图像
- `Image.memory` - 从内存加载图像
- `Image.network` - 从网络加载图像

在`Flutter`中加载和显示图像的最简单选项是将图像作为应用程序的资产并根据需要将其加载到小部件中。

1.  在项目文件夹中创建一个文件夹，`assets`并放置必要的图像。
2.  在`pubspec.yaml`中指定资产，如下所示：

```yaml
flutter: 
   assets: 
      - assets/smiley.png
```

3.  现在，在应用程序中加载并显示图像。

```dart
Image.asset('assets/smiley.png')
```

`hello world`应用程序的`MyHomePage`小部件的完整源代码和结果如下所示：

```dart
class MyHomePage extends StatelessWidget {
   MyHomePage({Key key, this.title}) : super(key: key); 
   final String title; 

   @override 
   Widget build(BuildContext context) {
      return Scaffold( 
         appBar: AppBar( title: Text(this.title), ), 
         body: Center( child: Image.asset("assets/smiley.png")),
      ); 
   }
}
```

加载的图像如下所示：

![Hello World 应用程序输出](img/6e118ca6d570cabc910ac682739913cf.png)

`Image`小部件最重要的属性如下：

- `image`, `ImageProvider` - 要加载的实际图像
- `width`, `double` - 图像的宽度
- `height`, `double` - 图像的高度
- `alignment`, `AlignmentGeometry` - 如何在其边界内对齐图像

**图标**

`Icon`小部件用于显示`IconData`类中描述的字体的字形。加载简单电子邮件图标的代码如下：

```dart
Icon(Icons.email)
```

在`hello world`应用程序中应用它的完整源代码如下：

```dart
class MyHomePage extends StatelessWidget { 
   MyHomePage({Key key, this.title}) : super(key: key); 
   final String title; 

   @override 
   Widget build(BuildContext context) {
      return Scaffold(
         appBar: AppBar(title: Text(this.title),),
         body: Center( child: Icon(Icons.email)),
      );
   }
}
```

加载的图标如下所示：

![主页](img/6bb3f00cf6c0aa73699a7870e706966f.png)