# Angular7 - Http 客户端

***

`HttpClient`将帮助我们获取外部数据、发布数据等。我们需要导入`http`模块才能使用`http`服务。让我们考虑一个例子来了解如何使用`http`服务。

要开始使用`http`服务，我们需要在`app.module.ts`中导入模块，如下所示：

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { AppRoutingModule , RoutingComponent} from './app-routing.module';
import { AppComponent } from './app.component';
import { NewCmpComponent } from './new-cmp/new-cmp.component';
import { ChangeTextDirective } from './change-text.directive';
import { SqrtPipe } from './app.sqrt';
import { MyserviceService } from './myservice.service';
import { HttpClientModule } from '@angular/common/http';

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
      HttpClientModule
   ],
   providers: [MyserviceService],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

如果您看到突出显示的代码，则说明我们已从`@angular/common/http`导入了`HttpClientModule`，并且同样的内容也添加到了`imports`数组中。

我们将使用上面声明的`httpclient`模块从服务器获取数据。我们将在上一章中创建的服务中执行此操作，并使用我们想要的组件内的数据。

**myservice.service.ts**

```typescript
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

添加了一个名为`getData`的方法，该方法返回为给定`url`获取的数据。

从`app.component.ts`调用`getData`方法，如下所示：

```typescript
import { Component } from '@angular/core';
import { MyserviceService } from './myservice.service';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   title = 'Angular 7 Project!';
   public persondata = [];
   constructor(private myservice: MyserviceService) {}
   ngOnInit() {
      this.myservice.getData().subscribe((data) => {
         this.persondata = Array.from(Object.keys(data), k=>data[k]);
         console.log(this.persondata);
      });
   }
}
```

我们调用`getData`方法，该方法返回可观察类型数据。它使用了`subscribe`方法，它有一个带有我们需要的数据的箭头函数。

当我们在浏览器中检查时，控制台显示数据，如下所示：

![获取数据](img/ec86f1b7c92571b66f1c753e38c36f7e.png)

让我们使用`app.component.html`中的数据，如下所示：

```html
<h3>Users Data</h3>
<ul>
   <li *ngFor="let item of persondata; let i = index">
      {{item.name}}
   </li>
</ul>
```

**输出**

![用户数据](img/7935fec702d8a9f035ca87e690a26067.png)