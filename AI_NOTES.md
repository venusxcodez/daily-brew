# AI Notes

## 1. Three instances where AI made mistakes

### Instance 1
- What AI suggested: For Retrieval, Keyword-based Search returning top 3 relevant entries was suggested.
- Why it was incorrect or suboptimal: The Threshold for an entry to be relevant was quite high, also it was excluding some generic words for query matching.
- How I identified the issue: Some answers returned by the model were not correct.
- How I corrected it: On debugging, I found that the KB-entries were getting filtered out due to strict restrictions and incorrect matching, so I added some common word variations, reduced threshold for relevance, and increased the number of entries to consider for retrieval.

## 2. An independent decision

- What AI suggested: The AI suggested me to try locally hosted models along with cloud based API's for better training.
- What I decided instead: I decided to go with cloud based API's only.
- Why I made that decision: Because I have made a project previously in which I downloaded a model and ran it locally on my device, the model's performance was slow and it also consumed a lot of resources. Besides the costs of deploying a model locally is also very high.
- Result: I found out that the cloud based Gemini API used by me here gives accurate results and works well for my usecase.It is also cost-effective.