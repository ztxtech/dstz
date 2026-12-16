## Summary

<!-- Describe the change and why it is useful. -->

## Related issue

<!-- Link an issue or discussion, for example: Fixes #123 -->

## Changes

<!-- List the main code, documentation, or workflow changes. -->

## Verification

<!-- Paste the commands you ran and their results. -->

```bash
python -m pytest
```

For documentation changes:

```bash
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

## Checklist

- [ ] The change is focused and stays within the scope of the linked issue.
- [ ] Tests cover new or changed behavior, or the change does not affect runtime behavior.
- [ ] Public docstrings, generated documentation, and examples are updated when behavior changes.
- [ ] No credentials, tokens, or private data are included.
