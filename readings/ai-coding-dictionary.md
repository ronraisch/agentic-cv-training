<!-- reading-navigation -->
[← Previous · GitLab CI/CD for a FastAPI vision service](ci-deployment.md) · [Contents](README.md) · [Next · Matt Pocock’s skills for coding agents →](matt-pocock-skills.md)
<!-- /reading-navigation -->

# AI Coding Dictionary

Matt Pocock’s dictionary gives you a shared vocabulary for working with coding agents. Read the required terms before moving on to the skills. The explanations below are written for this course and work offline. Each term links to Matt Pocock’s original entry for further reading.

## Does the model know what is in your repository?

Ask “What image size does this project use?” In this example the model first sees your question and the project instructions. The harness can run a file tool on its behalf.

![The harness passes a file result into the next model call](visuals/context-loop.svg)

Cover the right box. Could you justify the answer 224 yet? The request to read a file tells you what the model wanted. The returned line tells you what the file contains. To check what reaches the network, follow the value through preprocessing and inspect one input tensor. A runtime override could change it.

## Section 1 — The Model

- **Harness.** The program around the model that manages turns, supplies tools, loads project instructions and runs tool calls. OMP is the harness in this course. The model proposes a file edit through a tool and the harness applies it. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#harness)

## Section 2 — Sessions, Context Windows & Turns

- **Context.** The information a model receives on the current call. It can include system instructions, your request, file excerpts and one or more tool results. A file sitting in the repository enters context only when its text is supplied. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#context)
- **Context window.** The amount of information the model can process at a time, measured in tokens. A long tool log can consume much of that space. The exact budgeting of input and generated output depends on the model and harness. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#context-window)
- **System prompt.** Instructions provided to the model by its environment about behavior, roles and constraints. For example, a harness can use one to tell an agent to ask before actions that need approval. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#system-prompt)

## Section 3 — Tools & Environment

- **Tool.** A named operation a harness can offer the model, such as opening a file or running a test. The model requests the operation and the harness decides whether and how it runs. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#tool)
- **MCP.** Model Context Protocol, a standard interface between a client and a server for exposing capabilities such as tools and resources. For example, an approved server could expose a read-only dataset catalog through a callable lookup. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#mcp)

## Section 4 — Failure Modes

- **Parametric knowledge.** Patterns learned during training and stored in a model's weights. A model may remember the usual meaning of a Python function from training. That memory does not establish what your installed version does. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#parametric-knowledge)
- **Contextual knowledge.** Information supplied on the current call. A test result from your checkout or the installed package's docstring can give the model evidence about this project and version. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#contextual-knowledge)
- **Attention degradation.** The model uses relevant context less reliably when the input is long, noisy or repetitive. A practical sign is that it ignores a requirement it used correctly earlier, even though the requirement still appears in the conversation. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#attention-degradation)
- **Smart zone.** The practical range in which the agent consistently uses the context that matters for the task. It varies with the model and work. Keep the agreed spec short and check whether the agent can name the constraints before it edits. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#smart-zone)

## Section 5 — Handoffs

- **Handoff.** Passing work to another person, agent or session with enough state to continue. Include the goal, decisions, paths, verified results and the next unresolved step. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#handoff)
- **Autocompact.** Compaction initiated automatically by the harness as context fills. Keep important decisions in a file and have the agent reopen it after a compaction. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#autocompact)

## Section 6 — Memory and Steering

- **Memory system.** A way to save selected facts or decisions outside a conversation and load them into future sessions. Recheck old notes when the repository changes. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#memory-system)
- **AGENTS.md.** A repository file that provides instructions to coding agents when the harness supports it. Put shared repo rules here and verify which file the harness actually loaded. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#agentsmd)
- **Progressive disclosure.** Give the agent the short instructions it needs now and point to deeper material it can open if relevant. A root guide can link to the data contract instead of repeating it in every task. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#progressive-disclosure)
- **Context pointer.** A reference that tells the agent where to find information and when to consult it, such as a path to the schema guide beside an instruction about changing saved labels. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#context-pointer)
- **Skill.** A reusable instruction file for a specific task, such as turning a design into tickets. Tool access and approval are still controlled by the harness. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#skill)
- **Subagent.** A delegated worker that receives a scoped task, often with its own context. Give it the precise question and ask for evidence you can verify. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#subagent)
- **Home Repo.** A personal repository an agent can use as a durable workspace for notes or reusable instructions. A team repository still holds the team decisions it owns. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#home-repo)

<details>
<summary>Optional dictionary entries</summary>

### Section 1 — The Model

- **AI.** A broad term for software that performs tasks such as recognizing an object or generating text. A code assistant is one example. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#ai)
- **Model.** A learned function that maps inputs to outputs. A language model predicts which token could come next given the tokens it receives. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#model)
- **Parameters.** Numbers learned during training that control the model's behavior. Changing prompt text does not directly edit those numbers. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#parameters)
- **Training.** Using data and an objective to adjust model parameters. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#training)
- **Inference.** Running a trained model on an input to get a prediction or generate a response. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#inference)
- **Effort.** A setting some systems use to allocate more or less compute for a response. Higher effort can increase latency and cost. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#effort)
- **Token.** A chunk of text the model processes as one unit. A word, part of a word, or punctuation may be a token. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#token)
- **Next-token prediction.** Estimating which token follows the current sequence. Repeating prediction and selection produces a longer answer. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#next-token-prediction)
- **Non-determinism.** The same request can yield different outputs because of sampling and sometimes because of backend execution. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#non-determinism)
- **Model provider.** The service that hosts the model and responds to API calls. A local model server can fill the same role. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#model-provider)
- **Model provider request.** One call from the harness to the model service. Answering one chat message can take several calls when the model uses tools. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#model-provider-request)
- **Input tokens.** The tokenized text or other supported inputs that the harness supplies on a model call, including any instructions and tool results it includes. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#input-tokens)
- **Output tokens.** Tokens produced by the model on a call, such as text or a tool call. Provider accounting for reasoning may vary. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#output-tokens)
- **Prefix cache.** A way for a provider to reuse computation for the unchanged beginning of successive inputs. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#prefix-cache)
- **Cache tokens.** Tokens in a reusable input prefix that a provider may count or price separately. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#cache-tokens)

### Section 2 — Sessions, Context Windows & Turns

- **Stateless.** A model call has only the information supplied to it for that call. The harness can resend earlier turns to provide continuity. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#stateless)
- **Stateful.** A service or workflow keeps information that later calls can retrieve. A harness can store chat history while individual model calls stay stateless. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#stateful)
- **Agent.** A system that uses a model to choose actions, reads their results and repeats until it reaches a stopping point. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#agent)
- **Session.** A span of work that shares a conversation or saved state. Starting a new session typically changes which past turns are immediately available. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#session)
- **Turn.** One exchange prompted by a user message. An agent may use several tools before it replies. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#turn)

### Section 3 — Tools & Environment

- **Environment.** The files, processes, services and capabilities an agent can see or use through its harness. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#environment)
- **Filesystem.** The directory and file interface through which an agent can read or save work, subject to permissions. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#filesystem)
- **Tool call.** A request to execute a tool with supplied inputs, such as a file path. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#tool-call)
- **Tool result.** The output or error returned by a tool. The harness can pass that result back into the model's context. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#tool-result)
- **Permission request.** A prompt to authorize a bounded action that needs approval. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#permission-request)
- **Permission mode.** A setting that controls when the harness asks permission and which actions it allows. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#permission-mode)
- **Agent mode.** A harness preset that changes what the agent is expected or allowed to do, such as answering questions or editing files. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#agent-mode)
- **Sandbox.** An execution environment that limits access to files, network destinations or other system resources. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#sandbox)

### Section 4 — Failure Modes

- **Sycophancy.** A tendency to agree with the user even when the evidence points elsewhere. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#sycophancy)
- **Hallucination.** A plausible output that asserts something unsupported or false, such as inventing the name of a function. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#hallucination)
- **Knowledge cutoff.** An approximate boundary after which facts are less likely to have been present in the model's training data. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#knowledge-cutoff)
- **Attention relationship.** How the information at one position informs another during processing. A model can draw on different parts of an input to answer a question. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#attention-relationship)
- **Attention budget.** An informal way to discuss how reliably a model can use relevant information amid competing context. It differs from a literal token limit. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#attention-budget)

### Section 5 — Handoffs

- **Clearing.** Starting from an empty conversation so old turns stop consuming attention or influencing the current task. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#clearing)
- **Primary source.** The artifact closest to the fact being checked. The actual test output is stronger evidence of a run than a summary saying it passed. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#primary-source)
- **Secondary source.** An account derived from an original artifact, such as a recap of the test output. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#secondary-source)
- **Handoff artifact.** A saved record that carries a handoff across sessions. It should point to the actual files and checks that support its claims. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#handoff-artifact)
- **Spec.** An agreed description of behavior, constraints and acceptance checks for work to be built. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#spec)
- **Ticket.** A bounded unit of work that can be implemented and checked. It can link back to the spec and list dependencies. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#ticket)
- **Compaction.** Replacing some of the conversation history with a shorter representation to regain room in context. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#compaction)

### Section 7 — Patterns of Work

- **Human-in-the-loop.** A person reviews a decision or output at a designated point before the work proceeds. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#human-in-the-loop)
- **AFK.** Away from keyboard. An AFK task is scoped so an agent can make progress without immediate replies. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#afk)
- **Automated check.** A repeatable programmatic check such as a test that verifies a saved label survives a reload. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#automated-check)
- **Automated review.** A tool-assisted examination that raises possible defects or mismatches for verification. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#automated-review)
- **Human review.** A person examines the proposed change and its evidence before accepting it. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#human-review)
- **Vibe coding.** An informal term for producing working-looking software by prompting and trying outputs with limited inspection of the code. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#vibe-coding)
- **Design concept.** A named idea that helps reason about a software design or describe a trade-off. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#design-concept)
- **Grilling.** A structured interview that resolves an ambiguous decision by asking one focused question at a time. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#grilling)
- **Prototyping.** Building a small experiment to answer a specific design question before committing to the full design. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#prototyping)
- **DX.** Developer experience. How easy it is for people to understand, change and verify work in a system. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#dx)
- **AX.** Agent experience. How easily a coding agent can find instructions, inspect the relevant files and run meaningful checks. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#ax)
- **Software factory.** An arrangement of software development processes in which agents can take a substantial share of implementation and verification. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#software-factory)
- **Dark factory.** A metaphor for an automated software process that runs with little direct human intervention during execution. [Original entry](https://github.com/mattpocock/dictionary-of-ai-coding/blob/8a56b8ae80dd184f83a958e898516bff52653633/README.md#dark-factory)

</details>

<!-- reading-navigation -->
[← Previous · GitLab CI/CD for a FastAPI vision service](ci-deployment.md) · [Contents](README.md) · [Next · Matt Pocock’s skills for coding agents →](matt-pocock-skills.md)
<!-- /reading-navigation -->
