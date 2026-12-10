---
type: project
status: active
area:
deadline:
collaborators: []
tags: []
created: {{date}}
updated: {{date}}
---
# {{title}}

**Goal.** One sentence.

## Outputs
```base
filters:
  and:
    - 'type == "output"'
    - file.inFolder(this.file.folder)
views:
  - type: table
    name: Outputs
    order:
      - file.name
      - kind
      - status
      - date
```

## Key concepts and sources
- [[ ]]

## Notes and decisions
