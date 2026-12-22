::: {.gallery}

<% for (const item of items) { %>

::: {.piece}

::: {.piece-photo}
![](<%= item.image %>){group="gallery" fig-alt="<%- item.alt %>" description="<%- item.title %>" loading="lazy"}
:::

```{=html}
<h2 class="piece-name"><%= item.title %></h2>
<% if (item.facts) { %><p class="piece-facts"><%= item.facts %></p><% } %>
<% if (item.description) { %><p class="piece-text"><%= item.description %></p><% } %>
```

:::

<% } %>

:::
