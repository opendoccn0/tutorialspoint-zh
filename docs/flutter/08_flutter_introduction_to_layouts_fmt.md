# Flutter - 布局简介

由于Flutter的核心概念是`Everything` is `widget`，Flutter将用户界面布局功能合并到widget本身中。Flutter提供了相当多专门设计的widget，如`Container`、`Center`、`Align`等，只是为了布局用户界面。通过组合其他小部件构建的小部件通常使用布局小部件。让我们在本章中学习Flutter布局概念。

## 布局小部件的类型

布局小部件可以根据其子级分为两个不同的类别 -

*   支持单个孩子的小部件
*   支持多个孩子的小部件

让我们在接下来的部分中了解这两种类型的小部件及其功能。

## 独生子女小部件

在此类别中，小部件将只有一个小部件作为其子部件，并且每个小部件都将具有特殊的布局功能。

例如，`Center`小部件只是将其子小部件相对于其父小部件居中，而`Container`小部件提供了完全的灵活性，可以使用不同的选项（如填充、装饰等）将其子部件放置在其中的任何给定位置，

单子小部件是创建具有单一功能（如按钮、标签等）的高质量小部件的绝佳选择，

使用`Container`小部件创建简单按钮的代码如下 -

```dart
class MyButton extends StatelessWidget {
   MyButton({Key key}) : super(key: key); 

   @override 
   Widget build(BuildContext context) {
      return Container(
         decoration: const BoxDecoration(
            border: Border(
               top: BorderSide(width: 1.0, color: Color(0xFFFFFFFFFF)),
               left: BorderSide(width: 1.0, color: Color(0xFFFFFFFFFF)),
               right: BorderSide(width: 1.0, color: Color(0xFFFF000000)),
               bottom: BorderSide(width: 1.0, color: Color(0xFFFF000000)),
            ),
         ),
         child: Container(
            padding: const
            EdgeInsets.symmetric(horizontal: 20.0, vertical: 2.0),
            decoration: const BoxDecoration(
               border: Border(
                  top: BorderSide(width: 1.0, color: Color(0xFFFFDFDFDF)),
                  left: BorderSide(width: 1.0, color: Color(0xFFFFDFDFDF)),
                  right: BorderSide(width: 1.0, color: Color(0xFFFF7F7F7F)),
                  bottom: BorderSide(width: 1.0, color: Color(0xFFFF7F7F7F)),
               ),
               color: Colors.grey,
            ),
            child: const Text(
               'OK',textAlign: TextAlign.center, style: TextStyle(color: Colors.black)
            ), 
         ), 
      ); 
   }
}
```

在这里，我们使用了两个小部件 - `Container`小部件和`Text`小部件。小部件的结果是一个自定义按钮，如下所示 -

![好的](img/3a3e98e32450eaf234200011c89eec7c.png)

让我们检查一下Flutter提供的一些最重要的单子布局小部件-

*   `Padding` - 用于按给定的填充来排列其子部件。这里，填充可以由`EdgeInsets`类提供。
*   `Align` - 使用`alignment`属性的值在其内部对齐其子窗口小部件。`alignment`属性的值可以由`FractionalOffset`类提供。`FractionalOffset`类指定以距左上角的距离为单位的偏移量。

一些可能的偏移值如下 -

*   `FractionalOffset(1.0, 0.0)` 表示右上角。
*   `FractionalOffset(0.0, 1.0)` 表示左下角。

关于偏移量的示例代码如下所示 -

```dart
Center(
   child: Container(
      height: 100.0, 
      width: 100.0, 
      color: Colors.yellow, child: Align(
         alignment: FractionalOffset(0.2, 0.6),
         child: Container( height: 40.0, width:
            40.0, color: Colors.red,
         ), 
      ), 
   ), 
)
```

*   `FittedBox` - 它缩放子窗口小部件，然后根据指定的配合定位它。
*   `AspectRatio` - 它尝试将子窗口小部件的大小调整为指定的宽高比
*   `ConstrainedBox`
*   `Baseline`
*   `FractionallySizedBox`
*   `IntrinsicHeight`
*   `IntrinsicWidth`
*   `LimitedBox`
*   `Offstage`
*   `OverflowBox`
*   `SizedBox`
*   `SizedOverflowBox`
*   `Transform`
*   `CustomSingleChildLayout`

我们的 hello world 应用程序使用基于材质的布局小部件来设计主页。让我们修改我们的 hello world 应用程序以使用基本布局小部件构建主页，如下所示 -

*   `Container` - 通用、单子、基于框的容器小部件，具有对齐、填充、边框和边距以及丰富的样式功能。
*   `Center` - 简单的单个子容器小部件，将其子小部件居中。

`MyHomePage`和`MyApp`小部件的修改代码如下 -

```dart
class MyApp extends StatelessWidget {
   @override
   Widget build(BuildContext context) {
      return MyHomePage(title: "Hello World demo app");
   }
}
class MyHomePage extends StatelessWidget {
   MyHomePage({Key key, this.title}) : super(key: key);
   final String title;
   @override
   Widget build(BuildContext context) {
      return Container(
         decoration: BoxDecoration(color: Colors.white,),
         padding: EdgeInsets.all(25), child: Center(
            child:Text(
               'Hello World', style: TextStyle(
                  color: Colors.black, letterSpacing: 0.5, fontSize: 20,
               ),
               textDirection: TextDirection.ltr,
            ),
         )
      );
   }
}
```

这里，

*   `Container`小部件是顶层或根小部件。`Container`使用`decoration`和`padding`属性来配置其内容。
*   `BoxDecoration`有许多属性，如颜色、边框等，用于装饰`Container`小部件，这里，`color`用于设置容器的颜色。
*   `Container`小部件的`padding`是使用`EdgeInsets`类设置的，该类提供了指定填充值的选项。
*   `Center`是`Container`小部件的子小部件。同样，`Text`是`Center`小部件的子项。`Text`用于显示消息，`Center`用于将文本消息相对于父窗口小部件`Container`居中。

上面给出的代码的最终结果是一个布局示例，如下所示 -

![最后结果](img/bf1c36a3b74d48e9457f87400af06437.png)

## 多个子部件

在此类别中，给定的小部件将具有多个子小部件，并且每个小部件的布局都是唯一的。

例如，`Row`小部件允许在水平方向上布置其子部件，而`Column`小部件允许在垂直方向上布置其子部件。通过组合`Row`和`Column`，可以构建任何复杂程度的小部件。

让我们在本节中了解一些常用的小部件。

*   `Row` - 允许以水平方式排列其子项。
*   `Column` - 允许以垂直方式排列其子项。
*   `ListView` - 允许将其子项排列为列表。
*   `GridView` - 允许将其子项排列为画廊。
*   `Expanded` - 用于使行和列小部件的子项占据最大可能的区域。
*   `Table` - 基于表的小部件。
*   `Flow` - 基于流的小部件。
*   `Stack` - 基于堆栈的小部件。

## 高级布局应用

在本节中，让我们学习如何使用单个和多个子布局小部件通过自定义设计创建复杂的产品列表用户界面。

为此，请遵循以下顺序 -

*   在 Android studio 中创建一个新的Flutter应用程序，`product_layout_app`。
*   将`main.dart`代码替换为以下代码 -

```dart
import 'package:flutter/material.dart'; 
void main() => runApp(MyApp());

class MyApp extends StatelessWidget {
   // This widget is the root of your application.
   @override 
   Widget build(BuildContext context) {
      return MaterialApp( 
         title: 'Flutter Demo', theme: ThemeData( 
         primarySwatch: Colors.blue,), 
         home: MyHomePage(title: 'Product layout demo home page'),
      ); 
   } 
} 
class MyHomePage extends StatelessWidget {
   MyHomePage({Key key, this.title}) : super(key: key); 
   final String title;

   @override 
   Widget build(BuildContext context) {
      return Scaffold(
         appBar: AppBar(title: Text(this.title),), 
         body: Center(child: Text( 'Hello World', )), 
      ); 
   }
}
```

*   这里，
    *   我们通过扩展`StatelessWidget`而不是默认的`StatefulWidget`创建了`MyHomePage`小部件，然后删除了相关代码。
*   现在，根据指定的设计创建一个新的小部件`ProductBox`，如下所示 -

![产品盒](img/9c925d0a03b48aa2c5da2ea1e51e4baf.png)

*   `ProductBox`的代码如下。

```dart
class ProductBox extends StatelessWidget {
   ProductBox({Key key, this.name, this.description, this.price, this.image}) 
      : super(key: key); 
   final String name; 
   final String description; 
   final int price; 
   final String image;

   Widget build(BuildContext context) {
      return Container(
         padding: EdgeInsets.all(2), height: 120,  child: Card( 
            child: Row(
               mainAxisAlignment: MainAxisAlignment.spaceEvenly, children: <Widget>[
                  Image.asset("assets/appimages/" +image), Expanded(
                     child: Container(
                        padding: EdgeInsets.all(5), child: Column(
                           mainAxisAlignment: MainAxisAlignment.spaceEvenly, 
                              children: <Widget>[
                                 Text(this.name, style: TextStyle(fontWeight: 
                                 FontWeight.bold)), Text(this.description), 
                                 Text("Price: " + this.price.toString()), 
                              ], 
                           )
                        )
                     )
                  )
               ]
            )
         )
      );
   }
}
```

*   请遵守代码中的以下内容 -
    *   `ProductBox`使用了四个参数，如下所示 -
        *   `name` - 产品名称
        *   `description` - 产品描述
        *   `price` - 产品的价格
        *   `image` - 产品图片
    *   `ProductBox`使用七个内置小部件，如下所示 -
        *   `Container`
        *   `Expanded`
        *   `Row`
        *   `Column`
        *   `Card`
        *   `Text`
        *   `Image`
    *   `ProductBox`是使用上述小部件设计的。小部件的排列或层次结构如下图所示 -

![小部件的层次结构](img/504ab61113d0b3897deb114975fbf2bc.png)

*   现在，在应用程序的资产文件夹中放置一些用于产品信息的虚拟图像（见下文），并在`pubspec.yaml`文件中配置资产文件夹，如下所示 -

```yaml
assets: 
   - assets/appimages/floppy.png 
   - assets/appimages/iphone.png 
   - assets/appimages/laptop.png 
   - assets/appimages/pendrive.png 
   - assets/appimages/pixel.png 
   - assets/appimages/tablet.png
```

![iPhone](img/f4c45bc641c3eda5a683f241b0a22362.png)
`iPhone.png`

![像素](img/1fa4adf4399897cc8689550b222a9d47.png)
`像素.png`

![笔记本电脑](img/70b7a9afffc69d7d175e84cf94c68569.png)
`笔记本电脑.png`

![药片](img/16b511a5b5b66a2bbfcd989cbd85c33c.png)
`平板电脑.png`

![随身碟](img/4bd6bbefeebfae6eb2762190285376a9.png)
`Pendrive.png`

![软盘](img/3a37c2919e0b6259d1ca73617cb23919.png)
`软盘.png`

最后，使用`MyHomePage`小部件中的`ProductBox`小部件，如下所示 -

```dart
class MyHomePage extends StatelessWidget { 
   MyHomePage({Key key, this.title}) : super(key: key); 
   final String title;
```

```dart
@override 
Widget build(BuildContext context) {
   return Scaffold(
      appBar: AppBar(title:Text("Product Listing")), 
      body: ListView(
         shrinkWrap: true, padding: const EdgeInsets.fromLTRB(2.0, 10.0, 2.0, 10.0), 
         children: <Widget> [
            ProductBox(
               name: "iPhone", 
               description: "iPhone is the stylist phone ever", 
               price: 1000, 
               image: "iphone.png"
            ), 
            ProductBox(
               name: "Pixel", 
               description: "Pixel is the most featureful phone ever", 
               price: 800, 
               image: "pixel.png"
            ), 
            ProductBox( 
               name: "Laptop", 
               description: "Laptop is most productive development tool", 
               price: 2000, 
               image: "laptop.png"
            ), 
            ProductBox( 
               name: "Tablet", 
               description: "Tablet is the most useful device ever for meeting", 
               price: 1500, 
               image: "tablet.png"
            ), 
            ProductBox(
               name: "Pendrive", 
               description: "Pendrive is useful storage medium", 
               price: 100, 
               image: "pendrive.png"
            ), 
            ProductBox(
               name: "Floppy Drive", 
               description: "Floppy drive is useful rescue storage medium", 
               price: 20, 
               image: "floppy.png"
            ), 
         ],
      )
   );
}
```

在这里，我们使用`ProductBox`作为`ListView`小部件的子项。

产品布局应用程序（`product_layout_app`）的完整代码（`main.dart`）如下：

```dart
import 'package:flutter/material.dart'; 
void main() => runApp(MyApp());

class MyApp extends StatelessWidget { 
   // This widget is the root of your application. 
   @override 
   Widget build(BuildContext context) {
      return MaterialApp(
         title: 'Flutter Demo', theme: ThemeData(
            primarySwatch: Colors.blue,
         ), 
         home: MyHomePage(title: 'Product layout demo home page'), 
      );
   }
}
class MyHomePage extends StatelessWidget { 
   MyHomePage({Key key, this.title}) : super(key: key); 
   final String title;

   @override 
   Widget build(BuildContext context) { 
      return Scaffold( 
         appBar: AppBar(title: Text("Product Listing")), 
         body: ListView(
            shrinkWrap: true, 
            padding: const EdgeInsets.fromLTRB(2.0, 10.0, 2.0, 10.0), 
            children: <Widget>[ 
               ProductBox(
                  name: "iPhone", 
                  description: "iPhone is the stylist phone ever", 
                  price: 1000, 
                  image: "iphone.png"
               ), 
               ProductBox( 
                  name: "Pixel",    
                  description: "Pixel is the most featureful phone ever", 
                  price: 800, 
                  image: "pixel.png"
               ), 
               ProductBox( 
                  name: "Laptop", 
                  description: "Laptop is most productive development tool", 
                  price: 2000, 
                  image: "laptop.png"
               ), 
               ProductBox( 
                  name: "Tablet", 
                  description: "Tablet is the most useful device ever for meeting", 
                  price: 1500, 
                  image: "tablet.png"
               ), 
               ProductBox( 
                  name: "Pendrive", 
                  description: "Pendrive is useful storage medium", 
                  price: 100, 
                  image: "pendrive.png"
               ), 
               ProductBox(
                  name: "Floppy Drive", 
                  description: "Floppy drive is useful rescue storage medium", 
                  price: 20, 
                  image: "floppy.png"
               ), 
            ],
         )
      );
   }
}
class ProductBox extends StatelessWidget {
   ProductBox({Key key, this.name, this.description, this.price, this.image}) :
      super(key: key); 
   final String name; 
   final String description; 
   final int price; 
   final String image;

   Widget build(BuildContext context) {
      return Container(
         padding: EdgeInsets.all(2), 
         height: 120, 
         child: Card(
            child: Row(
               mainAxisAlignment: MainAxisAlignment.spaceEvenly, 
               children: <Widget>[ 
                  Image.asset("assets/appimages/" + image), 
                  Expanded( 
                     child: Container( 
                        padding: EdgeInsets.all(5), 
                        child: Column(    
                           mainAxisAlignment: MainAxisAlignment.spaceEvenly, 
                           children: <Widget>[ 
                              Text(
                                 this.name, style: TextStyle(
                                    fontWeight: FontWeight.bold
                                 )
                              ),
                              Text(this.description), Text(
                                 "Price: " + this.price.toString()
                              ), 
                           ], 
                        )
                     )
                  )
               ]
            )
         )
      );
   }
}
```

应用程序的最终输出如下：

![产品列表](img/1ca784ac8ff3687e8c329f3965db9461.png)