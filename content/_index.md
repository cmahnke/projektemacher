---
outputs:
  - iiif-collection
  - html
  - rss
  - rs-description
  - rs-capabilitylist
  - rs-resourcelist
  - rs-well-known
cascade:
  - target:
      kind: 'section'
      path: '/post/**'
    outputs:
      - rs-capabilitylist
      - rs-resourcelist
  - target:
      kind: 'page'
      path: '/post/**'
    outputs:
      - dc-xml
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
