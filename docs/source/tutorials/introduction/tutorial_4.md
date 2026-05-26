# Tutorial 4



## Foo

:::{mermaid}
graph TD
    A --> B
:::

:::{code-block} bash
echo hello
:::


Dropdown from `sphinx_design`:

:::{dropdown} Click to expand
Hidden content.
:::


::::{tab-set}

:::{tab-item} Bash
```console
$ echo hello
:::

:::{tab-item} Python
```py
print("hello")
:::

::::


:::{code-block} python
:caption: This is a caption
:emphasize-lines: 2,3
:lineno-start: 1

a = 1
b = 2
c = 3
:::


:::{note}
:class: dropdown
foo
:::