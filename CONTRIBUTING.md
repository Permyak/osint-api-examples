# Contributing

Choose a concrete research question that can be answered through a documented, public, read-only API. Use a public dataset and a safe default query that readers can run as written.

1. Add a short Python script under `examples/`. Use the standard library and keep requests bounded. Match the existing JSON output style and include a source URL.
2. Add the research question, run command, and official API documentation to the README. Mention any source limitations that affect how to interpret the output.
3. Run the exact README command and include the result of that check in your pull request. Discuss larger changes in an issue before implementing them.

When reporting a broken example, include the command, Python version, and error message. Remove credentials and private data from logs and screenshots.
