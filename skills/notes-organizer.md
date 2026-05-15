# Notes Organizer

Use this guide when the task is to organize loose notes, tag inbox items, or batch classify untagged notes.

## Environment

- Service base URL: replace with your own notes service endpoint
- Expected note payload: plain text, sometimes with image links or OCR text

## Suggested workflow

### 1. Check stats

```bash
curl -s http://127.0.0.1:20045/api/stats
```

If `untagged` is `0`, report that there is nothing new to organize.

### 2. Fetch untagged notes

```bash
curl -s http://127.0.0.1:20045/api/notes/untagged
```

Expected fields usually include:

- `id`
- `content`
- `created_at`

### 3. Read and classify

Assign 1-3 tags per note. Reuse existing tags when possible.

### 4. Batch update

```bash
curl -s -X POST http://127.0.0.1:20045/api/notes/batch \
  -H "Content-Type: application/json" \
  -d '{"updates":[{"id":1,"tags":"work,project-a"},{"id":2,"tags":"personal,todo"}]}'
```

## Tag suggestions

| Tag | Use for |
|-----|---------|
| `work` | client work, projects, operations |
| `tech` | code, tooling, debugging, architecture |
| `personal` | life admin, shopping, family |
| `todo` | clear next actions |
| `idea` | ideas, drafts, inspiration |
| `reference` | links, bookmarks, copied material |
| `summary` | recap, review, synthesis |

## Reporting format

After organizing, report:

- how many notes were processed
- which tags were used
- whether any repeated topic suggests creating a summary note
