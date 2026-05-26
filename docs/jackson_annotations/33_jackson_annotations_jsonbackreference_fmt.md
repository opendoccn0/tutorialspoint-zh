# Jackson注释 - @JsonBackReference

`@JsonManagedReferences`和`@JsonBackReferences`用于显示具有父子关系的对象。`@JsonManagedReferences`用于引用父对象，`@JsonBackReferences`用于标记子对象。

## 输出

```json
{
   "id" : 1,
   "name" : "Learn HTML",
   "owner" : {
      "rollNo" : 1,
      "name" : "Mark"
   }
}
```