# Global Flow Chart

This flow chart represents the overall lifecycle of a Playwright test run in this project, from environment setup to test reporting and cleanup.

```mermaid
flowchart TD
    A[Start] --> B[Initialize Test Environment]
    B --> C[Load Test Configuration]
    C --> D[Run Test Suite]
    D --> E{Test Case}
    E -->|Pass| F[Log Success]
    E -->|Fail| G[Log Failure]
    F --> H[Generate Test Report]
    G --> H
    H --> I[Cleanup Environment]
    I --> J[End]
```
