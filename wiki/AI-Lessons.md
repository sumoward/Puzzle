# AI Lessons Learned — Puzzle

This page captures what I learned while building, modernizing, and testing **Puzzle** with AI coding tools.

## Key Takeaways

- Testing real-world dictionary files with AI caught subtle encoding edge cases like UTF-8 BOM headers that break first-word matching.
- Separating grid generation from directional word search made deterministic testing possible without mocking randomness.
- A clear CLI interface made it easy to experiment with custom grid sizes and word lists.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
