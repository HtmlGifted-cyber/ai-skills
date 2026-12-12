---
name: smallest-real-world-test
description: Design the lowest-risk representative test of an outcome the user actually needs.
---

# Smallest Real-World Test

Use when a demo, proxy, or checklist doesn't prove the intended result.

1. State one uncertainty as a question. Define a pass, a failure, and an inconclusive result before selecting a test.
2. Pick one representative user, item, or transaction and the fewest steps that reach the uncertain point. Use an authorized sandbox for questions it can answer. Use a live test only if the question depends on real-world behavior and permission covers that test.
3. Bound the test: environment, audience, inputs, permitted actions, spending if relevant, and cleanup. Prefer test data and a reversible route. Get missing approval before actual execution.
4. Verify the observed result independently when possible. Name the environment and limitations. Don't move the pass criteria after seeing the result, or infer a broader outcome from a narrow check.

Example: A signed-out download of a non-sensitive test file proves a visitor can download it. It doesn't prove installation, adoption, or payment.
