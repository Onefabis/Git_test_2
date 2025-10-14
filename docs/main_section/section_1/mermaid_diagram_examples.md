# Mermaid diagram examples
~~~mermaid
flowchart LR
    A["Christmas"] -- Get money --> B("Go shopping")
    B --> C{"Link to Github.com"} & n1["Untitled Node"]
    C -- Section 2 --> D["Go to H1 title link"]
    C -- Section 2 --> E["Go to paragraph link"]
    C -- Section 3 --> F["Go to span target link"]
    style B fill:#FFD600
    style C stroke-width:4px,stroke-dasharray: 5, text-decoration: underline
    style n1 stroke:#FFD600
    style D text-decoration: underline
    style E text-decoration: underline
    click C "http://www.github.com"
    click D "../section_2/section2.html#section2-title"
    click E "../section_2/section2.html#paragraph-target"
    click F "../section_2/section2.html#span-target"
~~~
t 
~~~mermaid
graph TD;
    A-->B;
    A-.->C;
    B-.->D;
    C--test-->D;
    A-.-test2-->D;
    
A["data1"]
B["data2"]
C["data3"]
D["data4"]
~~~




