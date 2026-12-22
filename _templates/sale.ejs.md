::: {.sale-grid}

<% for (const item of items) { %>

::: {.sale-card .is-<%= item.status %>}

::: {.sale-photo}
![](<%= item.image %>){group="sale" fig-alt="<%- item.alt %>" description="<%- item.title %>" loading="lazy"}
:::

```{=html}
<h3 class="piece-name"><%= item.title %></h3>
<p class="piece-facts"><%= item.facts %></p>
<p class="piece-text"><%= item.description %></p>
<div class="sale-foot">
<% if (item.status === 'available') { %>
<span class="price"><%= item.price %></span>
<a class="btn btn-primary btn-sm" href="mailto:<%= templateParams.email %>?subject=<%= encodeURIComponent('Asking about ' + item.title + ' (' + item.code + ')') %>">Ask about this piece</a>
<% } else { %>
<span class="price"><%= item.status === 'sold' ? 'Sold' : 'Reserved' %></span>
<% } %>
</div>
```

:::

<% } %>

:::
