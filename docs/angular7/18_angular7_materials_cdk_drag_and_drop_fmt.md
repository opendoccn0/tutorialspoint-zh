# Angular 7 - 材质/CDK - 拖放

Angular 7 CDK 添加的新拖放功能有助于从列表中拖放元素。我们将借助示例了解拖放模块的工作原理。该功能已添加到 cdk 中。我们需要首先下载依赖项，如下所示：

```
npm install @angular/cdk --save
```

![拖放功能](img/706a9ae28cf976fdf77de732b1c39cad.png)

一旦完成上述步骤。让我们在 `app.module.ts` 中导入拖放模块，如下所示：

```
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppRoutingModule , RoutingComponent} from './app-routing.module';
import { AppComponent } from './app.component';
import { NewCmpComponent } from './new-cmp/new-cmp.component';
import { ChangeTextDirective } from './change-text.directive';
import { SqrtPipe } from './app.sqrt';
import { MyserviceService } from './myservice.service';
import { HttpClientModule } from '@angular/common/http';
import { ScrollDispatchModule } from '@angular/cdk/scrolling';
import { DragDropModule } from '@angular/cdk/drag-drop';

@NgModule({
   declarations: [
      SqrtPipe,
      AppComponent,
      NewCmpComponent,
      ChangeTextDirective,
      RoutingComponent
   ],
   imports: [
      BrowserModule,
      AppRoutingModule,
      HttpClientModule,
      ScrollDispatchModule,
      DragDropModule
   ],
   providers: [MyserviceService],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

`DragDropModule` 是从 `@angular/cdk/drag-drop` 导入的，并且该模块被添加到导入数组中，如上所示。

我们将使用 API [(http://jsonplaceholder.typicode.com/users)](http://jsonplaceholder.typicode.com/users) 中的详细信息显示在屏幕上。我们有服务将从 API 获取数据，如下所示：

**myservice.service.ts**

```
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
   providedIn: 'root'
})
export class MyserviceService {
   private finaldata = [];
   private apiurl = "http://jsonplaceholder.typicode.com/users";
   constructor(private http: HttpClient) { }
   getData() {
      return this.http.get(this.apiurl);
   }
}
```

完成后调用 `app.component.ts` 内的服务，如下所示：

```
import { Component } from '@angular/core';
import { MyserviceService } from './myservice.service';

@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 7 Project!';
   public personaldetails = [];
   constructor(private myservice: MyserviceService) {}
   ngOnInit() {
      this.myservice.getData().subscribe((data) => {
         this.personaldetails = Array.from(Object.keys(data), k=>data[k]);
         console.log(this.personaldetails);
      });
   }
}
```

我们在 `personaldetails` 变量中提供了所需的数据。现在让我们使用相同的内容向用户显示，如下所示：

```
<h3>Angular 7 - Drag and Drop Module</h3>
<div>
   <div *ngFor="let item of personaldetails; let i = index" class="divlayout">
      {{item.name}}
   </div >
</div>
```

我们添加了 `class = "divlayout"` ，该类的详细信息位于 `app.component.css` 中。

```
.divlayout{
   width: 40%;
   background-color: #ccc;
   margin-bottom: 5px;
   padding: 10px 10px;
   border: 3px solid #73AD21;
}
```

以下屏幕将显示在浏览器中：

![拖放](img/6b788dbd3371845ada4b84c3190139bc.png)

它不会拖放任何东西，我们需要在 `app.component.html` 中添加拖放 `cdk` 属性，如下所示：

```
<h3>Angular 7 - Drag and Drop Module</h3>
<div cdkDropList
   #personList = "cdkDropList"
   [cdkDropListData] = "personaldetails"
   [cdkDropListConnectedTo] = "[userlist]"
   class = "example-list"
   (cdkDropListDropped) = "onDrop($event)" >

<div *ngFor = "let item of personaldetails; 
      let i = index" class = "divlayout" cdkDrag>
      {{item.name}}
   </div >
</div>
```

突出显示的属性是执行拖放所需的所有属性。当您签入浏览器时，它允许您拖动项目。它不会将其放入列表中，并且当您离开鼠标指针时将保持原样。

![拖放模块](img/554f9ba5748d79504d2e7273ce88c810.png)

在这里，它允许从列表中拖动项目，但是一旦您离开鼠标指针，它就会移至同一位置。要添加放置功能，我们需要在 `app.component.ts` 中添加 `onDrop` 事件，如下所示：

首先，我们必须导入 `CdkDragDrop` cdk 模块，如下所示：

```
import {CdkDragDrop, moveItemInArray, transferArrayItem} 
from '@angular/cdk/drag-drop';
```

这是 `app.component.ts` 中的完整代码：

```
import { Component } from '@angular/core';
import { MyserviceService } from './myservice.service';
import {CdkDragDrop, moveItemInArray, transferArrayItem} from '@angular/cdk/drag-drop';

@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 7 Project!';
   public personaldetails = [];
   constructor(private myservice: MyserviceService) {}
   ngOnInit() {
      this.myservice.getData().subscribe((data) => {
         this.personaldetails = Array.from(Object.keys(data), 
         k=>data[k]);
         console.log(this.personaldetails);
      });
   }
   onDrop(event: CdkDragDrop<string[]>) {
      if (event.previousContainer === event.container) {
         moveItemInArray(event.container.data, 
            event.previousIndex, event.currentIndex);
      } else {
         transferArrayItem(event.previousContainer.data,
         event.container.data,
         event.previousIndex,
         event.currentIndex);
      }
   }
}
```

函数 `onDrop` 负责将拖动的项目放到所需的位置。

它利用了我们从 cdk 拖放模块导入的 `moveItemInArray` 和 `transferArrayItem`。

现在让我们在浏览器中再次查看演示：

![拖放位置](img/726768580f992b79f25851f68e7961d5.png)

现在它允许您将项目拖放到所需的位置，如上所示。该功能工作非常流畅，没有任何闪烁问题，并且可以在您的应用程序中任何需要的地方使用。