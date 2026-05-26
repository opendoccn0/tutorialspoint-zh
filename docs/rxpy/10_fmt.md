# RxPY 有用资源

```python
import rx
from rx import of, operators
from rx.core import Observer

of(1, 2, 3, 4, 5).subscribe(
    on_next=lambda i: print("on_next:", i),
    on_error=lambda e: print("error:", e),
    on_completed=lambda: print("finished"),
)
```