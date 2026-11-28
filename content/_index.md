---
outputs:
  - iiif-collection
  - html
  - rss
  - oai-data
cascade:
  - target:
      kind: 'page'
      path: '/privacy'
    params:
      sitemap:
        disable: true
  - target:
      kind: 'page'
      path: 'privacy'
    params:
      sitemap:
        disable: true
---
