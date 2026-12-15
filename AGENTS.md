# Project Instructions — Daily Brew

## 1. Project Overview

Daily Brew is a fictional Direct-to-Consumer (D2C) coffee brand.

This project consists of two independent components:

- Part A: A reusable, JSON-driven product page with a dynamic promotional offer banner.
- Part B: Brew Buddy, an AI-powered customer support assistant with cost and performance optimizations.

The project is being developed as part of a technical internship selection assignment.

## 2. Technology Stack

### Part A
- HTML
- CSS
- JavaScript
- JSON

### Part B
- Python
- JSON-based knowledge base
- LLM APIs
- Python-based retrieval and caching
- Python-based evaluation

Prefer simple, maintainable implementations.

Do not introduce frameworks or libraries unless they provide a clear benefit.

## 3. Development Approach

Work incrementally.

- Implement only the specific feature requested.
- Do not attempt to build the entire project in one task.
- Explain the purpose of a change before implementing it.
- Explain important functions and technical decisions.
- Wait for testing and approval before moving to the next feature.
- Preserve existing working functionality.

## 4. Coding Guidelines

- Write readable and modular code.
- Use meaningful variable and function names.
- Add comments where they improve understanding.
- Handle errors appropriately.
- Avoid unnecessary abstractions.
- Avoid duplicating code.
- Keep frontend product information separate from presentation.
- Keep API credentials outside source code.
- Use environment variables for secrets.

## 5. AI Integration Guidelines

- Keep model-provider integration separate from chatbot business logic.
- Make it possible to switch between supported cloud model providers.
- Record actual token usage whenever the provider exposes it.
- Clearly distinguish actual usage from estimated token counts.
- Never invent token usage, latency or cost measurements.
- Do not expose API keys in logs or GitHub.

## 6. Part B Requirements

The chatbot must:

- Load information from the knowledge base.
- Retrieve relevant entries instead of sending the entire knowledge base.
- Handle suitable order-related questions without calling an LLM.
- Cache previously generated answers.
- Record response latency and token usage.
- Support baseline versus improved implementation comparisons.
- Follow the knowledge-base restrictions and avoid unsupported claims.
- Never provide medical advice.

Preserve the original baseline implementation separately from the improved implementation.

## 7. Part A Requirements

The product page must:

- Load product information from JSON files.
- Use the same template for multiple products.
- Support at least two products.
- Load promotional offers from a configuration file.
- Display offers only within their configured validity dates.
- Work properly at 375px mobile width.

Do not hardcode product-specific information into the HTML template.

## 8. Testing and Verification

- Test every feature after implementation.
- Do not assume generated code is correct.
- Report errors honestly.
- Do not claim a feature works without testing it.
- Do not modify evaluation results to improve reported performance.

## 9. Scope Restrictions

Unless explicitly requested, do not introduce any libraries, frameworks or technologies.

## 10. Communication

For every implementation task:

1. Explain what will be created.
2. Explain why it is needed.
3. Identify the files that will be modified.
4. Implement only the requested task.
5. Explain the important code.
6. Provide commands to test it.
7. Report the results and any limitations.

The developer is learning the implementation and must understand the code.

Do not prioritize complexity over clarity.