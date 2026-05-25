# Angular 2 - 服务

---

当需要向各个模块提供通用功能时，使用服务。例如，我们可以拥有可以在各个模块之间重用的数据库功能。因此，您可以创建一个具有数据库功能的服务。

![模块](img/4586f4f8bcf8760b27888675f1e6f922.png)

## 创建服务时需要执行以下关键步骤

**步骤 1** - 创建一个具有 `@Injectable()` 装饰器的单独类。可注入装饰器允许在任何 Angular JS 模块中注入和使用此类的功能。

```typescript
@Injectable() 
export class classname {  
}
```

**步骤 2** - 接下来在您的 `appComponent` 模块或要在其中使用该服务的模块中，您需要将其定义为 `@Component` 装饰器中的提供者。

```typescript
@Component ({  
   providers : [classname] 
})
```