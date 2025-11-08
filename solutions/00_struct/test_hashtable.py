# test_hash_debug.py

from my_hashtable import HashTable  # 假设你的 HashTable 在 my_hashtable.py 中
# from tt import HashTable  # 假设你的 HashTable 在 my_hashtable.py 中


def main():
    ht = HashTable()

    print("=== 初始状态 ===")
    ht.display()
    print(f"size: {ht.size}, capacity: 8\n")

    # 插入几个键，观察哈希分布
    print(">>> 插入 ('apple', 10)")
    ht.put("apple", 10)
    ht.display()

    print(">>> 插入 ('banana', 20)")
    ht.put("banana", 20)
    ht.display()

    print(">>> 插入 ('cherry', 30)")
    ht.put("cherry", 30)
    ht.display()

    # 插入一个可能和 apple 冲突的 key（取决于 hash 值）
    print(">>> 插入 ('date', 40) —— 可能与 'apple' 冲突")
    ht.put("date", 40)
    ht.display()

    print("当前 size:", ht.size)
    print("负载因子:", ht.size / 8)

    # 触发扩容（再插入几个）
    print("\n>>> 插入更多元素以触发扩容...")
    ht.put("elderberry", 50)
    ht.put("fig", 60)
    ht.put("grape", 70)  # 此时 size=6, 负载因子 = 6/8 = 0.75 > 0.7 → 扩容！

    print("=== 扩容后状态 (capacity=16) ===")
    ht.display()
    print(f"size: {ht.size}, capacity: 16\n")

    # 测试 get 和 remove
    print(">>> 获取 'banana':", ht.get("banana"))
    print(">>> 获取 'mango'（不存在）:", ht.get("mango"))

    print("\n>>> 删除 'apple'")
    ht.remove("apple")
    ht.display()

    print(">>> 删除 'xxx'（不存在）:", ht.remove("xxx"))

    # 遍历所有键值对
    print("\n>>> 遍历所有键值对:")
    ht.for_each(lambda k, v: print(f"  {k} => {v}"))


if __name__ == '__main__':
    main()