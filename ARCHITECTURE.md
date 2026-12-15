# Daily Brew — Project Architecture

## 1. Project Overview

Daily Brew is a prototype application for a fictional D2C coffee company.

The project contains two independent components.

### Part A: Product Page

A reusable product page that displays product information dynamically using JSON files.

It also includes a promotional banner controlled by a configuration file and offer validity dates.

### Part B: Brew Buddy

An AI-powered customer support assistant that answers customer questions using a company knowledge base.

The improved implementation aims to reduce unnecessary LLM usage, input tokens, response latency and API costs.

---

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Product data | JSON |
| Backend | Python |
| Knowledge base | JSON |
| AI integration | Cloud LLM APIs |
| Retrieval | Python keyword-based search |
| Caching | Python in-memory dictionary |
| Evaluation | Python |
| Version control | Git and GitHub |

Cloud model providers will be evaluated before selecting the primary model.

Potential candidates include Google Gemini, GroqCloud and Hugging Face Inference Providers.

The application should not depend on locally downloaded models.

---

## 3. Part A Architecture

### Product Page

The frontend consists of:

- HTML for page structure.
- CSS for styling and responsiveness.
- JavaScript for loading and displaying product information.

Product information is stored separately in JSON files.

Proposed data files:

- products/classic.json
- products/hazelnut.json

Both products will use the same product page template.

### Offer Banner

Promotional information is stored in:

config/offer-config.json

The configuration includes:

- Offer title.
- Discount information.
- Coupon code.
- Start date.
- End date.

JavaScript checks the current date and determines whether the banner should be displayed.

The banner must automatically remain hidden outside the configured validity period.

---

## 4. Part B Architecture

### Knowledge Base

The knowledge base stores Daily Brew's business information.

It will contain approximately 15–20 entries covering:

- Brewing.
- Storage.
- Caffeine.
- Products.
- Health and safety.
- Orders.
- Delivery.
- Offers.
- Payments and returns.

Each entry will contain an ID, topic and information text.

### Baseline Implementation

The baseline represents the original inefficient chatbot.

Its workflow:

1. Load the entire knowledge base.
2. Construct the system prompt.
3. Send the complete knowledge base and customer question to the LLM.
4. Receive the generated answer.
5. Record token usage and latency.

The baseline must remain unchanged as the reference implementation, apart from the necessary API integration.

### Improved Implementation

The improved chatbot introduces three optimizations.

#### A. Retrieval

Instead of sending the entire knowledge base, the application identifies the 2–3 most relevant entries.

Initial implementation: Keyword-based retrieval.

#### B. Skip LLM

Suitable order-status questions are detected and handled using predefined responses.

These requests should not trigger an LLM API call.

#### C. Caching

Previously generated answers are stored in an in-memory cache.

Repeated equivalent questions can reuse existing answers without another API request.

---

## 5. Improved Chatbot Workflow

1. Receive customer question.
2. Check whether the question is an order-related query that can be handled with a predefined response.
3. If applicable, return the predefined response without calling the LLM.
4. Otherwise, check the answer cache.
5. If a suitable cached answer exists, return it.
6. If no cached answer exists, retrieve relevant knowledge-base entries.
7. Construct the prompt using the retrieved information.
8. Send the request to the selected LLM provider.
9. Receive and record the answer and available usage information.
10. Save the answer in the cache.
11. Return the response.

---

## 6. Model Provider Integration

The application should separate model-provider communication from chatbot logic.

A common interface will be used to support different cloud providers.

The provider integration should return:

- Generated answer.
- Input token usage.
- Output token usage.
- Response latency.
- Provider/model identification.

Provider-specific differences in token reporting must be handled explicitly.

---

## 7. Evaluation

Both baseline and improved implementations will be tested using the same 15 questions.

Measurements:

- Average input tokens.
- Average output tokens.
- Estimated cost per 1,000 questions.
- Average latency.
- Number of good answers.

Additional measurements:

- Number of LLM calls.
- Cache hits.
- Questions handled without an LLM.

Answer quality will be evaluated manually against expected answers.

Cost calculations will use the actual pricing of the selected model and recorded token usage.

---

## 8. Security

- API keys must be stored in environment variables.
- Actual credentials must never be committed to GitHub.
- The repository will contain an .env.example file.
- Secrets must not appear in AI logs or application output.

---

## 9. Deployment

The assignment will be delivered as a locally runnable prototype.

Live deployment is not required.

The README must explain how to install dependencies, configure the environment and run both components.