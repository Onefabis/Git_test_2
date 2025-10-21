
# General page with examples

```{admonition} Custom titled admonition
Text
```
<project:table_examples.md#-get-started>

[Link to Get-started](table_examples.md#heading-target)
## H2 Title

{octicon}`heart-fill;1em;sd-text-danger` Octicon

❤️ Emojii
thei
```{attention}
  Climate change is real.
```

```{important}

   Cliff ahead: Don't drive off it.
```

```{danger}

   Mad scientist at work!
```

```{warning}

   Does not compute.
```

```{hint}

   Insulators insulate, until they are subject to ______ voltage.
```

[Link to H3 Title on the same page](#heading-target)

[Link to the paragraph on the same page](#paragraph-target)

[Link to the span element on the same page](#span-target)

[Link to the note element on the same page](#directive-target)

And here's {ref}`a reference to this section <section-two>`.
I can also reference the section without specifying my title.


(heading-target)=
### H3 Title


{bdg-primary}`Colored line`

## H2 Second title
[]{#paragraph-target}
This is a paragraph, with an `id` attribute. This section is designed to provide a brief overview of the content presented on the page. Users can quickly understand the purpose and focus by reviewing the information summarized here. Clear navigation and layout help guide the user experience effectively.

This is a [span with an `id` attribute]{#span-target}. 

Information presented in this area should be concise and relevant to the user's goals. Visual elements and text should work together to support the message. Consistency in formatting ensures a cohesive appearance across the docs.

```{note}
:name: directive-target

This is a directive with a `name` option. It should represent the content of the note where we could jump from another parts of this page or even from another pages in the project.
```

* * *

% This comment won't make it into the outputs!
(section-two)=
Here's another section

```{figure} ../_static/Main_section/zara.jpg
:alt: Example image
:width: 150px
:align: center

This is a caption in __Regular__
```
<br>
<br>

```{figure-md} 
![](/_static/Main_section/zara.jpg){width=150px}

This is a caption in __Markdown__
```

![alt text](../_static/Main_section/zara.jpg)


\
<br>

```{line-block}
**Fleas:**
  Adam
  Had 'em.
```

- Lists can start with `-` or `*`
  * My other, nested
  * bullet point list!

1. My numbered list
2. has two points

```python
from a import b
c = "string"
```

{lineno-start=1 emphasize-lines="2,3"}
```python
a = 1
b = 2
c = 3
```

H{sub}`2`O, and 4{sup}`th` of July


**strong**, _emphasis_, `literal text`, \*escaped symbols\*
~~strikethrough with *emphasis*~~

**Fleas** \
Adam \
Had 'em.

{attribution="Hamlet act 4, Scene 5"}
> We know what we are, but know not what we may be.

{.glossary}
my term
: Definition of the term

{term}`my term`

- This is a manually-numbered footnote reference.[^3]
- This is an auto-numbered footnote reference.[^myref]

```{math}
:label: my-equation
w_{t+1} = (1 + r_{t+1}) s(w_t) + y_{t+1}
```

See [](#my-equation) for more information!


```{dropdown} Dropdown title
Dropdown content
```
% // generated link will be, for instance, 'issue 123', the link will be 'https://github.com/sphinx-doc/sphinx/issues/123'

External link to the github {git_issue}`123`.


eia


[^myref]: This is an auto-numbered footnote definition.
[^3]: This is a manually-numbered footnote definition.

