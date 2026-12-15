from __future__ import annotations

from typing import Any, AsyncIterator, Awaitable, Callable, Dict, Generator, Generic, Iterator, List, Mapping, NamedTuple, Optional, TypeVar

ItemT = TypeVar("ItemT")
PageT = TypeVar("PageT")

__all__ = ["PageSpec", "SyncPage", "AsyncPage", "AsyncPageRequest"]


class PageSpec(NamedTuple):
    items: str
    """Campo con la lista (``data`` o ``items``)."""
    next: str
    """Campo con la siguiente posición (``next_cursor`` o ``next_offset``)."""
    param: str
    """Parámetro que la recibe (``cursor`` u ``offset``)."""


class _PageBase(Generic[ItemT, PageT]):
    def __init__(self, model: PageT, query: Mapping[str, Any], spec: PageSpec) -> None:
        self.model = model
        """La página tal cual la devuelve la API."""
        self._query = dict(query)
        self._spec = spec

    @property
    def items(self) -> List[ItemT]:
        """Elementos de esta página."""
        return list(getattr(self.model, self._spec.items) or [])

    @property
    def next(self) -> Any:
        """Cursor u offset de la página siguiente; ``None`` en la última."""
        return getattr(self.model, self._spec.next, None)

    def has_next_page(self) -> bool:
        return self.next is not None

    def _next_query(self) -> Dict[str, Any]:
        return {**self._query, self._spec.param: self.next}

    def __getattr__(self, name: str) -> Any:
        # page.data, page.next_cursor, page.total... delegan en el modelo de la página.
        if name.startswith("_"):
            raise AttributeError(name)
        return getattr(self.model, name)

    def __len__(self) -> int:
        return len(self.items)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(items={len(self.items)}, next={self.next!r})"


class SyncPage(_PageBase[ItemT, PageT]):
    """Una página de un listado. Iterarla recorre los elementos de **todas** las páginas.

    ```python
    page = client.list_contacts(limit=50)   # solo la primera página
    for contact in client.list_contacts(tag="vip"):   # todas
        ...
    ```
    """

    def __init__(self, model: PageT, fetch: Callable[[Mapping[str, Any]], PageT], query: Mapping[str, Any], spec: PageSpec) -> None:
        super().__init__(model, query, spec)
        self._fetch = fetch

    def next_page(self) -> Optional[SyncPage[ItemT, PageT]]:
        if not self.has_next_page():
            return None
        query = self._next_query()
        return SyncPage(self._fetch(query), self._fetch, query, self._spec)

    def iter_pages(self) -> Iterator[SyncPage[ItemT, PageT]]:
        page: Optional[SyncPage[ItemT, PageT]] = self
        while page is not None:
            yield page
            page = page.next_page()

    def __iter__(self) -> Iterator[ItemT]:
        for page in self.iter_pages():
            yield from page.items


class AsyncPage(_PageBase[ItemT, PageT]):
    """Una página de un listado asíncrono. ``async for`` recorre los elementos de todas las páginas."""

    def __init__(self, model: PageT, fetch: Callable[[Mapping[str, Any]], Awaitable[PageT]], query: Mapping[str, Any], spec: PageSpec) -> None:
        super().__init__(model, query, spec)
        self._fetch = fetch

    async def next_page(self) -> Optional[AsyncPage[ItemT, PageT]]:
        if not self.has_next_page():
            return None
        query = self._next_query()
        return AsyncPage(await self._fetch(query), self._fetch, query, self._spec)

    async def iter_pages(self) -> AsyncIterator[AsyncPage[ItemT, PageT]]:
        page: Optional[AsyncPage[ItemT, PageT]] = self
        while page is not None:
            yield page
            page = await page.next_page()

    async def __aiter__(self) -> AsyncIterator[ItemT]:
        async for page in self.iter_pages():
            for item in page.items:
                yield item


class AsyncPageRequest(Generic[ItemT, PageT]):
    """Resultado de un listado asíncrono: ``await`` da la primera página y ``async for`` recorre todas.

    ```python
    page = await client.list_contacts(limit=50)
    async for contact in client.list_contacts(tag="vip"):
        ...
    ```
    """

    def __init__(self, fetch: Callable[[Mapping[str, Any]], Awaitable[PageT]], query: Mapping[str, Any], spec: PageSpec) -> None:
        self._fetch = fetch
        self._query = dict(query)
        self._spec = spec

    async def _first(self) -> AsyncPage[ItemT, PageT]:
        return AsyncPage(await self._fetch(self._query), self._fetch, self._query, self._spec)

    def __await__(self) -> Generator[Any, None, AsyncPage[ItemT, PageT]]:
        return self._first().__await__()

    async def __aiter__(self) -> AsyncIterator[ItemT]:
        page = await self._first()
        async for item in page:
            yield item
