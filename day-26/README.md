# Day 26: 前缀树 (Trie)

把一组单词存进前缀树，支持精确查词和前缀查询。

## 做法

- 每个节点保存子节点字典 `children` 和是否为单词结尾的标记 `is_end`。
- `insert(word)`：逐字符向下走，没有的节点就新建，最后把结尾节点标记为 `is_end`。
- `search(word)`：沿字符走到对应节点，且该节点是单词结尾才返回 `True`。
- `starts_with(prefix)`：只要能沿前缀走到某个节点，就说明有单词以它开头。

## 运行

```bash
python3 day-26/trie.py
```
