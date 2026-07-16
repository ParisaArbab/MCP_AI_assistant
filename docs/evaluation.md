# Evaluation Results

This project uses simple portfolio-level evaluation because it is a starter MCP assistant.

| Metric | Result | Notes |
|---|---:|---|
| Unit test pass rate | 100% | Calculator and file reader tests pass with pytest. |
| Tool coverage | 4 tools | Calculator, weather, file reader, URL fetcher. |
| Local calculator latency | < 50 ms | Simple math expressions run locally. |
| External API latency | Network-dependent | Weather and URL tools depend on the external service. |
| Safety checks | Basic | The calculator avoids eval and only allows math operators. |

Future evaluation can add tool-selection accuracy, human ratings, hallucination checks, and end-to-end MCP client tests.
