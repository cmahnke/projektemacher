---
outputs:
  - iiif-collection
  - html
  - rss
  - oai-data
  - rs-description
  - rs-capabilitylist
  - rs-resourcelist
cascade:
  - target:
      kind: 'section'
      path: '/post/**'
    outputs:
      - rs-capabilitylist
      - rs-resourcelist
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
