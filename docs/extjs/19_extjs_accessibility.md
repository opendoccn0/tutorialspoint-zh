# Ext.js - 辅助功能

* * *

一般来说，可访问性意味着可用性，内容可访问意味着内容可用。

在软件术语中，应用程序可访问意味着该应用程序可供所有人使用。这里，所有人是指残疾人、视力障碍者或使用屏幕阅读器使用计算机的人或喜欢使用键盘而不是使用鼠标进行导航的人。使用键盘而不是鼠标进行导航。

可访问的应用程序称为 ARIA（可访问的富互联网应用程序）。

## Ext JS 中的可访问性

Ext JS 的设计就是要记住这一点，它应该适用于所有键盘导航。它具有内置的选项卡索引和焦点功能，并且默认情况下始终处于启用状态，因此我们不需要添加任何属性来启用此功能。

此功能允许所有支持键盘的组件在用户切换时与用户交互。例如，我们可以使用选项卡而不是鼠标来移动到下一个组件。同样，我们可以使用shift+tab向后移动，使用键盘上的回车键单击等。

### 焦点样式和选项卡

使用按键进行 Tab 键切换时，焦点是内置在 Extjs 中的。

以下示例展示了当焦点随选项卡变化时样式如何变化。

[*现场演示*](http://tpcg.io/NAZeXn) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdnjs.cloudflare.com/ajax/libs/extjs/6.0.0/classic/theme-crisp/resources/theme-crisp-all.css" 
         rel = "stylesheet" />
      <script type = "text/javascript" 
         src = "https://cdnjs.cloudflare.com/ajax/libs/extjs/6.0.0/ext-all.js"></script>

      <script type = "text/javascript">
         Ext.onReady(function(){
            Ext.create('Ext.Button', {
               renderTo: Ext.getElementById('button1'),
               text: 'Button1',

               listeners: {
                  click: function() {
                     Ext.MessageBox.alert('Alert box', 'Button 1 is clicked');	
                  }
               }
            });
            Ext.create('Ext.Button', {
               renderTo: Ext.getElementById('button2'),
               text: 'Button2',

               listeners: {
                  click: function() {
                     Ext.MessageBox.alert('Alert box', 'Button 2 is clicked');	
                  }
               }
            });
            Ext.create('Ext.Button', {
               renderTo: Ext.getElementById('button3'),
               text: 'Button3',

               listeners: {
                  click: function() {
                     Ext.MessageBox.alert('Alert box', 'Button 3 is clicked');	
                  }
               }
            });
         });     
      </script>
   </head>

   <body> <p>Please click the button to see event listener:</p>
      <span id = "button3"/>
      <span id = "button2"/>
      <span id = "button1"/>
   </body>
</html>

```

要查看效果，请使用 Tab 从下一个按钮移动，使用 Shift+Tab 向后聚焦。使用 Enter 并查看聚焦按钮的相关警报如何弹出。

[/extjs/src/example_focus_style.htm](/extjs/src/example_focus_style.htm)

### 咏叹调主题

ExtJS 为视障人士提供主题咏叹调。

以下示例显示了适合视障人士轻松理解的咏叹调主题。

[*现场演示*](http://tpcg.io/HFAgDt) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdnjs.cloudflare.com/ajax/libs/extjs/6.0.0/classic/theme-aria/resources/theme-aria-all.css" 
         rel = "stylesheet" />
      <script type = "text/javascript" 
         src = "https://cdnjs.cloudflare.com/ajax/libs/extjs/6.0.0/ext-all.js"></script>

      <script type = "text/javascript">
         Ext.require([
            'Ext.grid.*',
            'Ext.data.*'
         ]);

         // Creation of data model
         Ext.define('StudentDataModel', {
            extend: 'Ext.data.Model',
            fields: [
               {name: 'name', mapping : 'name'},
               {name: 'age', mapping : 'age'},
               {name: 'marks', mapping : 'marks'}
            ]
         });

         Ext.onReady(function() {
            // Store data
            var myData = [
               { name : "Asha", age : "16", marks : "90" },
               { name : "Vinit", age : "18", marks : "95" },
               { name : "Anand", age : "20", marks : "68" },
               { name : "Niharika", age : "21", marks : "86" },
               { name : "Manali", age : "22", marks : "57" }
            ];

            // Creation of first grid store
            var firstGridStore = Ext.create('Ext.data.Store', {
               model: 'StudentDataModel',
               data: myData
            });

            // Creation of first grid
            var firstGrid = Ext.create('Ext.grid.Panel', {
               store            : firstGridStore,
               columns          :
               [{ 
                  header: "Student Name",
                  dataIndex: 'name',	
                  id : 'name',    
                  flex:  1,  			
                  sortable: true
               },{
                  header: "Age", 
                  dataIndex: 'age',
                  flex: .5, 
                  sortable: true
               },{
                  header: "Marks",
                  dataIndex: 'marks',
                  flex: .5, 
                  sortable: true
               }],
               stripeRows       : true,
               title            : 'First Grid',
               margins          : '0 2 0 0'
            });

            // Creation of a panel to show both the grids.
            var displayPanel = Ext.create('Ext.Panel', {
               width        : 600,
               height       : 200,

               layout       : {
                  type: 'hbox',
                  align: 'stretch',
                  padding: 5
               },
               renderTo     : 'panel',
               defaults     : { flex : 1 }, 
               items        : [ 
                  firstGrid
               ]
            });
         });
      </script>
   </head>

   <body>
      <div id = "panel" > </div>
   </body>
</html>

```

上述程序将产生以下结果。您可以使用选项卡和鼠标上下键在网格上移动焦点，该主题基本上是针对视障人士的。

[/extjs/src/example_aria_theme.htm](/extjs/src/example_aria_theme.htm)**