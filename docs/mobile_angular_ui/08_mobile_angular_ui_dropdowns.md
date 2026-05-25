# 移动 Angular UI - 下拉菜单

* * *

要在移动 Angular ui 中使用下拉菜单，您需要使用*.dropdown-menu*类。

这是显示下拉列表的示例。

**我们将在src/home/home.html**中添加更改。

```
<div class="list-group text-center">
   <div class="list-group-item list-group-item-home">
      <h1>{{msg}}</h1>
   </div>
   <div class="list-group-item list-group-item-home">
      <div class="btn-group">
         <a ui-turn-on='testDropdown' class='btn'>
            <i class="fa fa-caret-down" aria-hidden="true"></i>Tutorials
         </a>
         <ul
            class="dropdown-menu"
            ui-outer-click="Ui.turnOff('testDropdown')"
            ui-outer-click-if="Ui.active('testDropdown')"
            role="menu"
            ui-show="testDropdown"
            ui-state="testDropdown"
            ui-turn-off="testDropdown">
            <li><a>PHP</a></li>
            <li><a>JAVA</a></li>
            <li><a>MYSQL</a></li>
            <li class="divider"></li>
            <li><a>PYTHON</a></li>
         </ul>
      </div>
   </div>
</div>

```

我们在下拉列表中显示了教程列表。屏幕上的输出如下 -

![落下](img/b6a09587cc0c71f41f27c83ff1136f6f.png)