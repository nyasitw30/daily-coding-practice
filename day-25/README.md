# Day 25: LRU 缓存 (LRU Cache)

容量固定的缓存：满了再放入新条目时，淘汰最久未使用的那个（Least Recently Used）。

## 做法

- 用 `OrderedDict` 保存条目，顺序即使用新旧：最旧在前、最新在后。
- `get` 命中后用 `move_to_end` 把该键挪到末尾，标记为最近使用。
- `put` 更新已有键同样挪到末尾；新增后若超过容量，用 `popitem(last=False)` 淘汰最旧条目。
- `get`、`put` 均为 O(1)。

## 运行方法

```bash
python3 day-25/lru_cache.py
```

输出示例：`size=2`。

## 自测

文件末尾的 `assert` 覆盖了命中刷新顺序、淘汰最久未使用条目、原地更新不淘汰，直接运行文件即执行自测。
