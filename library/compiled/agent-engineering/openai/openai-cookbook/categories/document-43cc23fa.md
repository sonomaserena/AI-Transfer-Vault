# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Build a per-run spending controller with the Responses API

res-4a48e5119c2d53d36b43 · 1 file · extracted · source excerpt

articles/per\_run\_spending\_controller\_responses\_api.md

An agent using the Responses API may call a model several times to finish one task. Organization and project spending limits cover overall usage, but they cannot tell you whether that task can afford its next request.

## Build a voice agent that follows an SOP

res-3c013df5e4f48091d952 · 1 file · extracted · source excerpt

articles/sop\_to\_voice\_agent\_builder.md

GPT-Live makes it possible to build voice agents that respond with low latency, handle interruptions, and carry on natural conversations. But many applications also need to follow a detailed procedure, SOP, or structured workflow.

## Building workspace agents in ChatGPT to complete repeatable, end-to-end work

res-2997286a7a446ae8d020 · 1 file · extracted · source excerpt

articles/chatgpt-agents-sales-meeting-prep.md

This cookbook shows how to build a ChatGPT workspace agent that prepares sales meeting briefs using your calendar and your team's customer documents.

## Contributing to the Cookbook

res-814a5d1f8532b13c3e7d · 1 file · extracted · source excerpt

CONTRIBUTING.md

The OpenAI Cookbook is a community resource for practical patterns, runnable examples, and guides for building with OpenAI technologies. Contributions that fix an existing example or explain a useful workflow are welcome.

## Feature request

res-148870715557a1312728 · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/feature\_request.md

Description pending.

Review — needs description

## Get help

res-cd3cd83e328129e04ca6 · 1 file · extracted · source excerpt

.github/ISSUE\_TEMPLATE/get-help.md

Feel free to report problems with code examples, suggest new code examples, or ask narrow questions about specific code examples.

## How to handle the raw chain of thought in gpt-oss

res-c4b18738980f010f0b29 · 1 file · extracted · source excerpt

articles/gpt-oss/handle-raw-cot.md

The \[gpt-oss models\](https://openai.com/open-models) provide access to a raw chain of thought (CoT) meant for analysis and safety research by model implementors, but it’s also crucial for the performance of tool calling, as tool calls can be performed as part of the CoT. At the same time, the raw CoT might contain…

## How to run gpt-oss locally with LM Studio

res-ee0f37934e2c65c73a65 · 1 file · extracted · source excerpt

articles/gpt-oss/run-locally-lmstudio.md

Note that this guide is meant for consumer hardware, like running gpt-oss on a PC or Mac. For server applications with dedicated GPUs like NVIDIA's H100s, \[check out our vLLM guide\](https://cookbook.openai.com/articles/gpt-oss/run-vllm).

## How to run gpt-oss locally with Ollama

res-fec737f3e04f8b82bbab · 1 file · extracted · source excerpt

articles/gpt-oss/run-locally-ollama.md

Want to get \[\*\*OpenAI gpt-oss\*\*\](https://openai.com/open-models) running on your own hardware? This guide will walk you through how to use \[Ollama\](https://ollama.ai) to set up \*\*gpt-oss-20b\*\* or \*\*gpt-oss-120b\*\* locally, to chat with it offline, use it through an API, and even connect it to the Agents SDK.

## How to run gpt-oss with Hugging Face Transformers

res-60579b065f3963e39fde · 1 file · extracted · source excerpt

articles/gpt-oss/run-transformers.md

The Transformers library by Hugging Face provides a flexible way to load and run large language models locally or on a server. This guide will walk you through running \[OpenAI gpt-oss-20b\](https://huggingface.co/openai/gpt-oss-20b) or \[OpenAI gpt-oss-120b\](https://huggingface.co/openai/gpt-oss-120b) using…

## How to run gpt-oss with vLLM

res-65fc0f4a56e0238c2c0e · 1 file · extracted · source excerpt

articles/gpt-oss/run-vllm.md

Note that this guide is meant for server applications with dedicated GPUs like NVIDIA’s H100s. For local inference on consumer GPUs, check out our \[Ollama\](https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama) or \[LM Studio\](https://cookbook.openai.com/articles/gpt-oss/run-locally-lmstudio) guides.

## How to work with large language models

res-a6b5a03d57b2f0ad093a · 1 file · extracted · source excerpt

articles/how\_to\_work\_with\_large\_language\_models.md

The magic of large language models is that by being trained to minimize this prediction error over vast quantities of text, the models end up learning concepts useful for these predictions. For example, they learn:

## OpenAI harmony response format

res-6e94b072c976a49e33ff · 1 file · extracted · source excerpt

articles/openai-harmony.md

The \[\`gpt-oss\` models\](https://openai.com/open-models) were trained on the harmony response format for defining conversation structures, generating reasoning output and structuring function calls. If you are not using \`gpt-oss\` directly but through an API or a provider like Ollama, you will not have to be concerned…

## Problem report

res-a7e5921cebb3c25d0715 · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/problem-report.md

Description pending.

Review — needs description

## pull\_request\_template.md

res-b2496e80299b8c3150b1 · 1 file · extracted · source excerpt

.github/pull\_request\_template.md

Briefly describe the changes and the goal of this PR. Make sure the PR title summarizes the changes effectively.

## Related resources from around the web

res-da981eed3c49284d8b6b · 1 file · extracted · source excerpt

articles/related\_resources.md

People are writing great tools and papers for improving outputs from GPT. Here are some cool ones we've seen:

## Repository Guidelines

res-a54ff182c7e8acf56acf · 1 file · described · enrichment

AGENTS.md

Contributor conventions for the Cookbook: notebooks and scripts go under examples/&lt;topic&gt;/, with an isolated virtual environment for dependencies.

## Techniques to improve reliability

res-b0560c3b8dc7c957ffb3 · 1 file · extracted · source excerpt

articles/techniques\_to\_improve\_reliability.md

When GPT-3 fails on a task, what should you do?

## Text comparison examples

res-e4651259774cfa309ff7 · 1 file · extracted · source excerpt

articles/text\_comparison\_examples.md

The \[OpenAI API embeddings endpoint\](https://beta.openai.com/docs/guides/embeddings) can be used to measure relatedness or similarity between pieces of text.

## User guide for gpt-oss-safeguard

res-9afbb30e889bae55d5bc · 1 file · extracted · source excerpt

articles/gpt-oss-safeguard-guide.md

ROOST and OpenAI have prepared a guide that explains how to write policy prompts that maximize \[gpt-oss-safeguard's\](https://github.com/openai/gpt-oss-safeguard) reasoning power, choose the right policy length for deep analysis, and integrate oss-safeguard's reasoning outputs into production Trust &amp; Safety systems.

## Using PLANS.md for multi-hour problem solving

res-42c719056684b76a091e · 1 file · described · enrichment

articles/codex\_exec\_plans.md

Article on ExecPlans: a PLANS.md living design document, referenced from AGENTS.md, that lets Codex carry out long research, design and implementation tasks.

## Verifying gpt-oss implementations

res-a105d382826e38f2258b · 1 file · extracted · source excerpt

articles/gpt-oss/verifying-implementations.md

The \[OpenAI gpt-oss models\](https://openai.com/open-models) are introducing a lot of new concepts to the open-model ecosystem and \[getting them to perform as expected might take some time\](https://x.com/ClementDelangue/status/1953119901649891367). This guide is meant to help developers building inference solutions…

## What makes documentation good

res-5ae57d5e0f910046cf41 · 1 file · extracted · source excerpt

articles/what\_makes\_documentation\_good.md

Documentation puts useful information inside other people’s heads. Follow these tips to write better documentation.

## What’s new with DALL·E-3?

res-6ce8647898312b0e5ccd · 1 file · extracted · source excerpt

articles/what\_is\_new\_with\_dalle\_3.mdx

DALL·E-3 is the latest version of our DALL-E text-to-image generation models. As the current state of the art in text-to-image generation, DALL·E is capable of generating high-quality images across a wide variety of domains. If you're interested in more technical details of how DALL·E-3 was built, you can read more…

