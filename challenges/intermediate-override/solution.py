"""
TODO:

Use typing.override to mark the methods of MarkdownWriter that replace
methods of Writer. Leave methods introduced by MarkdownWriter unmarked.
"""

from typing import override


class Writer:
    def write(self, text: str) -> None: ...

    def close(self) -> None: ...


class MarkdownWriter(Writer):
    @override
    def write(self, text: str) -> None: ...

    def heading(self, title: str) -> None: ...

    @override
    def close(self) -> None: ...


## End of your code ##
# pyright: reportImplicitOverride=error
writer = MarkdownWriter()
writer.write("Hello")
writer.heading("Introduction")
writer.close()
writer.write(42)  # expect-type-error
