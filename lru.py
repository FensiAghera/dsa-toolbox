from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar


K = TypeVar("K")
V = TypeVar("V")


@dataclass
class _Node(Generic[K, V]):
    key: K
    val: V
    prev: Optional["_Node[K, V]"] = None
    next: Optional["_Node[K, V]"] = None


class LRUCache(Generic[K, V]):
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self.capacity = capacity
        self._map: dict[K, _Node[K, V]] = {}
        self._head: Optional[_Node[K, V]] = None
        self._tail: Optional[_Node[K, V]] = None

    def __len__(self) -> int:
        return len(self._map)

    def get(self, key: K) -> Optional[V]:
        node = self._map.get(key)
        if node is None:
            return None
        self._move_to_front(node)
        return node.val

    def put(self, key: K, val: V) -> None:
        node = self._map.get(key)
        if node is not None:
            node.val = val
            self._move_to_front(node)
            return

        node = _Node(key=key, val=val)
        self._map[key] = node
        self._add_to_front(node)

        if len(self._map) > self.capacity:
            self._evict_lru()

    def _add_to_front(self, node: _Node[K, V]) -> None:
        node.prev = None
        node.next = self._head
        if self._head is not None:
            self._head.prev = node
        self._head = node
        if self._tail is None:
            self._tail = node

    def _remove(self, node: _Node[K, V]) -> None:
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self._head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self._tail = node.prev
        node.prev = None
        node.next = None

    def _move_to_front(self, node: _Node[K, V]) -> None:
        if node is self._head:
            return
        self._remove(node)
        self._add_to_front(node)

    def _evict_lru(self) -> None:
        if self._tail is None:
            return
        node = self._tail
        self._remove(node)
        self._map.pop(node.key, None)

