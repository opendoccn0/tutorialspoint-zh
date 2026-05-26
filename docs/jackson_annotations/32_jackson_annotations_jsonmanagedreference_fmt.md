# Jackson注释 - @JsonManagedReference

@JsonManagedReference和@JsonBackReference用于显示具有父子关系的对象。@JsonManagedReference用于引用父对象，@JsonBackReference用于标记子对象。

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