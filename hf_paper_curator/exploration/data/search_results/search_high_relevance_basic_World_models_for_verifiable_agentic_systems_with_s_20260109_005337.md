# ⭐ Paper Search Results - High Relevance (9-10)

**Search Query:** World models for verifiable agentic systems with state space reasoning and planning, including model-based reinforcement learning agents that use world models to verify and predict action outcomes

**Search Date:** 2026-01-08

**Months Searched:** 6 months back

**Papers in this report:** 163

*These papers directly address your query and are highly relevant.*

---

## Paper 1: Let It Flow: Agentic Crafting on Rock and Roll, Building the ROME Model within an Open Agentic Learning Ecosystem

**Relevance Score:** 9/10

**Paper ID:** 2512.24873

**Authors:** Weixun Wang, XiaoXiao Xu, Wanhe An, Fangwen Dai, Wei Gao (and 83 more)

**Institutions:** alibaba-inc

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.24873)
- [arXiv](https://arxiv.org/abs/2512.24873)
- [GitHub](https://github.com/alibaba/ROLL) (⭐ 2594 stars)

**Abstract:**

Agentic crafting requires LLMs to operate in real-world environments over multiple turns by taking actions, observing outcomes, and iteratively refining artifacts. Despite its importance, the open-source community lacks a principled, end-to-end ecosystem to streamline agent development. We introduce the Agentic Learning Ecosystem (ALE), a foundational infrastructure that optimizes the production pipeline for agent LLMs. ALE consists of three components: ROLL, a post-training framework for weight optimization; ROCK, a sandbox environment manager for trajectory generation; and iFlow CLI, an agent framework for efficient context engineering. We release ROME (ROME is Obviously an Agentic Model), an open-source agent grounded by ALE and trained on over one million trajectories. Our approach includes data composition protocols for synthesizing complex behaviors and a novel policy optimization algorithm, Interaction-based Policy Alignment (IPA), which assigns credit over semantic interaction chunks rather than individual tokens to improve long-horizon training stability. Empirically, we evaluate ROME within a structured setting and introduce Terminal Bench Pro, a benchmark with improved scale and contamination control. ROME demonstrates strong performance across benchmarks like SWE-bench Verified and Terminal Bench, proving the effectiveness of the ALE infrastructure.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces the Agentic Learning Ecosystem (ALE) and the ROME model, which are designed for agentic crafting in real-world environments. The focus on iterative refinement of actions and outcomes, as well as the novel policy optimization algorithm (IPA), aligns directly with the query's emphasis on verifying and predicting action outcomes using world models. The structured benchmarks and trajectory generation protocols provide practical tools for evaluating and improving agentic systems. This paper is highly relevant as it addresses key aspects of the query, including reasoning, planning, and verification within agentic systems.

**Key Connections to Your Query:**
- Iterative refinement of actions and outcomes
- Interaction-based Policy Alignment (IPA) for long-horizon training
- Trajectory generation protocols for complex behaviors

**Potential Value:**

The researcher can use the ALE infrastructure and ROME model as a foundation for developing and evaluating world models in verifiable agentic systems. The benchmarks and policy optimization methods offer practical tools for advancing the field.

---

## Paper 2: AI Meets Brain: Memory Systems from Cognitive Neuroscience to Autonomous Agents

**Relevance Score:** 9/10

**Paper ID:** 2512.23343

**Authors:** Jiafeng Liang, Hao Li, Chang Li, Jiaqi Zhou, Shixin Jiang (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23343)
- [arXiv](https://arxiv.org/abs/2512.23343)
- [GitHub](https://github.com/AgentMemory/Huaman-Agent-Memory) (⭐ 54 stars)

**Abstract:**

Memory serves as the pivotal nexus bridging past and future, providing both humans and AI systems with invaluable concepts and experience to navigate complex tasks. Recent research on autonomous agents has increasingly focused on designing efficient memory workflows by drawing on cognitive neuroscience. However, constrained by interdisciplinary barriers, existing works struggle to assimilate the essence of human memory mechanisms. To bridge this gap, we systematically synthesizes interdisciplinary knowledge of memory, connecting insights from cognitive neuroscience with LLM-driven agents. Specifically, we first elucidate the definition and function of memory along a progressive trajectory from cognitive neuroscience through LLMs to agents. We then provide a comparative analysis of memory taxonomy, storage mechanisms, and the complete management lifecycle from both biological and artificial perspectives. Subsequently, we review the mainstream benchmarks for evaluating agent memory. Additionally, we explore memory security from dual perspectives of attack and defense. Finally, we envision future research directions, with a focus on multimodal memory systems and skill acquisition.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it bridges cognitive neuroscience and autonomous agents, focusing on memory systems and their role in task navigation. The discussion of memory taxonomy, storage mechanisms, and management lifecycle directly aligns with the user's query on world models and state space reasoning. The exploration of multimodal memory systems and skill acquisition provides critical insights for designing verifiable agentic systems capable of reasoning and planning.

**Key Connections to Your Query:**
- Integration of cognitive neuroscience principles into agent memory systems
- Comparative analysis of biological and artificial memory mechanisms
- Focus on multimodal memory systems and skill acquisition

**Potential Value:**

The researcher can gain a deeper understanding of memory systems and their application in autonomous agents, which is crucial for developing world models that verify and predict action outcomes. This paper also offers a framework for interdisciplinary approaches to agent design.

---

## Paper 3: Project Ariadne: A Structural Causal Framework for Auditing Faithfulness in LLM Agents

**Relevance Score:** 9/10

**Paper ID:** 2601.02314

**Authors:** Sourena Khanzadeh

**Institutions:** Toronto Metropolitan University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.02314)
- [arXiv](https://arxiv.org/abs/2601.02314)
- [GitHub](https://github.com/skhanzad/AridadneXAI) (⭐ 2 stars)

**Abstract:**

As Large Language Model (LLM) agents are increasingly tasked with high-stakes autonomous decision-making, the transparency of their reasoning processes has become a critical safety concern. While Chain-of-Thought (CoT) prompting allows agents to generate human-readable reasoning traces, it remains unclear whether these traces are faithful generative drivers of the model's output or merely post-hoc rationalizations. We introduce Project Ariadne, a novel XAI framework that utilizes Structural Causal Models (SCMs) and counterfactual logic to audit the causal integrity of agentic reasoning. Unlike existing interpretability methods that rely on surface-level textual similarity, Project Ariadne performs hard interventions (do-calculus) on intermediate reasoning nodes -- systematically inverting logic, negating premises, and reversing factual claims -- to measure the Causal Sensitivity (φ) of the terminal answer. Our empirical evaluation of state-of-the-art models reveals a persistent Faithfulness Gap. We define and detect a widespread failure mode termed Causal Decoupling, where agents exhibit a violation density (ρ) of up to 0.77 in factual and scientific domains. In these instances, agents arrive at identical conclusions despite contradictory internal logic, proving that their reasoning traces function as "Reasoning Theater" while decision-making is governed by latent parametric priors. Our findings suggest that current agentic architectures are inherently prone to unfaithful explanation, and we propose the Ariadne Score as a new benchmark for aligning stated logic with model action.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Project Ariadne, a framework for auditing the faithfulness of reasoning in Large Language Model (LLM) agents using Structural Causal Models (SCMs) and counterfactual logic. It directly addresses the transparency and verification of agentic systems, which is central to the query. The use of causal sensitivity and interventions aligns with the need for verifying action outcomes in world models. Additionally, the identification of failure modes like 'Causal Decoupling' provides critical insights into the limitations of current agent architectures, which could inform the design of verifiable systems with state-space reasoning.

**Key Connections to Your Query:**
- Verification of agentic reasoning
- Structural Causal Models for auditing
- Counterfactual logic for reasoning trace analysis

**Potential Value:**

The researcher can gain valuable insights into auditing agentic systems, detecting unfaithful reasoning, and applying causal frameworks to verify decision-making processes in world models.

---

## Paper 4: CogFlow: Bridging Perception and Reasoning through Knowledge Internalization for Visual Mathematical Problem Solving

**Relevance Score:** 9/10

**Paper ID:** 2601.01874

**Authors:** Shuhang Chen, Yunqiu Xu, Junjie Xie, Aojun Lu, Tao Feng (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.01874)
- [arXiv](https://arxiv.org/abs/2601.01874)

**Abstract:**

Despite significant progress, multimodal large language models continue to struggle with visual mathematical problem solving. Some recent works recognize that visual perception is a bottleneck in visual mathematical reasoning, but their solutions are limited to improving the extraction and interpretation of visual inputs. Notably, they all ignore the key issue of whether the extracted visual cues are faithfully integrated and properly utilized in subsequent reasoning. Motivated by this, we present CogFlow, a novel cognitive-inspired three-stage framework that incorporates a knowledge internalization stage, explicitly simulating the hierarchical flow of human reasoning: perceptionRightarrowinternalizationRightarrowreasoning. Inline with this hierarchical flow, we holistically enhance all its stages. We devise Synergistic Visual Rewards to boost perception capabilities in parametric and semantic spaces, jointly improving visual information extraction from symbols and diagrams. To guarantee faithful integration of extracted visual cues into subsequent reasoning, we introduce a Knowledge Internalization Reward model in the internalization stage, bridging perception and reasoning. Moreover, we design a Visual-Gated Policy Optimization algorithm to further enforce the reasoning is grounded with the visual knowledge, preventing models seeking shortcuts that appear coherent but are visually ungrounded reasoning chains. Moreover, we contribute a new dataset MathCog for model training, which contains samples with over 120K high-quality perception-reasoning aligned annotations. Comprehensive experiments and analysis on commonly used visual mathematical reasoning benchmarks validate the superiority of the proposed CogFlow.

### 🎯 Relevance Analysis

**Reasoning:**

CogFlow directly addresses reasoning and planning by bridging perception and reasoning through a hierarchical framework. Its focus on visual mathematical problem solving and the integration of visual cues into reasoning aligns closely with the query's emphasis on verifiable agentic systems and state space reasoning. The Knowledge Internalization Reward model and Visual-Gated Policy Optimization algorithm are highly relevant for ensuring reasoning is grounded and verifiable. These methods could inspire new approaches for world models in reinforcement learning agents to verify and predict action outcomes in complex environments.

**Key Connections to Your Query:**
- Hierarchical framework for reasoning
- Knowledge Internalization Reward model for grounding reasoning
- Visual-Gated Policy Optimization for verifiable reasoning chains

**Potential Value:**

The researcher can learn from the hierarchical reasoning framework and reward-based grounding mechanisms, which are directly applicable to designing world models for agentic systems.

---

## Paper 5: Digital Twin AI: Opportunities and Challenges from Large Language Models to World Models

**Relevance Score:** 9/10

**Paper ID:** 2601.01321

**Authors:** Rong Zhou, Dongping Chen, Zihan Jia, Yao Su, Yixin Liu (and 22 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.01321)
- [arXiv](https://arxiv.org/abs/2601.01321)
- [GitHub](https://github.com/rongzhou7/Awesome-Digital-Twin-AI/tree/main) (⭐ 2 stars)

**Abstract:**

Digital twins, as precise digital representations of physical systems, have evolved from passive simulation tools into intelligent and autonomous entities through the integration of artificial intelligence technologies. This paper presents a unified four-stage framework that systematically characterizes AI integration across the digital twin lifecycle, spanning modeling, mirroring, intervention, and autonomous management. By synthesizing existing technologies and practices, we distill a unified four-stage framework that systematically characterizes how AI methodologies are embedded across the digital twin lifecycle: (1) modeling the physical twin through physics-based and physics-informed AI approaches, (2) mirroring the physical system into a digital twin with real-time synchronization, (3) intervening in the physical twin through predictive modeling, anomaly detection, and optimization strategies, and (4) achieving autonomous management through large language models, foundation models, and intelligent agents. We analyze the synergy between physics-based modeling and data-driven learning, highlighting the shift from traditional numerical solvers to physics-informed and foundation models for physical systems. Furthermore, we examine how generative AI technologies, including large language models and generative world models, transform digital twins into proactive and self-improving cognitive systems capable of reasoning, communication, and creative scenario generation. Through a cross-domain review spanning eleven application domains, including healthcare, aerospace, smart manufacturing, robotics, and smart cities, we identify common challenges related to scalability, explainability, and trustworthiness, and outline directions for responsible AI-driven digital twin systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the integration of AI technologies, including generative world models, into digital twins for reasoning, planning, and autonomous management. It provides a unified framework for embedding AI methodologies across modeling, mirroring, intervention, and autonomous management stages, which aligns closely with the query's focus on world models for verifiable agentic systems. The discussion on physics-informed AI, generative world models, and reasoning capabilities offers critical insights into state space reasoning and predictive modeling for action outcomes.

**Key Connections to Your Query:**
- Generative world models for reasoning and planning
- Physics-informed AI for predictive modeling
- Framework for autonomous management using intelligent agents

**Potential Value:**

The researcher can gain valuable insights into integrating generative world models and physics-informed AI into agentic systems, as well as frameworks for reasoning, planning, and verification in complex environments.

---

## Paper 6: Evolving Programmatic Skill Networks

**Relevance Score:** 9/10

**Paper ID:** 2601.03509

**Authors:** Haochen Shi, Xingdi Yuan, Bang Liu

**Institutions:** Université de Montréal

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.03509)
- [arXiv](https://arxiv.org/abs/2601.03509)

**Abstract:**

We study continual skill acquisition in open-ended embodied environments where an agent must construct, refine, and reuse an expanding library of executable skills. We introduce the Programmatic Skill Network (PSN), a framework in which skills are executable symbolic programs forming a compositional network that evolves through experience. PSN defines three core mechanisms instantiated via large language models: (1)REFLECT for structured fault localization over skill compositions, (2) progressive optimization with maturity-aware update gating that stabilizes reliable skills while maintaining plasticity for uncertain ones, and (3) canonical structural refactoring under rollback validation that maintains network compactness. We further show that PSN's learning dynamics exhibit structural parallels to neural network training. Experiments on MineDojo and Crafter demonstrate robust skill reuse, rapid adaptation, and strong generalization across open-ended task distributions.\footnote{We plan to open-source the code.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses continual skill acquisition, compositional reasoning, and planning in open-ended environments. The Programmatic Skill Network (PSN) framework aligns closely with the concept of world models for verifiable agentic systems, as it involves constructing and refining symbolic representations of skills that can be reused and adapted. The mechanisms for structured fault localization, progressive optimization, and structural refactoring provide valuable insights into designing agents capable of reasoning and planning in complex state spaces.

**Key Connections to Your Query:**
- Symbolic representations for skill acquisition and reuse
- Structured fault localization and optimization for reliable planning
- Generalization across open-ended task distributions

**Potential Value:**

The researcher can leverage the PSN framework to develop world models that support verifiable reasoning and planning, particularly in dynamic and open-ended environments.

---

## Paper 7: Agentic Rubrics as Contextual Verifiers for SWE Agents

**Relevance Score:** 9/10

**Paper ID:** 2601.04171

**Authors:** Mohit Raghavendra, Anisha Gunjal, Bing Liu, Yunzhong He

**Institutions:** Scale AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.04171)
- [arXiv](https://arxiv.org/abs/2601.04171)

**Abstract:**

Verification is critical for improving agents: it provides the reward signal for Reinforcement Learning and enables inference-time gains through Test-Time Scaling (TTS). Despite its importance, verification in software engineering (SWE) agent settings often relies on code execution, which can be difficult to scale due to environment setup overhead. Scalable alternatives such as patch classifiers and heuristic methods exist, but they are less grounded in codebase context and harder to interpret. To this end, we explore Agentic Rubrics: an expert agent interacts with the repository to create a context-grounded rubric checklist, and candidate patches are then scored against it without requiring test execution. On SWE-Bench Verified under parallel TTS evaluation, Agentic Rubrics achieve a score of 54.2% on Qwen3-Coder-30B-A3B and 40.6% on Qwen3-32B, with at least a +3.5 percentage-point gain over the strongest baseline in our comparison set. We further analyze rubric behavior, showing that rubric scores are consistent with ground-truth tests while also flagging issues that tests do not capture. Our ablations show that agentic context gathering is essential for producing codebase-specific, unambiguous criteria. Together, these results suggest that Agentic Rubrics provide an efficient, scalable, and granular verification signal for SWE agents.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly explores verification mechanisms for agentic systems, specifically in the context of software engineering agents. The concept of Agentic Rubrics, which provides a scalable and granular verification signal, aligns closely with the query's focus on verifiable agentic systems. The methods for creating context-grounded rubrics and scoring candidate actions without requiring test execution could be adapted for verifying and predicting action outcomes in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Verification mechanisms for agentic systems
- Context-grounded rubrics
- Scalable and granular verification

**Potential Value:**

The researcher can gain valuable insights into scalable verification methods and explore how Agentic Rubrics can be adapted for verifying action outcomes in world models for reinforcement learning agents.

---

## Paper 8: Agentic Policy Optimization via Instruction-Policy Co-Evolution

**Relevance Score:** 9/10

**Paper ID:** 2512.01945

**Authors:** Han Zhou, Xingchen Wan, Ivan Vulić, Anna Korhonen

**Institutions:** University of Cambridge

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.01945)
- [arXiv](https://arxiv.org/abs/2512.01945)
- [GitHub](https://github.com/cambridgeltl/inspo) (⭐ 7 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) has advanced the reasoning capability of large language models (LLMs), enabling autonomous agents that can conduct effective multi-turn and tool-integrated reasoning. While instructions serve as the primary protocol for defining agents, RLVR typically relies on static and manually designed instructions. However, those instructions may be suboptimal for the base model, and the optimal instruction may change as the agent's policy improves and explores the interaction with the environment. To bridge the gap, we introduce INSPO, a novel Instruction-Policy co-evolution framework that integrates instruction optimization as a dynamic component of the reinforcement learning (RL) loop. INSPO maintains a dynamic population of instruction candidates that are sampled with questions, where reward signals in RL loops are automatically attributed to each instruction, and low performers are periodically pruned. New instructions are generated and verified through an on-policy reflection mechanism, where an LLM-based optimizer analyzes past experience from a replay buffer and evolves more effective strategies given the current policy. We conduct extensive experiments on multi-turn retrieval and reasoning tasks, demonstrating that INSPO substantially outperforms strong baselines relying on static instructions. INSPO discovers innovative instructions that guide the agent toward more strategic reasoning paths, achieving substantial performance gains with only a marginal increase in computational overhead.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces INSPO, a framework for instruction-policy co-evolution in reinforcement learning, which aligns closely with the user's query on model-based reinforcement learning agents and verifiable reasoning systems. The dynamic optimization of instructions and policies, combined with the use of reward signals and on-policy reflection mechanisms, directly addresses the need for systems that verify and predict action outcomes. The focus on evolving strategies and improving reasoning paths is highly relevant to designing agentic systems with state space reasoning and planning capabilities.

**Key Connections to Your Query:**
- Instruction-policy co-evolution framework for reinforcement learning
- Use of reward signals and reflection mechanisms for strategy optimization

**Potential Value:**

The researcher can directly apply the instruction-policy co-evolution framework to develop verifiable agentic systems, leveraging dynamic optimization techniques to enhance reasoning and planning capabilities.

---

## Paper 9: GoRL: An Algorithm-Agnostic Framework for Online Reinforcement Learning with Generative Policies

**Relevance Score:** 9/10

**Paper ID:** 2512.02581

**Authors:** Chubin Zhang, Zhenglin Wan, Feng Chen, Xingrui Yu, Ivor Tsang (and 1 more)

**Institutions:** Nanyang Technological University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.02581)
- [arXiv](https://arxiv.org/abs/2512.02581)
- [GitHub](https://github.com/bennidict23/GoRL) (⭐ 21 stars)

**Abstract:**

Reinforcement learning (RL) faces a persistent tension: policies that are stable to optimize are often too simple to represent the multimodal action distributions needed for complex control. Gaussian policies provide tractable likelihoods and smooth gradients, but their unimodal form limits expressiveness. Conversely, generative policies based on diffusion or flow matching can model rich multimodal behaviors; however, in online RL, they are frequently unstable due to intractable likelihoods and noisy gradients propagating through deep sampling chains. We address this tension with a key structural principle: decoupling optimization from generation. Building on this insight, we introduce GoRL (Generative Online Reinforcement Learning), a framework that optimizes a tractable latent policy while utilizing a conditional generative decoder to synthesize actions. A two-timescale update schedule enables the latent policy to learn stably while the decoder steadily increases expressiveness, without requiring tractable action likelihoods. Across a range of continuous-control tasks, GoRL consistently outperforms both Gaussian policies and recent generative-policy baselines. Notably, on the HopperStand task, it reaches a normalized return above 870, more than 3 times that of the strongest baseline. These results demonstrate that separating optimization from generation provides a practical path to policies that are both stable and highly expressive.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning with generative policies, focusing on decoupling optimization from generation to achieve stable and expressive policies. The framework introduced, GoRL, aligns closely with the query's focus on world models for verifiable agentic systems, as it emphasizes stable optimization and expressive action generation, which are critical for verifying and predicting action outcomes. The use of generative policies and latent representations could be highly applicable to designing world models that support state space reasoning and planning.

**Key Connections to Your Query:**
- Generative policies for expressive action modeling
- Decoupling optimization from generation for stability
- Two-timescale update schedules for learning and generation

**Potential Value:**

The researcher could leverage the GoRL framework to design agentic systems with stable optimization and expressive planning capabilities, enabling better prediction and verification of action outcomes. The methodology could directly inform the development of model-based reinforcement learning agents with robust world models.

---

## Paper 10: RELIC: Interactive Video World Model with Long-Horizon Memory

**Relevance Score:** 9/10

**Paper ID:** 2512.04040

**Authors:** Yicong Hong, Yiqun Mei, Chongjian Ge, Yiran Xu, Yang Zhou (and 9 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.04040)
- [arXiv](https://arxiv.org/abs/2512.04040)

**Abstract:**

A truly interactive world model requires three key ingredients: real-time long-horizon streaming, consistent spatial memory, and precise user control. However, most existing approaches address only one of these aspects in isolation, as achieving all three simultaneously is highly challenging-for example, long-term memory mechanisms often degrade real-time performance. In this work, we present RELIC, a unified framework that tackles these three challenges altogether. Given a single image and a text description, RELIC enables memory-aware, long-duration exploration of arbitrary scenes in real time. Built upon recent autoregressive video-diffusion distillation techniques, our model represents long-horizon memory using highly compressed historical latent tokens encoded with both relative actions and absolute camera poses within the KV cache. This compact, camera-aware memory structure supports implicit 3D-consistent content retrieval and enforces long-term coherence with minimal computational overhead. In parallel, we fine-tune a bidirectional teacher video model to generate sequences beyond its original 5-second training horizon, and transform it into a causal student generator using a new memory-efficient self-forcing paradigm that enables full-context distillation over long-duration teacher as well as long student self-rollouts. Implemented as a 14B-parameter model and trained on a curated Unreal Engine-rendered dataset, RELIC achieves real-time generation at 16 FPS while demonstrating more accurate action following, more stable long-horizon streaming, and more robust spatial-memory retrieval compared with prior work. These capabilities establish RELIC as a strong foundation for the next generation of interactive world modeling.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses interactive video world models with long-horizon memory, which aligns closely with the query's focus on world models for state space reasoning and planning. RELIC's approach to integrating real-time long-horizon streaming, spatial memory, and precise user control is particularly valuable for verifiable agentic systems. The use of autoregressive video-diffusion techniques and memory-efficient self-forcing paradigms could inspire new methods for building robust world models capable of long-term reasoning and prediction.

**Key Connections to Your Query:**
- Interactive world models with long-horizon memory
- Autoregressive video-diffusion techniques
- Memory-efficient self-forcing paradigm

**Potential Value:**

The researcher can learn methods for constructing interactive world models with long-term coherence, explore compact memory structures for efficient reasoning, and adapt the self-forcing paradigm for improving model-based RL agents' predictive capabilities.

---

## Paper 11: Nex-N1: Agentic Models Trained via a Unified Ecosystem for Large-Scale Environment Construction

**Relevance Score:** 9/10

**Paper ID:** 2512.04987

**Authors:** Nex-AGI Team, Yuxuan Cai, Lu Chen, Qiaoling Chen, Yuyang Ding (and 60 more)

**Institutions:** Nex AGI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.04987)
- [arXiv](https://arxiv.org/abs/2512.04987)
- [GitHub](https://github.com/nex-agi/Nex-N1) (⭐ 97 stars)

**Abstract:**

The evolution of Large Language Models (LLMs) from passive responders to autonomous agents necessitates a fundamental shift in learning paradigms -- from static imitation to incentive-driven decision making. However, this transition is significantly impeded by the lack of scalable infrastructure capable of constructing high-quality interaction signals for effective policy learning. To address this, we introduce a comprehensive method designed to systematically scale the diversity and complexity of interactive environments. Our method realizes this scaling by addressing three orthogonal dimensions: (1) Complexity: NexAU, a flexible agent framework that supports building complex agent hierarchies via simple configurations; (2) Diversity: NexA4A automatically generates diverse agent hierarchies from natural language to cover infinite domains; and (3) Fidelity: NexGAP bridges the simulation-reality gap by integrating dynamic real-world environment for grounded trajectories synthesis. We train Nex-N1 upon the diverse and complex interactive environments established by our infrastructure. Empirical results on benchmarks such as SWE-bench and tau2 demonstrate that Nex-N1 consistently outperforms SOTA open-source models and achieves competitive performance against frontier proprietary models on complex agentic tasks. We open-source the Nex ecosystem and model weights to facilitate further research.

### 🎯 Relevance Analysis

**Reasoning:**

Nex-N1 is highly relevant as it directly addresses agentic models and their training within complex, scalable environments. The paper discusses the creation of diverse and complex interactive environments, which are crucial for training model-based reinforcement learning agents that rely on world models. The focus on fidelity and bridging the simulation-reality gap aligns closely with the query's emphasis on verifying and predicting action outcomes.

**Key Connections to Your Query:**
- Agentic models in complex environments
- Simulation-reality gap and grounded trajectories
- Scalable infrastructure for policy learning

**Potential Value:**

The researcher can leverage the Nex ecosystem to study scalable environment construction and fidelity improvements, which are critical for developing verifiable agentic systems with robust world models.

---

## Paper 12: SIMA 2: A Generalist Embodied Agent for Virtual Worlds

**Relevance Score:** 9/10

**Paper ID:** 2512.04797

**Authors:** SIMA team, Adrian Bolton, Alexander Lerchner, Alexandra Cordell, Alexandre Moufarek (and 61 more)

**Institutions:** Deepmind

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.04797)
- [arXiv](https://arxiv.org/abs/2512.04797)

**Abstract:**

We introduce SIMA 2, a generalist embodied agent that understands and acts in a wide variety of 3D virtual worlds. Built upon a Gemini foundation model, SIMA 2 represents a significant step toward active, goal-directed interaction within an embodied environment. Unlike prior work (e.g., SIMA 1) limited to simple language commands, SIMA 2 acts as an interactive partner, capable of reasoning about high-level goals, conversing with the user, and handling complex instructions given through language and images. Across a diverse portfolio of games, SIMA 2 substantially closes the gap with human performance and demonstrates robust generalization to previously unseen environments, all while retaining the base model's core reasoning capabilities. Furthermore, we demonstrate a capacity for open-ended self-improvement: by leveraging Gemini to generate tasks and provide rewards, SIMA 2 can autonomously learn new skills from scratch in a new environment. This work validates a path toward creating versatile and continuously learning agents for both virtual and, eventually, physical worlds.

### 🎯 Relevance Analysis

**Reasoning:**

SIMA 2 is highly relevant to the user's query as it introduces a generalist embodied agent capable of reasoning, planning, and acting in virtual environments. The agent's ability to handle complex instructions, reason about high-level goals, and autonomously learn new skills aligns closely with the user's focus on model-based reinforcement learning agents that use world models for state space reasoning and planning. Furthermore, the paper demonstrates the agent's capacity for open-ended self-improvement, which could be critical for developing verifiable agentic systems. The integration of a foundation model (Gemini) for reasoning and interaction provides valuable insights into designing versatile and adaptive agents.

**Key Connections to Your Query:**
- Generalist embodied agent capable of reasoning and planning
- Autonomous skill learning and self-improvement
- Integration of foundation models for reasoning and interaction

**Potential Value:**

The researcher can gain insights into designing agents with reasoning and planning capabilities, explore methods for autonomous learning, and adapt the framework for creating verifiable agentic systems with world models.

---

## Paper 13: SeeNav-Agent: Enhancing Vision-Language Navigation with Visual Prompt and Step-Level Policy Optimization

**Relevance Score:** 9/10

**Paper ID:** 2512.02631

**Authors:** Zhengcheng Wang, Zichuan Lin, Yijun Yang, Haobo Fu, Deheng Ye

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.02631)
- [arXiv](https://arxiv.org/abs/2512.02631)
- [GitHub](https://github.com/WzcTHU/SeeNav-Agent) (⭐ 15 stars)

**Abstract:**

Existing Vision-Language Navigation (VLN) agents based on Large Vision-Language Models (LVLMs) often suffer from perception errors, reasoning errors, and planning errors, which significantly hinder their navigation performance. To address these limitations, a novel VLN agent framework, named SeeNav-Agent, is proposed in this work. First, to reduce perception hallucinations of the visual module of the VLN agent, a dual-view Visual Prompt (VP) technique is introduced in the input space, which can also improve the agent's understanding of current spatial states. Subsequently, a novel step-level Reinforcement Fine-Tuning (RFT) method, Step Reward Group Policy Optimization (SRGPO), is designed for the post-training of VLN agents. In SRGPO, we first define verifiable process rewards for the navigation task, and then perform efficient step-level advantage estimation by randomly grouping different navigation steps. SRGPO provides dense reward signals for the reinforcement learning process of the VLN agent and enhances its planning capability. Experimental results on the EmbodiedBench Navigation benchmark indicate that by introducing the zero-shot VP module, the GPT-4.1 achieves a navigation success rate of 86.7%, surpassing the current best LVLM by approximately 20 percentage points (pp). Through post-training based on SRGPO, the Qwen2.5-VL-3B model reaches a navigation success rate of 72.3%, outperforming the best existing LVLM model by 5.6 pp. Moreover, compared to RFT algorithms such as GRPO and GiGPO, the proposed SRGPO demonstrates significant improvements in training stability, convergence efficiency, and generalization capability.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses issues of perception, reasoning, and planning in vision-language navigation agents, which align closely with the query's focus on world models for verifiable agentic systems. The proposed SeeNav-Agent framework introduces techniques for improving spatial state understanding and planning capabilities through step-level reinforcement fine-tuning and verifiable process rewards. These methods could be adapted for model-based reinforcement learning agents to enhance their ability to verify and predict action outcomes based on state space reasoning.

**Key Connections to Your Query:**
- Step-level policy optimization for planning
- Verifiable process rewards for reinforcement learning
- Improved spatial state understanding through visual prompts

**Potential Value:**

The researcher can leverage the methods introduced in this paper, such as step-level reinforcement fine-tuning and verifiable rewards, to enhance the planning and verification capabilities of world models in agentic systems.

---

## Paper 14: World Models That Know When They Don't Know: Controllable Video Generation with Calibrated Uncertainty

**Relevance Score:** 9/10

**Paper ID:** 2512.05927

**Authors:** Zhiting Mei, Tenny Yin, Micah Baker, Ola Shorinwa, Anirudha Majumdar

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.05927)
- [arXiv](https://arxiv.org/abs/2512.05927)
- [GitHub](https://github.com/irom-princeton/c-cubed) (⭐ 12 stars)

**Abstract:**

Recent advances in generative video models have led to significant breakthroughs in high-fidelity video synthesis, specifically in controllable video generation where the generated video is conditioned on text and action inputs, e.g., in instruction-guided video editing and world modeling in robotics. Despite these exceptional capabilities, controllable video models often hallucinate - generating future video frames that are misaligned with physical reality - which raises serious concerns in many tasks such as robot policy evaluation and planning. However, state-of-the-art video models lack the ability to assess and express their confidence, impeding hallucination mitigation. To rigorously address this challenge, we propose C3, an uncertainty quantification (UQ) method for training continuous-scale calibrated controllable video models for dense confidence estimation at the subpatch level, precisely localizing the uncertainty in each generated video frame. Our UQ method introduces three core innovations to empower video models to estimate their uncertainty. First, our method develops a novel framework that trains video models for correctness and calibration via strictly proper scoring rules. Second, we estimate the video model's uncertainty in latent space, avoiding training instability and prohibitive training costs associated with pixel-space approaches. Third, we map the dense latent-space uncertainty to interpretable pixel-level uncertainty in the RGB space for intuitive visualization, providing high-resolution uncertainty heatmaps that identify untrustworthy regions. Through extensive experiments on large-scale robot learning datasets (Bridge and DROID) and real-world evaluations, we demonstrate that our method not only provides calibrated uncertainty estimates within the training distribution, but also enables effective out-of-distribution detection.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses world models and their ability to predict action outcomes with calibrated uncertainty. The focus on uncertainty quantification (UQ) and dense confidence estimation aligns closely with the user's query, particularly in the context of verifying and predicting action outcomes. The proposed method for training video models with calibrated uncertainty and mapping latent-space uncertainty to interpretable pixel-level uncertainty could be directly applied to model-based reinforcement learning agents for robust planning and verification.

**Key Connections to Your Query:**
- Uncertainty quantification in world models
- Dense confidence estimation for action outcome verification
- Training models for correctness and calibration

**Potential Value:**

The researcher can leverage the uncertainty quantification framework to enhance the reliability and verifiability of world models in agentic systems.

---

## Paper 15: Active Video Perception: Iterative Evidence Seeking for Agentic Long Video Understanding

**Relevance Score:** 9/10

**Paper ID:** 2512.05774

**Authors:** Ziyang Wang, Honglu Zhou, Shijie Wang, Junnan Li, Caiming Xiong (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.05774)
- [arXiv](https://arxiv.org/abs/2512.05774)

**Abstract:**

Long video understanding (LVU) is challenging because answering real-world queries often depends on sparse, temporally dispersed cues buried in hours of mostly redundant and irrelevant content. While agentic pipelines improve video reasoning capabilities, prevailing frameworks rely on a query-agnostic captioner to perceive video information, which wastes computation on irrelevant content and blurs fine-grained temporal and spatial information. Motivated by active perception theory, we argue that LVU agents should actively decide what, when, and where to observe, and continuously assess whether the current observation is sufficient to answer the query. We present Active Video Perception (AVP), an evidence-seeking framework that treats the video as an interactive environment and acquires compact, queryrelevant evidence directly from pixels. Concretely, AVP runs an iterative plan-observe-reflect process with MLLM agents. In each round, a planner proposes targeted video interactions, an observer executes them to extract time-stamped evidence, and a reflector evaluates the sufficiency of the evidence for the query, either halting with an answer or triggering further observation. Across five LVU benchmarks, AVP achieves highest performance with significant improvements. Notably, AVP outperforms the best agentic method by 5.7% in average accuracy while only requires 18.4% inference time and 12.4% input tokens.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Active Video Perception (AVP), an agentic framework for long video understanding that involves iterative evidence-seeking and decision-making. The plan-observe-reflect process aligns closely with state space reasoning and planning in agentic systems. The use of iterative planning and observation to extract query-relevant evidence directly from an environment mirrors the objectives of world models that verify and predict action outcomes. Additionally, the efficiency improvements and performance gains demonstrated by AVP provide practical insights for designing agentic systems.

**Key Connections to Your Query:**
- Iterative plan-observe-reflect process for decision-making
- Agentic framework for evidence-seeking and reasoning
- Efficient extraction of query-relevant evidence from an environment

**Potential Value:**

The researcher can gain valuable insights into iterative reasoning and evidence-seeking frameworks, which can be directly applied to world models for verifiable agentic systems with state space reasoning and planning.

---

## Paper 16: On the Interplay of Pre-Training, Mid-Training, and RL on Reasoning Language Models

**Relevance Score:** 9/10

**Paper ID:** 2512.07783

**Authors:** Charlie Zhang, Graham Neubig, Xiang Yue

**Institutions:** CMU-LTI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.07783)
- [arXiv](https://arxiv.org/abs/2512.07783)
- [GitHub](https://github.com/Interplay-LM-Reasoning/Interplay-LM-Reasoning) (⭐ 123 stars)

**Abstract:**

Recent reinforcement learning (RL) techniques have yielded impressive reasoning improvements in language models, yet it remains unclear whether post-training truly extends a model's reasoning ability beyond what it acquires during pre-training. A central challenge is the lack of control in modern training pipelines: large-scale pre-training corpora are opaque, mid-training is often underexamined, and RL objectives interact with unknown prior knowledge in complex ways. To resolve this ambiguity, we develop a fully controlled experimental framework that isolates the causal contributions of pre-training, mid-training, and RL-based post-training. Our approach employs synthetic reasoning tasks with explicit atomic operations, parseable step-by-step reasoning traces, and systematic manipulation of training distributions. We evaluate models along two axes: extrapolative generalization to more complex compositions and contextual generalization across surface contexts. Using this framework, we reconcile competing views on RL's effectiveness. We show that: 1) RL produces true capability gains (pass@128) only when pre-training leaves sufficient headroom and when RL data target the model's edge of competence, tasks at the boundary that are difficult but not yet out of reach. 2) Contextual generalization requires minimal yet sufficient pre-training exposure, after which RL can reliably transfer. 3) Mid-training significantly enhances performance under fixed compute compared with RL only, demonstrating its central but underexplored role in training pipelines. 4) Process-level rewards reduce reward hacking and improve reasoning fidelity. Together, these results clarify the interplay between pre-training, mid-training, and RL, offering a foundation for understanding and improving reasoning LM training strategies.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning improvements in language models through reinforcement learning, with a focus on controlled experimental frameworks for evaluating reasoning capabilities. It explores pre-training, mid-training, and RL-based post-training, which aligns closely with the user's interest in model-based reinforcement learning agents that use world models to verify and predict action outcomes. The paper's emphasis on systematic manipulation of training distributions and evaluation of generalization capabilities provides valuable insights into designing and verifying agentic systems with state space reasoning and planning.

**Key Connections to Your Query:**
- Controlled experimental framework for reasoning evaluation
- Insights into reinforcement learning for reasoning improvements
- Systematic manipulation of training distributions

**Potential Value:**

The researcher can learn how to design and evaluate world models for agentic systems, particularly in terms of reasoning capabilities, generalization, and verification of action outcomes. The paper's framework and findings could directly inform the development of robust model-based reinforcement learning agents.

---

## Paper 17: SPARK: Stepwise Process-Aware Rewards for Reference-Free Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2512.03244

**Authors:** Salman Rahman, Sruthi Gorantla, Arpit Gupta, Swastik Roy, Nanyun Peng (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.03244)
- [arXiv](https://arxiv.org/abs/2512.03244)

**Abstract:**

Process reward models (PRMs) that provide dense, step-level feedback have shown promise for reinforcement learning, yet their adoption remains limited by the need for expensive step-level annotations or ground truth references. We propose SPARK: a three-stage framework where in the first stage a generator model produces diverse solutions and a verifier model evaluates them using parallel scaling (self-consistency) and sequential scaling (meta-critique). In the second stage, we use these verification outputs as synthetic training data to fine-tune generative process reward models, which subsequently serve as reward signals during training. We show that aggregating multiple independent verifications at the step level produces training data for process reward models that surpass ground-truth outcome supervision, achieving 67.5 F1 on ProcessBench (a benchmark for identifying erroneous steps in mathematical reasoning) compared to 66.4 for reference-guided training and 61.9 for GPT-4o. In the final stage, we apply our generative PRM with chain-of-thought verification (PRM-CoT) as the reward model in RL experiments on mathematical reasoning, and introduce format constraints to prevent reward hacking. Using Qwen2.5-Math-7B, we achieve 47.4% average accuracy across six mathematical reasoning benchmarks, outperforming ground-truth-based RLVR (43.9%). Our work enables reference-free RL training that exceeds ground-truth methods, opening new possibilities for domains lacking verifiable answers or accessible ground truth.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reinforcement learning with process-aware rewards and verification mechanisms, which are highly relevant to the query. The SPARK framework's use of verifier models to evaluate and refine step-level actions aligns closely with the concept of world models for predicting and verifying action outcomes. The introduction of synthetic training data and chain-of-thought verification methods could be directly applicable to developing verifiable agentic systems with state space reasoning and planning. Additionally, the focus on reference-free RL training and format constraints to prevent reward hacking provides valuable insights into ensuring the reliability and safety of agentic systems.

**Key Connections to Your Query:**
- Verifier models for step-level evaluation
- Chain-of-thought verification methods
- Reference-free RL training with process-aware rewards

**Potential Value:**

The researcher can leverage the SPARK framework to design world models that incorporate verification mechanisms for reasoning and planning, as well as explore synthetic training data generation to enhance model reliability and safety.

---

## Paper 18: VG-Refiner: Towards Tool-Refined Referring Grounded Reasoning via Agentic Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2512.06373

**Authors:** Yuji Wang, Wenlong Liu, Jingxuan Niu, Haoji Zhang, Yansong Tang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.06373)
- [arXiv](https://arxiv.org/abs/2512.06373)
- [GitHub](https://github.com/VoyageWang/VG-Refiner) (⭐ 17 stars)

**Abstract:**

Tool-integrated visual reasoning (TiVR) has demonstrated great potential in enhancing multimodal problem-solving. However, existing TiVR paradigms mainly focus on integrating various visual tools through reinforcement learning, while neglecting to design effective response mechanisms for handling unreliable or erroneous tool outputs. This limitation is particularly pronounced in referring and grounding tasks, where inaccurate detection tool predictions often mislead TiVR models into generating hallucinated reasoning. To address this issue, we propose the VG-Refiner, the first framework aiming at the tool-refined referring grounded reasoning. Technically, we introduce a two-stage think-rethink mechanism that enables the model to explicitly analyze and respond to tool feedback, along with a refinement reward that encourages effective correction in response to poor tool results. In addition, we propose two new metrics and establish fair evaluation protocols to systematically measure the refinement ability of current models. We adopt a small amount of task-specific data to enhance the refinement capability of VG-Refiner, achieving a significant improvement in accuracy and correction ability on referring and reasoning grounding benchmarks while preserving the general capabilities of the pretrained model.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic reinforcement learning and reasoning mechanisms, particularly in the context of tool-integrated visual reasoning. The proposed VG-Refiner framework introduces a 'think-rethink' mechanism and refinement rewards, which align closely with the user's query about verifiable agentic systems that predict and verify action outcomes. The focus on handling unreliable tool outputs and refining reasoning processes is particularly valuable for designing robust world models capable of state space reasoning and planning.

**Key Connections to Your Query:**
- Agentic reinforcement learning
- Think-rethink mechanism for reasoning
- Refinement rewards for handling unreliable outputs

**Potential Value:**

The researcher can gain insights into designing mechanisms for verifying and refining predictions in world models, as well as strategies for integrating tools into agentic systems.

---

## Paper 19: LYNX: Learning Dynamic Exits for Confidence-Controlled Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.05325

**Authors:** Ömer Faruk Akgül, Yusuf Hakan Kalaycı, Rajgopal Kannan, Willie Neiswanger, Viktor Prasanna

**Institutions:** University of Southern California

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.05325)
- [arXiv](https://arxiv.org/abs/2512.05325)
- [GitHub](https://github.com/farukakgul/LYNX) (⭐ 4 stars)

**Abstract:**

Large reasoning models achieve strong performance on complex tasks by generating extended chains of thought, but they often "overthink": continuing to reason long after they have enough information to answer correctly. This wastes inference-time compute and can hurt accuracy. Existing attempts to stop early either manipulate decoding with extra sampling and heuristics, rely on auxiliary verifier models, or operate only as post-hoc analysis pipelines without formal guarantees. We introduce LYNX, an online early-exit mechanism that turns a model's own hidden-state awareness into confidence-controlled stopping decisions. LYNX attaches exit decisions to naturally occurring reasoning cues (e.g., "hmm", "wait") during generation, trains a lightweight probe on hidden states at those cue tokens using supervision from forced exits, and wraps the resulting scores in split conformal prediction to obtain distribution-free control over premature exits. Crucially, we train and calibrate this probe once on a generic mathematical corpus and reuse it unchanged across benchmarks, decoding temperatures, and even non-mathematical tasks. Across three model families spanning 1.5B to 32B parameters, a single mathematically trained probe per base model yields strong accuracy--efficiency tradeoffs. On GSM8K, LYNX matches or improves baseline accuracy while reducing tokens by 40--65\%; on MATH-500 it improves accuracy by up to 12 points with roughly 35--60\% fewer tokens; on AIME 2024 it recovers baseline accuracy with more than 50\% token savings; and on CommonsenseQA, a non-math benchmark, it transfers zero-shot with modest accuracy gains and up to 70\% fewer tokens. Compared to state-of-the-art early-exit methods, LYNX offers competitive or superior Pareto frontiers while remaining fully online, requiring no proxy models at inference, and providing explicit, user-tunable confidence guarantees.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces LYNX, a mechanism for confidence-controlled reasoning in large models, which aligns closely with the query's focus on verifiable agentic systems and reasoning. LYNX uses hidden-state awareness and conformal prediction for early exits, providing formal guarantees for reasoning processes. These techniques could be highly relevant for designing world models that verify and predict action outcomes in model-based reinforcement learning agents. The focus on dynamic exits and confidence-controlled reasoning offers direct methodological and conceptual insights for the query.

**Key Connections to Your Query:**
- Confidence-controlled reasoning
- Formal guarantees in reasoning processes
- Dynamic exit mechanisms

**Potential Value:**

The researcher can leverage LYNX's techniques to enhance verification and prediction capabilities in world models for agentic systems, particularly in reasoning and planning tasks.

---

## Paper 20: HiF-VLA: Hindsight, Insight and Foresight through Motion Representation for Vision-Language-Action Models

**Relevance Score:** 9/10

**Paper ID:** 2512.09928

**Authors:** Minghui Lin, Pengxiang Ding, Shu Wang, Zifeng Zhuang, Yang Liu (and 5 more)

**Institutions:** Westlake Robotics Technology (Hangzhou) Co., Ltd.

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.09928)
- [arXiv](https://arxiv.org/abs/2512.09928)
- [GitHub](https://github.com/OpenHelix-Team/HiF-VLA) (⭐ 37 stars)

**Abstract:**

Vision-Language-Action (VLA) models have recently enabled robotic manipulation by grounding visual and linguistic cues into actions. However, most VLAs assume the Markov property, relying only on the current observation and thus suffering from temporal myopia that degrades long-horizon coherence. In this work, we view motion as a more compact and informative representation of temporal context and world dynamics, capturing inter-state changes while filtering static pixel-level noise. Building on this idea, we propose HiF-VLA (Hindsight, Insight, and Foresight for VLAs), a unified framework that leverages motion for bidirectional temporal reasoning. HiF-VLA encodes past dynamics through hindsight priors, anticipates future motion via foresight reasoning, and integrates both through a hindsight-modulated joint expert to enable a ''think-while-acting'' paradigm for long-horizon manipulation. As a result, HiF-VLA surpasses strong baselines on LIBERO-Long and CALVIN ABC-D benchmarks, while incurring negligible additional inference latency. Furthermore, HiF-VLA achieves substantial improvements in real-world long-horizon manipulation tasks, demonstrating its broad effectiveness in practical robotic settings.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a framework (HiF-VLA) that explicitly incorporates temporal reasoning (hindsight, insight, foresight) into Vision-Language-Action models. The emphasis on motion representation to capture inter-state changes aligns closely with the user's query on state space reasoning and planning. The 'think-while-acting' paradigm and bidirectional temporal reasoning are directly applicable to model-based reinforcement learning agents that rely on world models for predicting and verifying action outcomes. The paper also demonstrates practical improvements in long-horizon tasks, which is critical for agentic systems operating in dynamic environments.

**Key Connections to Your Query:**
- Temporal reasoning through hindsight, insight, and foresight
- Motion representation for inter-state dynamics
- Long-horizon planning and manipulation

**Potential Value:**

The researcher can adapt the motion-based temporal reasoning framework to enhance state space reasoning in world models, enabling more accurate prediction and verification of action outcomes, particularly in dynamic and long-horizon scenarios.

---

## Paper 21: UniUGP: Unifying Understanding, Generation, and Planing For End-to-end Autonomous Driving

**Relevance Score:** 9/10

**Paper ID:** 2512.09864

**Authors:** Hao Lu, Ziyang Liu, Guangfeng Jiang, Yuanfei Luo, Sheng Chen (and 2 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.09864)
- [arXiv](https://arxiv.org/abs/2512.09864)

**Abstract:**

Autonomous driving (AD) systems struggle in long-tail scenarios due to limited world knowledge and weak visual dynamic modeling. Existing vision-language-action (VLA)-based methods cannot leverage unlabeled videos for visual causal learning, while world model-based methods lack reasoning capabilities from large language models. In this paper, we construct multiple specialized datasets providing reasoning and planning annotations for complex scenarios. Then, a unified Understanding-Generation-Planning framework, named UniUGP, is proposed to synergize scene reasoning, future video generation, and trajectory planning through a hybrid expert architecture. By integrating pre-trained VLMs and video generation models, UniUGP leverages visual dynamics and semantic reasoning to enhance planning performance. Taking multi-frame observations and language instructions as input, it produces interpretable chain-of-thought reasoning, physically consistent trajectories, and coherent future videos. We introduce a four-stage training strategy that progressively builds these capabilities across multiple existing AD datasets, along with the proposed specialized datasets. Experiments demonstrate state-of-the-art performance in perception, reasoning, and decision-making, with superior generalization to challenging long-tail situations.

### 🎯 Relevance Analysis

**Reasoning:**

UniUGP is highly relevant as it directly addresses the integration of world models with reasoning and planning capabilities in autonomous systems. The paper discusses scene reasoning, future video generation, and trajectory planning, which align closely with the user's query on verifiable agentic systems and model-based reinforcement learning. The hybrid expert architecture and chain-of-thought reasoning provide valuable insights into designing systems that predict and verify action outcomes. Additionally, the four-stage training strategy could be adapted for training world models in other domains.

**Key Connections to Your Query:**
- Direct focus on reasoning and planning in agentic systems.
- Integration of world models with large language models for enhanced reasoning.
- Chain-of-thought reasoning for interpretable decision-making.

**Potential Value:**

The researcher can gain insights into integrating reasoning and planning with world models, leveraging visual dynamics and semantic reasoning, and applying training strategies for complex scenarios.

---

## Paper 22: Long-horizon Reasoning Agent for Olympiad-Level Mathematical Problem Solving

**Relevance Score:** 9/10

**Paper ID:** 2512.10739

**Authors:** Songyang Gao, Yuzhe Gu, Zijian Wu, Lingkai Kong, Wenwei Zhang (and 16 more)

**Institutions:** shanghai ailab 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.10739)
- [arXiv](https://arxiv.org/abs/2512.10739)

**Abstract:**

Large language models (LLMs) have achieved significant progress in solving complex reasoning tasks by Reinforcement Learning with Verifiable Rewards (RLVR). This advancement is also inseparable from the oversight automated by reliable verifiers. However, current outcome-based verifiers (OVs) are unable to inspect the unreliable intermediate steps in the long reasoning chains of thought (CoTs). Meanwhile, current process-based verifiers (PVs) have difficulties in reliably detecting errors in the complex long CoTs, limited by the scarcity of high-quality annotations due to the prohibitive costs of human annotations. Therefore, we propose the Outcome-based Process Verifier (OPV), which verifies the rationale process of summarized outcomes from long CoTs to achieve both accurate and efficient verification and enable large-scale annotation. To empower the proposed verifier, we adopt an iterative active learning framework with expert annotations to progressively improve the verification capability of OPV with fewer annotation costs. Specifically, in each iteration, the most uncertain cases of the current best OPV are annotated and then subsequently used to train a new OPV through Rejection Fine-Tuning (RFT) and RLVR for the next round. Extensive experiments demonstrate OPV's superior performance and broad applicability. It achieves new state-of-the-art results on our held-out \thisbench, outperforming much larger open-source models such as Qwen3-Max-Preview with an F1 score of 83.1 compared to 76.3. Furthermore, OPV effectively detects false positives within synthetic dataset, closely align with expert assessment. When collaborating with policy models, OPV consistently yields performance gains, e.g., raising the accuracy of DeepSeek-R1-Distill-Qwen-32B from 55.2\% to 73.3\% on AIME2025 as the compute budget scales.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses reasoning agents capable of long-horizon reasoning, verification, and planning using Reinforcement Learning with Verifiable Rewards (RLVR). The proposed Outcome-based Process Verifier (OPV) directly tackles the challenge of verifying intermediate steps in reasoning chains, which aligns closely with the user's query on verifiable agentic systems. The iterative active learning framework and rejection fine-tuning methods could be adapted for world models to improve verification and prediction of action outcomes.

**Key Connections to Your Query:**
- Reinforcement Learning with Verifiable Rewards (RLVR)
- Outcome-based Process Verifier (OPV)
- Iterative active learning framework for verification

**Potential Value:**

The researcher can gain critical insights into verification methods, iterative learning frameworks, and approaches to reasoning in long-horizon tasks, which are directly applicable to world models for agentic systems.

---

## Paper 23: OPV: Outcome-based Process Verifier for Efficient Long Chain-of-Thought Verification

**Relevance Score:** 9/10

**Paper ID:** 2512.10756

**Authors:** Zijian Wu, Lingkai Kong, Wenwei Zhang, Songyang Gao, Yuzhe Gu (and 10 more)

**Institutions:** shanghai ailab 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.10756)
- [arXiv](https://arxiv.org/abs/2512.10756)

**Abstract:**

Large language models (LLMs) have achieved significant progress in solving complex reasoning tasks by Reinforcement Learning with Verifiable Rewards (RLVR). This advancement is also inseparable from the oversight automated by reliable verifiers. However, current outcome-based verifiers (OVs) are unable to inspect the unreliable intermediate steps in the long reasoning chains of thought (CoTs). Meanwhile, current process-based verifiers (PVs) have difficulties in reliably detecting errors in the complex long CoTs, limited by the scarcity of high-quality annotations due to the prohibitive costs of human annotations. Therefore, we propose the Outcome-based Process Verifier (OPV), which verifies the rationale process of summarized outcomes from long CoTs to achieve both accurate and efficient verification and enable large-scale annotation. To empower the proposed verifier, we adopt an iterative active learning framework with expert annotations to progressively improve the verification capability of OPV with fewer annotation costs. Specifically, in each iteration, the most uncertain cases of the current best OPV are annotated and then subsequently used to train a new OPV through Rejection Fine-Tuning (RFT) and RLVR for the next round. Extensive experiments demonstrate OPV's superior performance and broad applicability. It achieves new state-of-the-art results on our held-out OPV-Bench, outperforming much larger open-source models such as Qwen3-Max-Preview with an F1 score of 83.1 compared to 76.3. Furthermore, OPV effectively detects false positives within synthetic dataset, closely align with expert assessment. When collaborating with policy models, OPV consistently yields performance gains, e.g., raising the accuracy of DeepSeek-R1-Distill-Qwen-32B from 55.2% to 73.3% on AIME2025 as the compute budget scales.

### 🎯 Relevance Analysis

**Reasoning:**

OPV introduces a novel verifier for reasoning processes in long chains of thought, combining outcome-based and process-based verification. This aligns strongly with the query's focus on verifiable agentic systems, as it addresses both intermediate reasoning steps and summarized outcomes. The iterative active learning framework and rejection fine-tuning (RFT) methods are particularly relevant for improving verification capabilities in model-based RL agents using world models. The paper's emphasis on efficient verification and reasoning processes directly supports the development of systems that predict and verify action outcomes in complex state spaces.

**Key Connections to Your Query:**
- Outcome-based and process-based verification
- Iterative active learning framework
- Rejection fine-tuning (RFT)

**Potential Value:**

The researcher could apply OPV's verification methods to enhance world model reasoning and planning capabilities, ensuring both intermediate and final action outcomes are verifiable and reliable in agentic systems.

---

## Paper 24: Evaluating Gemini Robotics Policies in a Veo World Simulator

**Relevance Score:** 9/10

**Paper ID:** 2512.10675

**Authors:** Gemini Robotics Team, Coline Devin, Yilun Du, Debidatta Dwibedi, Ruiqi Gao (and 16 more)

**Institutions:** Deepmind

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.10675)
- [arXiv](https://arxiv.org/abs/2512.10675)

**Abstract:**

Generative world models hold significant potential for simulating interactions with visuomotor policies in varied environments. Frontier video models can enable generation of realistic observations and environment interactions in a scalable and general manner. However, the use of video models in robotics has been limited primarily to in-distribution evaluations, i.e., scenarios that are similar to ones used to train the policy or fine-tune the base video model. In this report, we demonstrate that video models can be used for the entire spectrum of policy evaluation use cases in robotics: from assessing nominal performance to out-of-distribution (OOD) generalization, and probing physical and semantic safety. We introduce a generative evaluation system built upon a frontier video foundation model (Veo). The system is optimized to support robot action conditioning and multi-view consistency, while integrating generative image-editing and multi-view completion to synthesize realistic variations of real-world scenes along multiple axes of generalization. We demonstrate that the system preserves the base capabilities of the video model to enable accurate simulation of scenes that have been edited to include novel interaction objects, novel visual backgrounds, and novel distractor objects. This fidelity enables accurately predicting the relative performance of different policies in both nominal and OOD conditions, determining the relative impact of different axes of generalization on policy performance, and performing red teaming of policies to expose behaviors that violate physical or semantic safety constraints. We validate these capabilities through 1600+ real-world evaluations of eight Gemini Robotics policy checkpoints and five tasks for a bimanual manipulator.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the use of generative world models for simulating interactions with visuomotor policies in robotics. It discusses the evaluation of policies across nominal and out-of-distribution conditions, which aligns with the query's focus on verifying and predicting action outcomes. The generative evaluation system introduced in the paper provides a framework for assessing agentic systems in diverse environments, including safety and generalization aspects. The use of video models for policy evaluation and simulation is directly applicable to model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Generative world models for simulation
- Policy evaluation in nominal and OOD conditions
- Safety and generalization in agentic systems

**Potential Value:**

The researcher can gain insights into using generative video models for verifying and predicting action outcomes in agentic systems, as well as methods for evaluating policies in diverse scenarios.

---

## Paper 25: GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation

**Relevance Score:** 9/10

**Paper ID:** 2512.12751

**Authors:** Zhenya Yang, Zhe Liu, Yuxiang Lu, Liping Hou, Chenxuan Miao (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.12751)
- [arXiv](https://arxiv.org/abs/2512.12751)

**Abstract:**

Physics-aware driving world model is essential for drive planning, out-of-distribution data synthesis, and closed-loop evaluation. However, existing methods often rely on a single diffusion model to directly map driving actions to videos, which makes learning difficult and leads to physically inconsistent outputs. To overcome these challenges, we propose GenieDrive, a novel framework designed for physics-aware driving video generation. Our approach starts by generating 4D occupancy, which serves as a physics-informed foundation for subsequent video generation. 4D occupancy contains rich physical information, including high-resolution 3D structures and dynamics. To facilitate effective compression of such high-resolution occupancy, we propose a VAE that encodes occupancy into a latent tri-plane representation, reducing the latent size to only 58% of that used in previous methods. We further introduce Mutual Control Attention (MCA) to accurately model the influence of control on occupancy evolution, and we jointly train the VAE and the subsequent prediction module in an end-to-end manner to maximize forecasting accuracy. Together, these designs yield a 7.2% improvement in forecasting mIoU at an inference speed of 41 FPS, while using only 3.47 M parameters. Additionally, a Normalized Multi-View Attention is introduced in the video generation model to generate multi-view driving videos with guidance from our 4D occupancy, significantly improving video quality with a 20.7% reduction in FVD. Experiments demonstrate that GenieDrive enables highly controllable, multi-view consistent, and physics-aware driving video generation.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the development of a physics-aware driving world model, which aligns closely with the user's query on world models for verifiable agentic systems. GenieDrive introduces methods for modeling 4D occupancy as a physics-informed foundation for planning and prediction, which is critical for verifying and predicting action outcomes. The use of Mutual Control Attention and end-to-end training of the VAE and prediction module are particularly valuable for enhancing forecasting accuracy and action outcome verification.

**Key Connections to Your Query:**
- Physics-aware world modeling
- Verification and prediction of action outcomes
- End-to-end training for forecasting accuracy

**Potential Value:**

The researcher can gain critical insights into physics-informed world modeling, occupancy-based reasoning, and methods for improving prediction accuracy in agentic systems.

---

## Paper 26: FoundationMotion: Auto-Labeling and Reasoning about Spatial Movement in Videos

**Relevance Score:** 9/10

**Paper ID:** 2512.10927

**Authors:** Yulu Gan, Ligeng Zhu, Dandan Shan, Baifeng Shi, Hongxu Yin (and 6 more)

**Institutions:** Massachusetts Institute of Technology

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.10927)
- [arXiv](https://arxiv.org/abs/2512.10927)
- [GitHub](https://github.com/Wolfv0/FoundationMotion/tree/main) (⭐ 69 stars)

**Abstract:**

Motion understanding is fundamental to physical reasoning, enabling models to infer dynamics and predict future states. However, state-of-the-art models still struggle on recent motion benchmarks, primarily due to the scarcity of large-scale, fine-grained motion datasets. Existing motion datasets are often constructed from costly manual annotation, severely limiting scalability. To address this challenge, we introduce FoundationMotion, a fully automated data curation pipeline that constructs large-scale motion datasets. Our approach first detects and tracks objects in videos to extract their trajectories, then leverages these trajectories and video frames with Large Language Models (LLMs) to generate fine-grained captions and diverse question-answer pairs about motion and spatial reasoning. Using datasets produced by this pipeline, we fine-tune open-source models including NVILA-Video-15B and Qwen2.5-7B, achieving substantial improvements in motion understanding without compromising performance on other tasks. Notably, our models outperform strong closed-source baselines like Gemini-2.5 Flash and large open-source models such as Qwen2.5-VL-72B across diverse motion understanding datasets and benchmarks. FoundationMotion thus provides a scalable solution for curating fine-grained motion datasets that enable effective fine-tuning of diverse models to enhance motion understanding and spatial reasoning capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses spatial reasoning and motion understanding, which are critical components of state space reasoning and planning. The automated pipeline for curating motion datasets and fine-tuning models for spatial reasoning aligns closely with the user's query. Additionally, the focus on predicting future states and reasoning about dynamics is directly applicable to model-based reinforcement learning agents that use world models for action outcome verification.

**Key Connections to Your Query:**
- Spatial reasoning and motion understanding
- Future state prediction
- Automated dataset curation for fine-tuning

**Potential Value:**

The researcher can gain valuable insights into scalable methods for enhancing spatial reasoning capabilities in world models, as well as techniques for predicting action outcomes and reasoning about dynamics in agentic systems.

---

## Paper 27: WorldPlay: Towards Long-Term Geometric Consistency for Real-Time Interactive World Modeling

**Relevance Score:** 9/10

**Paper ID:** 2512.14614

**Authors:** Wenqiang Sun, Haiyu Zhang, Haoyuan Wang, Junta Wu, Zehan Wang (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.14614)
- [arXiv](https://arxiv.org/abs/2512.14614)
- [GitHub](https://github.com/Tencent-Hunyuan/HY-WorldPlay) (⭐ 918 stars)

**Abstract:**

This paper presents WorldPlay, a streaming video diffusion model that enables real-time, interactive world modeling with long-term geometric consistency, resolving the trade-off between speed and memory that limits current methods. WorldPlay draws power from three key innovations. 1) We use a Dual Action Representation to enable robust action control in response to the user's keyboard and mouse inputs. 2) To enforce long-term consistency, our Reconstituted Context Memory dynamically rebuilds context from past frames and uses temporal reframing to keep geometrically important but long-past frames accessible, effectively alleviating memory attenuation. 3) We also propose Context Forcing, a novel distillation method designed for memory-aware model. Aligning memory context between the teacher and student preserves the student's capacity to use long-range information, enabling real-time speeds while preventing error drift. Taken together, WorldPlay generates long-horizon streaming 720p video at 24 FPS with superior consistency, comparing favorably with existing techniques and showing strong generalization across diverse scenes. Project page and online demo can be found: https://3d-models.hunyuan.tencent.com/world/ and https://3d.hunyuan.tencent.com/sceneTo3D.

### 🎯 Relevance Analysis

**Reasoning:**

WorldPlay directly addresses real-time interactive world modeling with long-term geometric consistency, which aligns closely with the user's query. The proposed methods, such as Reconstituted Context Memory and Context Forcing, are highly relevant for maintaining consistency and reasoning over long time horizons in agentic systems. The focus on dynamic rebuilding of context and memory-aware modeling offers critical insights into designing world models that can verify and predict action outcomes effectively.

**Key Connections to Your Query:**
- Real-time interactive world modeling
- Long-term geometric consistency
- Memory-aware modeling techniques

**Potential Value:**

The researcher can gain valuable insights into maintaining consistency in world models, dynamic context rebuilding, and preventing error drift, which are crucial for verifiable agentic systems with state space reasoning and planning.

---

## Paper 28: A4-Agent: An Agentic Framework for Zero-Shot Affordance Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.14442

**Authors:** Zixin Zhang, Kanghao Chen, Hanqing Wang, Hongfei Zhang, Harold Haodong Chen (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.14442)
- [arXiv](https://arxiv.org/abs/2512.14442)
- [GitHub](https://github.com/EnVision-Research/A4-Agent) (⭐ 26 stars)

**Abstract:**

Affordance prediction, which identifies interaction regions on objects based on language instructions, is critical for embodied AI. Prevailing end-to-end models couple high-level reasoning and low-level grounding into a single monolithic pipeline and rely on training over annotated datasets, which leads to poor generalization on novel objects and unseen environments. In this paper, we move beyond this paradigm by proposing A4-Agent, a training-free agentic framework that decouples affordance prediction into a three-stage pipeline. Our framework coordinates specialized foundation models at test time: (1) a Dreamer that employs generative models to visualize how an interaction would look; (2) a Thinker that utilizes large vision-language models to decide what object part to interact with; and (3) a Spotter that orchestrates vision foundation models to precisely locate where the interaction area is. By leveraging the complementary strengths of pre-trained models without any task-specific fine-tuning, our zero-shot framework significantly outperforms state-of-the-art supervised methods across multiple benchmarks and demonstrates robust generalization to real-world settings.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses agentic systems with reasoning and planning capabilities by proposing A4-Agent, a framework for affordance prediction using a three-stage pipeline. The decoupling of high-level reasoning (Dreamer and Thinker) and low-level grounding (Spotter) aligns closely with the query's focus on state space reasoning and planning. The use of pretrained foundation models for zero-shot affordance reasoning provides a novel approach to verification and prediction of action outcomes, making it highly relevant to the research query.

**Key Connections to Your Query:**
- Agentic framework for reasoning and planning
- Zero-shot affordance prediction
- Coordination of pretrained models

**Potential Value:**

The researcher can gain critical insights into designing agentic systems that leverage pretrained models for reasoning and planning, as well as methods for decoupling reasoning and grounding tasks to enhance generalization and robustness.

---

## Paper 29: TraPO: A Semi-Supervised Reinforcement Learning Framework for Boosting LLM Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.13106

**Authors:** Shenzhi Yang, Guangcheng Zhu, Xing Zheng, Yingfan MA, Zhongqi Chen (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.13106)
- [arXiv](https://arxiv.org/abs/2512.13106)
- [GitHub](https://github.com/ShenzhiYang2000/TRAPO) (⭐ 5 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) has proven effective in training large reasoning models (LRMs) by leveraging answer-verifiable signals to guide policy optimization, which, however, suffers from high annotation costs. To alleviate this problem, recent work has explored unsupervised RLVR methods that derive rewards solely from the model's internal consistency, such as through entropy and majority voting. While seemingly promising, these methods often suffer from model collapse in the later stages of training, which may arise from the reinforcement of incorrect reasoning patterns in the absence of external supervision. In this work, we investigate a novel semi-supervised RLVR paradigm that utilizes a small labeled set to guide RLVR training on unlabeled samples. Our key insight is that supervised rewards are essential for stabilizing consistency-based training on unlabeled samples, ensuring that only reasoning patterns verified on labeled instances are incorporated into RL training. Technically, we propose an effective policy optimization algorithm, TraPO, that identifies reliable unlabeled samples by matching their learning trajectory similarity to labeled ones. Building on this, TraPO achieves remarkable data efficiency and strong generalization on six widely used mathematical reasoning benchmarks (AIME24/25, AMC, MATH-500, Minerva, and Olympiad) and three out-of-distribution tasks (ARC-c, GPQA-diamond, and MMLU-pro). With only 1K labeled and 3K unlabeled samples, TraPO reaches 42.6% average accuracy, surpassing the best unsupervised method trained on 45K unlabeled samples (38.3%). Notably, when using 4K labeled and 12K unlabeled samples, TraPO even outperforms the fully supervised model trained on the full 45K labeled samples on all benchmarks, while using only 10% of the labeled data. The code is available via https://github.com/ShenzhiYang2000/TRAPO.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a semi-supervised reinforcement learning framework (TraPO) for improving reasoning in large models using verifiable rewards. The focus on leveraging verifiable signals and stabilizing training through supervised rewards aligns closely with the query's emphasis on using world models for verifying and predicting action outcomes. The methodology of combining supervised and unsupervised rewards to guide learning trajectories could directly inform approaches to designing model-based reinforcement learning agents with robust verification mechanisms.

**Key Connections to Your Query:**
- Semi-supervised reinforcement learning
- Verifiable rewards for reasoning
- Policy optimization algorithms

**Potential Value:**

The researcher can learn how to integrate verifiable signals into reinforcement learning frameworks, which is critical for developing agentic systems capable of reasoning and planning with world models.

---

## Paper 30: CoSPlan: Corrective Sequential Planning via Scene Graph Incremental Updates

**Relevance Score:** 9/10

**Paper ID:** 2512.10342

**Authors:** Shresth Grover, Priyank Pathak, Akash Kumar, Vibhav Vineet, Yogesh S Rawat

**Institutions:** University of Central Florida

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.10342)
- [arXiv](https://arxiv.org/abs/2512.10342)
- [GitHub](https://github.com/shroglck/CosPlan) (⭐ 0 stars)

**Abstract:**

Large-scale Vision-Language Models (VLMs) exhibit impressive complex reasoning capabilities but remain largely unexplored in visual sequential planning, i.e., executing multi-step actions towards a goal. Additionally, practical sequential planning often involves non-optimal (erroneous) steps, challenging VLMs to detect and correct such steps. We propose Corrective Sequential Planning Benchmark (CoSPlan) to evaluate VLMs in error-prone, vision-based sequential planning tasks across 4 domains: maze navigation, block rearrangement, image reconstruction,and object reorganization. CoSPlan assesses two key abilities: Error Detection (identifying non-optimal action) and Step Completion (correcting and completing action sequences to reach the goal). Despite using state-of-the-art reasoning techniques such as Chain-of-Thought and Scene Graphs, VLMs (e.g. Intern-VLM and Qwen2) struggle on CoSPlan, failing to leverage contextual cues to reach goals. Addressing this, we propose a novel training-free method, Scene Graph Incremental updates (SGI), which introduces intermediate reasoning steps between the initial and goal states. SGI helps VLMs reason about sequences, yielding an average performance gain of 5.2%. In addition to enhancing reliability in corrective sequential planning, SGI generalizes to traditional planning tasks such as Plan-Bench and VQA.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses sequential planning and reasoning in visual tasks, including error detection and corrective planning. The proposed method, Scene Graph Incremental updates (SGI), aligns closely with the query's focus on state space reasoning and planning, offering insights into intermediate reasoning steps and verification of action outcomes. Additionally, the benchmarks and methods discussed could be adapted for model-based reinforcement learning agents using world models.

**Key Connections to Your Query:**
- Sequential planning
- Error detection and correction
- Scene graph reasoning

**Potential Value:**

The researcher can gain critical insights into corrective planning, intermediate reasoning steps, and benchmarks for evaluating planning systems, which are directly applicable to the development of verifiable agentic systems.

---

## Paper 31: The World is Your Canvas: Painting Promptable Events with Reference Images, Trajectories, and Text

**Relevance Score:** 9/10

**Paper ID:** 2512.16924

**Authors:** Hanlin Wang, Hao Ouyang, Qiuyu Wang, Yue Yu, Yihao Meng (and 10 more)

**Institutions:** Ant Group

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16924)
- [arXiv](https://arxiv.org/abs/2512.16924)
- [GitHub](https://github.com/pPetrichor/WorldCanvas) (⭐ 117 stars)

**Abstract:**

We present WorldCanvas, a framework for promptable world events that enables rich, user-directed simulation by combining text, trajectories, and reference images. Unlike text-only approaches and existing trajectory-controlled image-to-video methods, our multimodal approach combines trajectories -- encoding motion, timing, and visibility -- with natural language for semantic intent and reference images for visual grounding of object identity, enabling the generation of coherent, controllable events that include multi-agent interactions, object entry/exit, reference-guided appearance and counterintuitive events. The resulting videos demonstrate not only temporal coherence but also emergent consistency, preserving object identity and scene despite temporary disappearance. By supporting expressive world events generation, WorldCanvas advances world models from passive predictors to interactive, user-shaped simulators. Our project page is available at: https://worldcanvas.github.io/.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces WorldCanvas, a framework for generating promptable world events using multimodal inputs (text, trajectories, and reference images). The focus on coherent, controllable simulations with multi-agent interactions aligns closely with the query's emphasis on world models for verifiable agentic systems. The ability to encode motion, timing, and semantic intent, as well as preserve object identity and scene consistency, directly supports state space reasoning and planning. Furthermore, the transition from passive predictors to interactive simulators is conceptually aligned with the development of model-based reinforcement learning agents that verify and predict action outcomes.

**Key Connections to Your Query:**
- Multimodal world event generation
- State space reasoning and planning
- Interactive world models for agentic systems

**Potential Value:**

The researcher could gain critical insights into designing interactive, multimodal world models that support verifiable agentic systems. The methods for encoding trajectories and semantic intent could be directly applicable to enhancing state space reasoning and planning capabilities in model-based reinforcement learning agents.

---

## Paper 32: MomaGraph: State-Aware Unified Scene Graphs with Vision-Language Model for Embodied Task Planning

**Relevance Score:** 9/10

**Paper ID:** 2512.16909

**Authors:** Yuanchen Ju, Yongyuan Liang, Yen-Jen Wang, Nandiraju Gireesh, Yuanliang Ju (and 5 more)

**Institutions:** UC Berkeley

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16909)
- [arXiv](https://arxiv.org/abs/2512.16909)

**Abstract:**

Mobile manipulators in households must both navigate and manipulate. This requires a compact, semantically rich scene representation that captures where objects are, how they function, and which parts are actionable. Scene graphs are a natural choice, yet prior work often separates spatial and functional relations, treats scenes as static snapshots without object states or temporal updates, and overlooks information most relevant for accomplishing the current task. To address these limitations, we introduce MomaGraph, a unified scene representation for embodied agents that integrates spatial-functional relationships and part-level interactive elements. However, advancing such a representation requires both suitable data and rigorous evaluation, which have been largely missing. We thus contribute MomaGraph-Scenes, the first large-scale dataset of richly annotated, task-driven scene graphs in household environments, along with MomaGraph-Bench, a systematic evaluation suite spanning six reasoning capabilities from high-level planning to fine-grained scene understanding. Built upon this foundation, we further develop MomaGraph-R1, a 7B vision-language model trained with reinforcement learning on MomaGraph-Scenes. MomaGraph-R1 predicts task-oriented scene graphs and serves as a zero-shot task planner under a Graph-then-Plan framework. Extensive experiments demonstrate that our model achieves state-of-the-art results among open-source models, reaching 71.6% accuracy on the benchmark (+11.4% over the best baseline), while generalizing across public benchmarks and transferring effectively to real-robot experiments.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses state-aware scene representation and embodied task planning, which are core components of the user's query. MomaGraph integrates spatial-functional relationships and part-level interactive elements into a unified scene graph representation, enabling embodied agents to reason and plan effectively. The Graph-then-Plan framework and reinforcement learning-based training of the vision-language model align closely with model-based reinforcement learning agents that use world models for state space reasoning and planning. Additionally, the dataset and evaluation suite provide valuable resources for developing and testing agentic systems.

**Key Connections to Your Query:**
- Unified scene graph representation for state-aware reasoning
- Graph-then-Plan framework for embodied task planning
- Reinforcement learning-based training for task-oriented reasoning

**Potential Value:**

The researcher can leverage the unified scene representation, Graph-then-Plan framework, and associated datasets to design and evaluate world models for verifiable agentic systems. The paper also provides insights into integrating spatial-functional relationships and task-driven reasoning into agentic systems.

---

## Paper 33: PhysBrain: Human Egocentric Data as a Bridge from Vision Language Models to Physical Intelligence

**Relevance Score:** 9/10

**Paper ID:** 2512.16793

**Authors:** Xiaopeng Lin, Shijie Lian, Bin Yu, Ruoqi Yang, Changti Wu (and 6 more)

**Institutions:** DeepCybo

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16793)
- [arXiv](https://arxiv.org/abs/2512.16793)

**Abstract:**

Robotic generalization relies on physical intelligence: the ability to reason about state changes, contact-rich interactions, and long-horizon planning under egocentric perception and action. However, most VLMs are trained primarily on third-person data, creating a fundamental viewpoint mismatch for humanoid robots. Scaling robot egocentric data collection remains impractical due to high cost and limited diversity, whereas large-scale human egocentric videos offer a scalable alternative that naturally capture rich interaction context and causal structure. The key challenge is to convert raw egocentric videos into structured and reliable embodiment training supervision. Accordingly, we propose an Egocentric2Embodiment translation pipeline that transforms first-person videos into multi-level, schema-driven VQA supervision with enforced evidence grounding and temporal consistency, enabling the construction of the Egocentric2Embodiment dataset (E2E-3M) at scale. An egocentric-aware embodied brain, termed PhysBrain, is obtained by training on the E2E-3M dataset. PhysBrain exhibits substantially improved egocentric understanding, particularly for planning on EgoThink. It provides an egocentric-aware initialization that enables more sample-efficient VLA fine-tuning and higher SimplerEnv success rates (53.9\%), demonstrating effective transfer from human egocentric supervision to downstream robot control.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning about state changes, contact-rich interactions, and long-horizon planning, which are central to the query. The Egocentric2Embodiment pipeline and PhysBrain model provide structured approaches for converting egocentric data into actionable insights for embodied agents. The focus on temporal consistency, evidence grounding, and schema-driven supervision aligns closely with the query's emphasis on state space reasoning and planning. Additionally, the paper demonstrates effective transfer from human egocentric supervision to downstream robot control, which is directly applicable to model-based reinforcement learning agents using world models.

**Key Connections to Your Query:**
- Egocentric2Embodiment pipeline for state reasoning
- PhysBrain model for planning and action verification

**Potential Value:**

The researcher can gain critical insights into leveraging egocentric data for state space reasoning and planning, as well as methods for grounding evidence and ensuring temporal consistency in agentic systems.

---

## Paper 34: Seed-Prover 1.5: Mastering Undergraduate-Level Theorem Proving via Learning from Experience

**Relevance Score:** 9/10

**Paper ID:** 2512.17260

**Authors:** Jiangjie Chen, Wenxiang Chen, Jiacheng Du, Jinyi Hu, Zhicheng Jiang (and 17 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.17260)
- [arXiv](https://arxiv.org/abs/2512.17260)

**Abstract:**

Large language models have recently made significant progress to generate rigorous mathematical proofs. In contrast, utilizing LLMs for theorem proving in formal languages (such as Lean) remains challenging and computationally expensive, particularly when addressing problems at the undergraduate level and beyond. In this work, we present Seed-Prover 1.5, a formal theorem-proving model trained via large-scale agentic reinforcement learning, alongside an efficient test-time scaling (TTS) workflow. Through extensive interactions with Lean and other tools, the model continuously accumulates experience during the RL process, substantially enhancing the capability and efficiency of formal theorem proving. Furthermore, leveraging recent advancements in natural language proving, our TTS workflow efficiently bridges the gap between natural and formal languages. Compared to state-of-the-art methods, Seed-Prover 1.5 achieves superior performance with a smaller compute budget. It solves 88\% of PutnamBench (undergraduate-level), 80\% of Fate-H (graduate-level), and 33\% of Fate-X (PhD-level) problems. Notably, using our system, we solved 11 out of 12 problems from Putnam 2025 within 9 hours. Our findings suggest that scaling learning from experience, driven by high-quality formal feedback, holds immense potential for the future of formal mathematical reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it focuses on formal reasoning and theorem proving using reinforcement learning, which aligns closely with the query's focus on model-based reinforcement learning agents that use world models for verification and planning. The use of agentic reinforcement learning to accumulate experience and improve reasoning capabilities directly relates to designing systems that predict and verify action outcomes. Additionally, the test-time scaling workflow and integration of formal feedback mechanisms could be adapted to enhance state space reasoning and planning in agentic systems.

**Key Connections to Your Query:**
- Agentic reinforcement learning
- Formal feedback mechanisms
- Test-time scaling workflow

**Potential Value:**

The researcher can leverage the methodologies for scaling learning from experience and integrating formal feedback to design robust world models for verifiable agentic systems. The paper also provides insights into bridging natural and formal reasoning, which could be useful for planning and state space reasoning.

---

## Paper 35: Turn-PPO: Turn-Level Advantage Estimation with PPO for Improved Multi-Turn RL in Agentic LLMs

**Relevance Score:** 9/10

**Paper ID:** 2512.17008

**Authors:** Junbo Li, Peng Zhou, Rui Meng, Meet P. Vadera, Lihong Li (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.17008)
- [arXiv](https://arxiv.org/abs/2512.17008)

**Abstract:**

Reinforcement learning (RL) has re-emerged as a natural approach for training interactive LLM agents in real-world environments. However, directly applying the widely used Group Relative Policy Optimization (GRPO) algorithm to multi-turn tasks exposes notable limitations, particularly in scenarios requiring long-horizon reasoning. To address these challenges, we investigate more stable and effective advantage estimation strategies, especially for multi-turn settings. We first explore Proximal Policy Optimization (PPO) as an alternative and find it to be more robust than GRPO. To further enhance PPO in multi-turn scenarios, we introduce turn-PPO, a variant that operates on a turn-level MDP formulation, as opposed to the commonly used token-level MDP. Our results on the WebShop and Sokoban datasets demonstrate the effectiveness of turn-PPO, both with and without long reasoning components.

### 🎯 Relevance Analysis

**Reasoning:**

Turn-PPO directly addresses reinforcement learning in multi-turn settings, which aligns with the query's focus on model-based RL agents using world models for reasoning and planning. The introduction of turn-level MDP formulations and improved advantage estimation strategies are highly relevant for designing agents capable of long-horizon reasoning and action outcome verification. The paper's application to datasets like Sokoban, which involve planning and reasoning, further strengthens its relevance.

**Key Connections to Your Query:**
- Turn-level MDP formulation
- Improved advantage estimation strategies
- Long-horizon reasoning

**Potential Value:**

The researcher can gain critical insights into stable RL strategies for multi-turn tasks, which are essential for developing verifiable agentic systems with robust planning capabilities.

---

## Paper 36: QuCo-RAG: Quantifying Uncertainty from the Pre-training Corpus for Dynamic Retrieval-Augmented Generation

**Relevance Score:** 9/10

**Paper ID:** 2512.19134

**Authors:** Dehai Min, Kailin Zhang, Tongtong Wu, Lu Cheng

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.19134)
- [arXiv](https://arxiv.org/abs/2512.19134)
- [GitHub](https://github.com/ZhishanQ/QuCo-RAG) (⭐ 31 stars)

**Abstract:**

Dynamic Retrieval-Augmented Generation adaptively determines when to retrieve during generation to mitigate hallucinations in large language models (LLMs). However, existing methods rely on model-internal signals (e.g., logits, entropy), which are fundamentally unreliable because LLMs are typically ill-calibrated and often exhibit high confidence in erroneous outputs. We propose QuCo-RAG, which shifts from subjective confidence to objective statistics computed from pre-training data. Our method quantifies uncertainty through two stages: (1) before generation, we identify low-frequency entities indicating long-tail knowledge gaps; (2) during generation, we verify entity co-occurrence in the pre-training corpus, where zero co-occurrence often signals hallucination risk. Both stages leverage Infini-gram for millisecond-latency queries over 4 trillion tokens, triggering retrieval when uncertainty is high. Experiments on multi-hop QA benchmarks show QuCo-RAG achieves EM gains of 5--12 points over state-of-the-art baselines with OLMo-2 models, and transfers effectively to models with undisclosed pre-training data (Llama, Qwen, GPT), improving EM by up to 14 points. Domain generalization on biomedical QA further validates the robustness of our paradigm. These results establish corpus-grounded verification as a principled, practically model-agnostic paradigm for dynamic RAG. Our code is publicly available at https://github.com/ZhishanQ/QuCo-RAG.

### 🎯 Relevance Analysis

**Reasoning:**

QuCo-RAG introduces a paradigm for quantifying uncertainty in retrieval-augmented generation, focusing on corpus-grounded verification to mitigate hallucinations in large language models. This is highly relevant to the query as it provides a framework for verifying predictions and outcomes based on pre-training data, which could be adapted for verifying action outcomes in world models. The use of objective statistics (e.g., entity co-occurrence) and dynamic retrieval mechanisms aligns well with the goal of constructing verifiable agentic systems. Additionally, the emphasis on uncertainty quantification and verification offers critical methodological insights for ensuring reliability in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Corpus-grounded verification
- Uncertainty quantification for reliable predictions
- Dynamic retrieval mechanisms

**Potential Value:**

The researcher could leverage the uncertainty quantification methods and corpus-grounded verification framework to enhance the reliability and verifiability of world models in agentic systems. These techniques could directly inform the design of systems that predict and verify action outcomes.

---

## Paper 37: LoGoPlanner: Localization Grounded Navigation Policy with Metric-aware Visual Geometry

**Relevance Score:** 9/10

**Paper ID:** 2512.19629

**Authors:** Jiaqi Peng, Wenzhe Cai, Yuqiang Yang, Tai Wang, Yuan Shen (and 1 more)

**Institutions:** Intern Robotics

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.19629)
- [arXiv](https://arxiv.org/abs/2512.19629)
- [GitHub](https://github.com/InternRobotics/NavDP/tree/master/baselines/logoplanner) (⭐ 460 stars)

**Abstract:**

Trajectory planning in unstructured environments is a fundamental and challenging capability for mobile robots. Traditional modular pipelines suffer from latency and cascading errors across perception, localization, mapping, and planning modules. Recent end-to-end learning methods map raw visual observations directly to control signals or trajectories, promising greater performance and efficiency in open-world settings. However, most prior end-to-end approaches still rely on separate localization modules that depend on accurate sensor extrinsic calibration for self-state estimation, thereby limiting generalization across embodiments and environments. We introduce LoGoPlanner, a localization-grounded, end-to-end navigation framework that addresses these limitations by: (1) finetuning a long-horizon visual-geometry backbone to ground predictions with absolute metric scale, thereby providing implicit state estimation for accurate localization; (2) reconstructing surrounding scene geometry from historical observations to supply dense, fine-grained environmental awareness for reliable obstacle avoidance; and (3) conditioning the policy on implicit geometry bootstrapped by the aforementioned auxiliary tasks, thereby reducing error propagation.We evaluate LoGoPlanner in both simulation and real-world settings, where its fully end-to-end design reduces cumulative error while metric-aware geometry memory enhances planning consistency and obstacle avoidance, leading to more than a 27.3\% improvement over oracle-localization baselines and strong generalization across embodiments and environments. The code and models have been made publicly available on the https://steinate.github.io/logoplanner.github.io/{project page}.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses trajectory planning and state estimation in unstructured environments, which aligns closely with the query on world models for agentic systems. The use of metric-aware visual geometry for implicit state estimation and dense environmental reconstruction could be highly applicable to state space reasoning and planning. Additionally, the end-to-end navigation framework reduces error propagation, which is critical for verifying and predicting action outcomes in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Metric-aware visual geometry for implicit state estimation
- Dense environmental reconstruction for planning
- End-to-end navigation framework reducing error propagation

**Potential Value:**

The researcher can gain valuable insights into how metric-aware visual geometry and dense environmental reconstruction can enhance state space reasoning and planning. The end-to-end framework could inspire new approaches for reducing error propagation in agentic systems.

---

## Paper 38: GenEnv: Difficulty-Aligned Co-Evolution Between LLM Agents and Environment Simulators

**Relevance Score:** 9/10

**Paper ID:** 2512.19682

**Authors:** Jiacheng Guo, Ling Yang, Peter Chen, Qixin Xiao, Yinjie Wang (and 4 more)

**Institutions:** Princeton University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.19682)
- [arXiv](https://arxiv.org/abs/2512.19682)
- [GitHub](https://github.com/Gen-Verse/GenEnv) (⭐ 36 stars)

**Abstract:**

Training capable Large Language Model (LLM) agents is critically bottlenecked by the high cost and static nature of real-world interaction data. We address this by introducing GenEnv, a framework that establishes a difficulty-aligned co-evolutionary game between an agent and a scalable, generative environment simulator. Unlike traditional methods that evolve models on static datasets, GenEnv instantiates a dataevolving: the simulator acts as a dynamic curriculum policy, continuously generating tasks specifically tailored to the agent's ``zone of proximal development''. This process is guided by a simple but effective α-Curriculum Reward, which aligns task difficulty with the agent's current capabilities. We evaluate GenEnv on five benchmarks, including API-Bank, ALFWorld, BFCL, Bamboogle, and TravelPlanner. Across these tasks, GenEnv improves agent performance by up to +40.3\% over 7B baselines and matches or exceeds the average performance of larger models. Compared to Gemini 2.5 Pro-based offline data augmentation, GenEnv achieves better performance while using 3.3times less data. By shifting from static supervision to adaptive simulation, GenEnv provides a data-efficient pathway for scaling agent capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a framework for co-evolution between LLM agents and dynamic environment simulators, which aligns closely with the idea of world models for agentic systems. The dynamic curriculum policy and α-Curriculum Reward mechanisms for difficulty alignment could be directly applied to model-based reinforcement learning agents that use world models to verify and predict action outcomes. The adaptive simulation approach provides a scalable and data-efficient pathway for improving agent capabilities, which is crucial for state space reasoning and planning.

**Key Connections to Your Query:**
- Dynamic environment simulation for adaptive learning
- Difficulty-aligned curriculum for agent improvement
- Scalable co-evolution framework for agent-environment interaction

**Potential Value:**

The researcher can gain critical insights into adaptive simulation techniques, curriculum design for agent training, and scalable methods for improving agent performance in dynamic environments. These ideas can directly inform the development of world models for verifiable agentic systems.

---

## Paper 39: Does It Tie Out? Towards Autonomous Legal Agents in Venture Capital

**Relevance Score:** 9/10

**Paper ID:** 2512.18658

**Authors:** Pierre Colombo, Malik Boudiaf, Allyn Sweet, Michael Desa, Hongxi Wang (and 2 more)

**Institutions:** Equall

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.18658)
- [arXiv](https://arxiv.org/abs/2512.18658)

**Abstract:**

Before closing venture capital financing rounds, lawyers conduct diligence that includes tying out the capitalization table: verifying that every security (for example, shares, options, warrants) and issuance term (for example, vesting schedules, acceleration triggers, transfer restrictions) is supported by large sets of underlying legal documentation. While LLMs continue to improve on legal benchmarks, specialized legal workflows, such as capitalization tie-out, remain out of reach even for strong agentic systems. The task requires multi-document reasoning, strict evidence traceability, and deterministic outputs that current approaches fail to reliably deliver. We characterize capitalization tie-out as an instance of a real-world benchmark for legal AI, analyze and compare the performance of existing agentic systems, and propose a world model architecture toward tie-out automation-and more broadly as a foundation for applied legal intelligence.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it explicitly discusses world model architectures for autonomous legal agents, emphasizing multi-document reasoning, strict evidence traceability, and deterministic outputs. These aspects align closely with the user's query on verifiable agentic systems and predictive reasoning. The proposed world model architecture for legal intelligence could serve as a foundation for designing systems that verify and predict action outcomes in other domains, such as reinforcement learning agents.

**Key Connections to Your Query:**
- World model architecture
- Evidence traceability
- Deterministic outputs

**Potential Value:**

The researcher can gain insights into designing world models that emphasize verification and deterministic reasoning, which are critical for agentic systems in reinforcement learning and planning tasks.

---

## Paper 40: Active Intelligence in Video Avatars via Closed-loop World Modeling

**Relevance Score:** 9/10

**Paper ID:** 2512.20615

**Authors:** Xuanhua He, Tianyu Yang, Ke Cao, Ruiqi Wu, Cheng Meng (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.20615)
- [arXiv](https://arxiv.org/abs/2512.20615)

**Abstract:**

Current video avatar generation methods excel at identity preservation and motion alignment but lack genuine agency, they cannot autonomously pursue long-term goals through adaptive environmental interaction. We address this by introducing L-IVA (Long-horizon Interactive Visual Avatar), a task and benchmark for evaluating goal-directed planning in stochastic generative environments, and ORCA (Online Reasoning and Cognitive Architecture), the first framework enabling active intelligence in video avatars. ORCA embodies Internal World Model (IWM) capabilities through two key innovations: (1) a closed-loop OTAR cycle (Observe-Think-Act-Reflect) that maintains robust state tracking under generative uncertainty by continuously verifying predicted outcomes against actual generations, and (2) a hierarchical dual-system architecture where System 2 performs strategic reasoning with state prediction while System 1 translates abstract plans into precise, model-specific action captions. By formulating avatar control as a POMDP and implementing continuous belief updating with outcome verification, ORCA enables autonomous multi-step task completion in open-domain scenarios. Extensive experiments demonstrate that ORCA significantly outperforms open-loop and non-reflective baselines in task success rate and behavioral coherence, validating our IWM-inspired design for advancing video avatar intelligence from passive animation to active, goal-oriented behavior.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the development of agentic systems with world models and planning capabilities. The proposed ORCA framework incorporates an Internal World Model (IWM) with a closed-loop OTAR cycle (Observe-Think-Act-Reflect), which aligns closely with the user's query on verifiable agentic systems and state space reasoning. The use of hierarchical dual-system architecture and belief updating mechanisms for outcome verification provides critical insights into designing systems that can predict and verify action outcomes. The formulation of avatar control as a POMDP and the focus on goal-directed planning in stochastic environments are directly applicable to the user's research interests.

**Key Connections to Your Query:**
- Internal World Model (IWM)
- Closed-loop OTAR cycle
- Outcome verification mechanisms
- State space reasoning and planning

**Potential Value:**

The researcher can gain valuable insights into implementing verifiable agentic systems, leveraging hierarchical architectures for reasoning, and designing robust planning mechanisms in uncertain environments.

---

## Paper 41: From Word to World: Can Large Language Models be Implicit Text-based World Models?

**Relevance Score:** 9/10

**Paper ID:** 2512.18832

**Authors:** Yixia Li, Hongru Wang, Jiahao Qiu, Zhenfei Yin, Dongdong Zhang (and 6 more)

**Institutions:** EdinburghNLP - Natural Language Processing Group at the University of Edinburgh

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.18832)
- [arXiv](https://arxiv.org/abs/2512.18832)
- [GitHub](https://github.com/X1AOX1A/Word2World) (⭐ 30 stars)

**Abstract:**

Agentic reinforcement learning increasingly relies on experience-driven scaling, yet real-world environments remain non-adaptive, limited in coverage, and difficult to scale. World models offer a potential way to improve learning efficiency through simulated experience, but it remains unclear whether large language models can reliably serve this role and under what conditions they meaningfully benefit agents. We study these questions in text-based environments, which provide a controlled setting to reinterpret language modeling as next-state prediction under interaction. We introduce a three-level framework for evaluating LLM-based world models: (i) fidelity and consistency, (ii) scalability and robustness, and (iii) agent utility. Across five representative environments, we find that sufficiently trained world models maintain coherent latent state, scale predictably with data and model size, and improve agent performance via action verification, synthetic trajectory generation, and warm-starting reinforcement learning. Meanwhile, these gains depend critically on behavioral coverage and environment complexity, delineating clear boundry on when world modeling effectively supports agent learning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the user's query by exploring the use of large language models as text-based world models for agentic reinforcement learning. It evaluates world models in terms of fidelity, scalability, and agent utility, and demonstrates their role in action verification and synthetic trajectory generation. The framework and findings are highly relevant for understanding how world models can support reasoning and planning in agentic systems.

**Key Connections to Your Query:**
- World models for agentic systems
- Action verification and synthetic trajectory generation
- Evaluation framework for world models

**Potential Value:**

The researcher can gain critical insights into the conditions under which world models improve agent performance, as well as methods for evaluating and leveraging them in reinforcement learning contexts.

---

## Paper 42: Dream-VL & Dream-VLA: Open Vision-Language and Vision-Language-Action Models with Diffusion Language Model Backbone

**Relevance Score:** 9/10

**Paper ID:** 2512.22615

**Authors:** Jiacheng Ye, Shansan Gong, Jiahui Gao, Junming Fan, Shuang Wu (and 4 more)

**Institutions:** The University of Hong Kong

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.22615)
- [arXiv](https://arxiv.org/abs/2512.22615)
- [GitHub](https://github.com/DreamLM/Dream-VLX) (⭐ 80 stars)

**Abstract:**

While autoregressive Large Vision-Language Models (VLMs) have achieved remarkable success, their sequential generation often limits their efficacy in complex visual planning and dynamic robotic control. In this work, we investigate the potential of constructing Vision-Language Models upon diffusion-based large language models (dLLMs) to overcome these limitations. We introduce Dream-VL, an open diffusion-based VLM (dVLM) that achieves state-of-the-art performance among previous dVLMs. Dream-VL is comparable to top-tier AR-based VLMs trained on open data on various benchmarks but exhibits superior potential when applied to visual planning tasks. Building upon Dream-VL, we introduce Dream-VLA, a dLLM-based Vision-Language-Action model (dVLA) developed through continuous pre-training on open robotic datasets. We demonstrate that the natively bidirectional nature of this diffusion backbone serves as a superior foundation for VLA tasks, inherently suited for action chunking and parallel generation, leading to significantly faster convergence in downstream fine-tuning. Dream-VLA achieves top-tier performance of 97.2% average success rate on LIBERO, 71.4% overall average on SimplerEnv-Bridge, and 60.5% overall average on SimplerEnv-Fractal, surpassing leading models such as π_0 and GR00T-N1. We also validate that dVLMs surpass AR baselines on downstream tasks across different training objectives. We release both Dream-VL and Dream-VLA to facilitate further research in the community.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the construction of vision-language-action models using diffusion-based large language models, with applications in visual planning and robotic control. It introduces Dream-VLA, which leverages bidirectional diffusion backbones for action chunking and parallel generation, aligning closely with the query's focus on state space reasoning, planning, and model-based reinforcement learning. The techniques and insights provided are highly relevant for developing verifiable agentic systems that predict and verify action outcomes.

**Key Connections to Your Query:**
- Diffusion-based models for visual planning
- Action chunking and parallel generation
- Applications in robotic control and planning

**Potential Value:**

The researcher can gain critical insights into how diffusion-based models can be utilized for state space reasoning, planning, and action verification, directly advancing the query's objectives.

---

## Paper 43: SurgWorld: Learning Surgical Robot Policies from Videos via World Modeling

**Relevance Score:** 9/10

**Paper ID:** 2512.23162

**Authors:** Yufan He, Pengfei Guo, Mengya Xu, Zhaoshuo Li, Andriy Myronenko (and 9 more)

**Institutions:** NVIDIA

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23162)
- [arXiv](https://arxiv.org/abs/2512.23162)

**Abstract:**

Data scarcity remains a fundamental barrier to achieving fully autonomous surgical robots. While large scale vision language action (VLA) models have shown impressive generalization in household and industrial manipulation by leveraging paired video action data from diverse domains, surgical robotics suffers from the paucity of datasets that include both visual observations and accurate robot kinematics. In contrast, vast corpora of surgical videos exist, but they lack corresponding action labels, preventing direct application of imitation learning or VLA training. In this work, we aim to alleviate this problem by learning policy models from SurgWorld, a world model designed for surgical physical AI. We curated the Surgical Action Text Alignment (SATA) dataset with detailed action description specifically for surgical robots. Then we built SurgeWorld based on the most advanced physical AI world model and SATA. It's able to generate diverse, generalizable and realistic surgery videos. We are also the first to use an inverse dynamics model to infer pseudokinematics from synthetic surgical videos, producing synthetic paired video action data. We demonstrate that a surgical VLA policy trained with these augmented data significantly outperforms models trained only on real demonstrations on a real surgical robot platform. Our approach offers a scalable path toward autonomous surgical skill acquisition by leveraging the abundance of unlabeled surgical video and generative world modeling, thus opening the door to generalizable and data efficient surgical robot policies.

### 🎯 Relevance Analysis

**Reasoning:**

SurgWorld is highly relevant as it directly addresses world modeling for policy learning, which aligns with the user's query. The use of synthetic paired video action data and inverse dynamics models to infer pseudokinematics provides critical insights into leveraging world models for reasoning and planning. The paper also demonstrates how world models can be used to predict and verify action outcomes in a specific domain, making it a strong match for the query.

**Key Connections to Your Query:**
- World modeling for policy learning
- Inverse dynamics for action outcome prediction
- Synthetic data generation for scalable learning

**Potential Value:**

The researcher can gain valuable insights into building and leveraging world models for verifiable agentic systems, particularly in domains with data scarcity. The methods for generating synthetic paired data and inferring pseudokinematics could be adapted to other applications.

---

## Paper 44: Robo-Dopamine: General Process Reward Modeling for High-Precision Robotic Manipulation

**Relevance Score:** 9/10

**Paper ID:** 2512.23703

**Authors:** Huajie Tan, Sixiang Chen, Yijie Xu, Zixiao Wang, Yuheng Ji (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23703)
- [arXiv](https://arxiv.org/abs/2512.23703)
- [GitHub](https://github.com/FlagOpen/Robo-Dopamine) (⭐ 126 stars)

**Abstract:**

The primary obstacle for applying reinforcement learning (RL) to real-world robotics is the design of effective reward functions. While recently learning-based Process Reward Models (PRMs) are a promising direction, they are often hindered by two fundamental limitations: their reward models lack step-aware understanding and rely on single-view perception, leading to unreliable assessments of fine-grained manipulation progress; and their reward shaping procedures are theoretically unsound, often inducing a semantic trap that misguides policy optimization. To address these, we introduce Dopamine-Reward, a novel reward modeling method for learning a general-purpose, step-aware process reward model from multi-view inputs. At its core is our General Reward Model (GRM), trained on a vast 3,400+ hour dataset, which leverages Step-wise Reward Discretization for structural understanding and Multi-Perspective Reward Fusion to overcome perceptual limitations. Building upon Dopamine-Reward, we propose Dopamine-RL, a robust policy learning framework that employs a theoretically-sound Policy-Invariant Reward Shaping method, which enables the agent to leverage dense rewards for efficient self-improvement without altering the optimal policy, thereby fundamentally avoiding the semantic trap. Extensive experiments across diverse simulated and real-world tasks validate our approach. GRM achieves state-of-the-art accuracy in reward assessment, and Dopamine-RL built on GRM significantly improves policy learning efficiency. For instance, after GRM is adapted to a new task in a one-shot manner from a single expert trajectory, the resulting reward model enables Dopamine-RL to improve the policy from near-zero to 95% success with only 150 online rollouts (approximately 1 hour of real robot interaction), while retaining strong generalization across tasks. Project website: https://robo-dopamine.github.io

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reinforcement learning in robotic systems, focusing on reward modeling and policy optimization. The introduction of Dopamine-Reward and Dopamine-RL frameworks aligns closely with the user's interest in model-based reinforcement learning agents that use world models to predict and verify action outcomes. The paper's emphasis on step-aware understanding, multi-view inputs, and theoretically sound reward shaping provides critical insights into designing verifiable agentic systems capable of reasoning and planning in complex environments.

**Key Connections to Your Query:**
- Step-aware reward modeling for fine-grained manipulation
- Multi-perspective inputs for robust assessments
- Policy-invariant reward shaping for efficient learning

**Potential Value:**

The researcher can learn advanced techniques for reward modeling and policy optimization, which are directly applicable to building verifiable agentic systems with predictive capabilities.

---

## Paper 45: Evaluating Parameter Efficient Methods for RLVR

**Relevance Score:** 9/10

**Paper ID:** 2512.23165

**Authors:** Qingyu Yin, Yulun Wu, Zhennan Shen, Sunbowen Li, Zhilin Wang (and 4 more)

**Institutions:** Zhejiang University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23165)
- [arXiv](https://arxiv.org/abs/2512.23165)

**Abstract:**

We systematically evaluate Parameter-Efficient Fine-Tuning (PEFT) methods under the paradigm of Reinforcement Learning with Verifiable Rewards (RLVR). RLVR incentivizes language models to enhance their reasoning capabilities through verifiable feedback; however, while methods like LoRA are commonly used, the optimal PEFT architecture for RLVR remains unidentified. In this work, we conduct the first comprehensive evaluation of over 12 PEFT methodologies across the DeepSeek-R1-Distill families on mathematical reasoning benchmarks. Our empirical results challenge the default adoption of standard LoRA with three main findings. First, we demonstrate that structural variants, such as DoRA, AdaLoRA, and MiSS, consistently outperform LoRA. Second, we uncover a spectral collapse phenomenon in SVD-informed initialization strategies (e.g., PiSSA, MiLoRA), attributing their failure to a fundamental misalignment between principal-component updates and RL optimization. Furthermore, our ablations reveal that extreme parameter reduction (e.g., VeRA, Rank-1) severely bottlenecks reasoning capacity. We further conduct ablation studies and scaling experiments to validate our findings. This work provides a definitive guide for advocating for more exploration for parameter-efficient RL methods.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it evaluates parameter-efficient methods for Reinforcement Learning with Verifiable Rewards (RLVR), which aligns closely with the user's query on model-based reinforcement learning agents that use world models for verification and prediction. The systematic evaluation of PEFT methods and insights into reasoning capabilities, optimization challenges, and ablation studies provide critical frameworks and methodologies for enhancing agentic systems. The findings on structural variants and parameter reduction bottlenecks are particularly valuable for designing verifiable systems.

**Key Connections to Your Query:**
- Reinforcement Learning with Verifiable Rewards (RLVR)
- Parameter-efficient fine-tuning methods
- Reasoning capabilities and optimization challenges

**Potential Value:**

The researcher can leverage the findings to improve reasoning and verification mechanisms in world models, adapt PEFT methods, and address optimization challenges in agentic systems.

---

## Paper 46: Emu3.5: Native Multimodal Models are World Learners

**Relevance Score:** 9/10

**Paper ID:** 2510.26583

**Authors:** Yufeng Cui, Honghao Chen, Haoge Deng, Xu Huang, Xinghang Li (and 18 more)

**Institutions:** Beijing Academy of Artificial Intelligence

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.26583)
- [arXiv](https://arxiv.org/abs/2510.26583)
- [GitHub](https://github.com/baaivision/Emu3.5) (⭐ 1394 stars)

**Abstract:**

We introduce Emu3.5, a large-scale multimodal world model that natively
predicts the next state across vision and language. Emu3.5 is pre-trained
end-to-end with a unified next-token prediction objective on a corpus of
vision-language interleaved data containing over 10 trillion tokens, primarily
derived from sequential frames and transcripts of internet videos. The model
naturally accepts interleaved vision-language inputs and generates interleaved
vision-language outputs. Emu3.5 is further post-trained with large-scale
reinforcement learning to enhance multimodal reasoning and generation. To
improve inference efficiency, we propose Discrete Diffusion Adaptation (DiDA),
which converts token-by-token decoding into bidirectional parallel prediction,
accelerating per-image inference by about 20x without sacrificing performance.
Emu3.5 exhibits strong native multimodal capabilities, including long-horizon
vision-language generation, any-to-image (X2I) generation, and complex
text-rich image generation. It also exhibits generalizable world-modeling
abilities, enabling spatiotemporally consistent world exploration and
open-world embodied manipulation across diverse scenarios and tasks. For
comparison, Emu3.5 achieves performance comparable to Gemini 2.5 Flash Image
(Nano Banana) on image generation and editing tasks and demonstrates superior
results on a suite of interleaved generation tasks. We open-source Emu3.5 at
https://github.com/baaivision/Emu3.5 to support community research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Emu3.5, a multimodal world model capable of spatiotemporal reasoning and consistent world exploration. The model's ability to predict next states across vision and language aligns closely with the query's focus on world models for state space reasoning and planning. Additionally, the reinforcement learning post-training and discrete diffusion adaptation methods provide valuable insights into improving inference efficiency and multimodal reasoning, which are critical for model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Multimodal world modeling with spatiotemporal reasoning
- Reinforcement learning post-training for enhanced reasoning
- Discrete diffusion adaptation for efficient inference

**Potential Value:**

The researcher can gain insights into designing world models that integrate multimodal inputs and outputs, as well as methods for improving reasoning and planning efficiency in agentic systems.

---

## Paper 47: The Era of Agentic Organization: Learning to Organize with Language
  Models

**Relevance Score:** 9/10

**Paper ID:** 2510.26658

**Authors:** Zewen Chi, Li Dong, Qingxiu Dong, Yaru Hao, Xun Wu (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.26658)
- [arXiv](https://arxiv.org/abs/2510.26658)

**Abstract:**

We envision a new era of AI, termed agentic organization, where agents solve
complex problems by working collaboratively and concurrently, enabling outcomes
beyond individual intelligence. To realize this vision, we introduce
asynchronous thinking (AsyncThink) as a new paradigm of reasoning with large
language models, which organizes the internal thinking process into
concurrently executable structures. Specifically, we propose a thinking
protocol where an organizer dynamically assigns sub-queries to workers, merges
intermediate knowledge, and produces coherent solutions. More importantly, the
thinking structure in this protocol can be further optimized through
reinforcement learning. Experiments demonstrate that AsyncThink achieves 28%
lower inference latency compared to parallel thinking while improving accuracy
on mathematical reasoning. Moreover, AsyncThink generalizes its learned
asynchronous thinking capabilities, effectively tackling unseen tasks without
additional training.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces a novel paradigm for reasoning with large language models, emphasizing collaborative and concurrent problem-solving through asynchronous thinking. The proposed AsyncThink protocol, which dynamically organizes reasoning processes and optimizes them via reinforcement learning, aligns closely with the query's focus on agentic systems, state space reasoning, and planning. The concept of organizing internal thinking structures and optimizing them for coherence and efficiency is highly relevant for designing verifiable world models capable of predicting and verifying action outcomes.

**Key Connections to Your Query:**
- Introduction of asynchronous thinking for collaborative reasoning
- Optimization of reasoning structures through reinforcement learning
- Dynamic organization of reasoning processes

**Potential Value:**

The researcher can leverage the AsyncThink protocol to design agentic systems that dynamically organize reasoning and planning processes. The reinforcement learning optimization techniques and the emphasis on coherence and efficiency could directly inform the development of verifiable world models for model-based reinforcement learning agents.

---

## Paper 48: π_RL: Online RL Fine-tuning for Flow-based
  Vision-Language-Action Models

**Relevance Score:** 9/10

**Paper ID:** 2510.25889

**Authors:** Kang Chen, Zhihao Liu, Tonghe Zhang, Zhen Guo, Si Xu (and 8 more)

**Institutions:** RLinf

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.25889)
- [arXiv](https://arxiv.org/abs/2510.25889)

**Abstract:**

Vision-Language-Action (VLA) models enable robots to understand and perform
complex tasks from multimodal input. Although recent work explores using
reinforcement learning (RL) to automate the laborious data collection process
in scaling supervised fine-tuning (SFT), applying large-scale RL to flow-based
VLAs (e.g., pi_0, pi_{0.5}) remains challenging due to intractable action
log-likelihoods from iterative denoising.
  We address this challenge with pi_{RL}, an open-source framework
for training flow-based VLAs in parallel simulation. pi_{RL}
implements two RL algorithms: (1) {Flow-Noise} models the denoising process as
a discrete-time MDP with a learnable noise network for exact log-likelihood
computation. (2) {Flow-SDE} integrates denoising with agent-environment
interaction, formulating a two-layer MDP that employs ODE-to-SDE conversion for
efficient RL exploration.
  We evaluate pi_{RL} on LIBERO and ManiSkill benchmarks. On LIBERO,
pi_{RL} boosts few-shot SFT models pi_0 and pi_{0.5} from 57.6%
to 97.6% and from 77.1% to 98.3%, respectively. In ManiSkill, we train
pi_{RL} in 320 parallel environments, improving pi_0 from 41.6% to
85.7% and pi_{0.5} from 40.0% to 84.8% across 4352 pick-and-place tasks,
demonstrating scalable multitask RL under heterogeneous simulation.
  Overall, pi_{RL} achieves significant performance gains and
stronger generalization over SFT-models, validating the effectiveness of online
RL for flow-based VLAs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reinforcement learning for Vision-Language-Action models, which aligns closely with the user's query. The introduction of pi_RL, a framework for fine-tuning flow-based VLAs using RL, demonstrates scalable multitask RL and efficient exploration strategies. The methods for modeling denoising as a discrete-time MDP and integrating agent-environment interaction via SDEs are highly relevant for designing model-based RL agents that use world models for reasoning and planning. The paper also provides benchmarks and performance improvements, which could be valuable for evaluating similar systems.

**Key Connections to Your Query:**
- Flow-based RL for Vision-Language-Action models
- Scalable multitask RL under heterogeneous simulation
- Two-layer MDP formulation for efficient exploration

**Potential Value:**

The researcher can learn advanced RL techniques for agentic systems, including methods for modeling denoising processes and integrating agent-environment interactions, which are directly applicable to world models for reasoning and planning.

---

## Paper 49: MR-Align: Meta-Reasoning Informed Factuality Alignment for Large
  Reasoning Models

**Relevance Score:** 9/10

**Paper ID:** 2510.24794

**Authors:** Xinming Wang, Jian Xu, Bin Yu, Sheng Lian, Hongzhu Yi (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24794)
- [arXiv](https://arxiv.org/abs/2510.24794)
- [GitHub](https://github.com/gudehhh666/MR-ALIGN) (⭐ 3 stars)

**Abstract:**

Large reasoning models (LRMs) show strong capabilities in complex reasoning,
yet their marginal gains on evidence-dependent factual questions are limited.
We find this limitation is partially attributable to a reasoning-answer hit
gap, where the model identifies the correct facts during reasoning but fails to
incorporate them into the final response, thereby reducing factual fidelity. To
address this issue, we propose MR-ALIGN, a Meta-Reasoning informed alignment
framework that enhances factuality without relying on external verifiers.
MR-ALIGN quantifies state transition probabilities along the model's thinking
process and constructs a transition-aware implicit reward that reinforces
beneficial reasoning patterns while suppressing defective ones at the atomic
thinking segments. This re-weighting reshapes token-level signals into
probability-aware segment scores, encouraging coherent reasoning trajectories
that are more conducive to factual correctness. Empirical evaluations across
four factual QA datasets and one long-form factuality benchmark show that
MR-ALIGN consistently improves accuracy and truthfulness while reducing
misleading reasoning. These results highlight that aligning the reasoning
process itself, rather than merely the outputs, is pivotal for advancing
factuality in LRMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it focuses on aligning reasoning processes in large reasoning models to improve factuality and coherence. The proposed MR-ALIGN framework, which quantifies state transitions and reinforces beneficial reasoning patterns, aligns closely with the user's query on verifiable agentic systems and state space reasoning. The methodology for reshaping token-level signals into coherent reasoning trajectories could directly inform the development of world models capable of verifying and predicting action outcomes in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- State transition probabilities align with state space reasoning in agentic systems.
- Implicit reward mechanisms could inspire verification processes in world models.

**Potential Value:**

The researcher could adapt the MR-ALIGN framework to enhance the reasoning and planning capabilities of world models, particularly for ensuring coherence and factuality in action predictions and outcomes verification.

---

## Paper 50: VeriCoT: Neuro-symbolic Chain-of-Thought Validation via Logical
  Consistency Checks

**Relevance Score:** 9/10

**Paper ID:** 2511.04662

**Authors:** Yu Feng, Nathaniel Weir, Kaj Bostrom, Sam Bayless, Darion Cassel (and 3 more)

**Institutions:** Amazon Web Services

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.04662)
- [arXiv](https://arxiv.org/abs/2511.04662)

**Abstract:**

LLMs can perform multi-step reasoning through Chain-of-Thought (CoT), but
they cannot reliably verify their own logic. Even when they reach correct
answers, the underlying reasoning may be flawed, undermining trust in
high-stakes scenarios. To mitigate this issue, we introduce VeriCoT, a
neuro-symbolic method that extracts and verifies formal logical arguments from
CoT reasoning. VeriCoT formalizes each CoT reasoning step into first-order
logic and identifies premises that ground the argument in source context,
commonsense knowledge, or prior reasoning steps. The symbolic representation
enables automated solvers to verify logical validity while the NL premises
allow humans and systems to identify ungrounded or fallacious reasoning steps.
Experiments on the ProofWriter, LegalBench, and BioASQ datasets show VeriCoT
effectively identifies flawed reasoning, and serves as a strong predictor of
final answer correctness. We also leverage VeriCoT's verification signal for
(1) inference-time self-reflection, (2) supervised fine-tuning (SFT) on
VeriCoT-distilled datasets and (3) preference fine-tuning (PFT) with direct
preference optimization (DPO) using verification-based pairwise rewards,
further improving reasoning validity and accuracy.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces VeriCoT, a neuro-symbolic method for validating reasoning via logical consistency checks. The focus on verification of reasoning steps aligns directly with the query's interest in verifiable agentic systems. The use of first-order logic to formalize reasoning and automated solvers to verify logical validity provides a robust framework for ensuring the reliability of model-based reasoning and planning. Additionally, the paper explores inference-time self-reflection and fine-tuning methods, which could be adapted for verifying and predicting action outcomes in world models.

**Key Connections to Your Query:**
- Verification of reasoning via logical consistency checks
- Neuro-symbolic methods for reasoning validation
- Inference-time self-reflection and fine-tuning techniques

**Potential Value:**

The researcher could use VeriCoT's neuro-symbolic approach to enhance the reliability and verifiability of reasoning in agentic systems, ensuring robust planning and prediction of action outcomes.

---

## Paper 51: Reasoning with Confidence: Efficient Verification of LLM Reasoning Steps
  via Uncertainty Heads

**Relevance Score:** 9/10

**Paper ID:** 2511.06209

**Authors:** Jingwei Ni, Ekaterina Fadeeva, Tianyi Wu, Mubashara Akhtar, Jiaheng Zhang (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.06209)
- [arXiv](https://arxiv.org/abs/2511.06209)

**Abstract:**

Solving complex tasks usually requires LLMs to generate long multi-step
reasoning chains. Previous work has shown that verifying the correctness of
individual reasoning steps can further improve the performance and efficiency
of LLMs on such tasks and enhance solution interpretability. However, existing
verification approaches, such as Process Reward Models (PRMs), are either
computationally expensive, limited to specific domains, or require large-scale
human or model-generated annotations. Thus, we propose a lightweight
alternative for step-level reasoning verification based on data-driven
uncertainty scores. We train transformer-based uncertainty quantification heads
(UHeads) that use the internal states of a frozen LLM to estimate the
uncertainty of its reasoning steps during generation. The approach is fully
automatic: target labels are generated either by another larger LLM (e.g.,
DeepSeek R1) or in a self-supervised manner by the original model itself.
UHeads are both effective and lightweight, containing less than 10M parameters.
Across multiple domains, including mathematics, planning, and general knowledge
question answering, they match or even surpass the performance of PRMs that are
up to 810x larger. Our findings suggest that the internal states of LLMs encode
their uncertainty and can serve as reliable signals for reasoning verification,
offering a promising direction toward scalable and generalizable introspective
LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning verification, a critical aspect of the user's query. It proposes a lightweight method for verifying reasoning steps in large language models using uncertainty quantification heads (UHeads). The focus on scalable and generalizable verification aligns closely with the need for verifiable agentic systems that predict and verify action outcomes. Additionally, the application of uncertainty scores for reasoning verification could be adapted for state space reasoning and planning in model-based reinforcement learning agents. The paper also explores domains such as mathematics and planning, which are directly relevant to the user's interest in state space reasoning.

**Key Connections to Your Query:**
- Verification of reasoning steps aligns with the need for verifiable agentic systems
- Uncertainty quantification methods could be adapted for state space reasoning and planning
- Focus on scalable and generalizable verification supports robust agentic system design

**Potential Value:**

The researcher could learn how to implement lightweight, scalable verification mechanisms for reasoning steps, which are critical for building reliable agentic systems. The uncertainty-based approach could also inspire new methods for predicting and verifying action outcomes in model-based reinforcement learning.

---

## Paper 52: Beyond Fact Retrieval: Episodic Memory for RAG with Generative Semantic Workspaces

**Relevance Score:** 9/10

**Paper ID:** 2511.07587

**Authors:** Shreyas Rajesh, Pavan Holur, Chenda Duan, David Chong, Vwani Roychowdhury

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.07587)
- [arXiv](https://arxiv.org/abs/2511.07587)

**Abstract:**

Large Language Models (LLMs) face fundamental challenges in long-context reasoning: many documents exceed their finite context windows, while performance on texts that do fit degrades with sequence length, necessitating their augmentation with external memory frameworks. Current solutions, which have evolved from retrieval using semantic embeddings to more sophisticated structured knowledge graphs representations for improved sense-making and associativity, are tailored for fact-based retrieval and fail to build the space-time-anchored narrative representations required for tracking entities through episodic events. To bridge this gap, we propose the Generative Semantic Workspace (GSW), a neuro-inspired generative memory framework that builds structured, interpretable representations of evolving situations, enabling LLMs to reason over evolving roles, actions, and spatiotemporal contexts. Our framework comprises an Operator, which maps incoming observations to intermediate semantic structures, and a Reconciler, which integrates these into a persistent workspace that enforces temporal, spatial, and logical coherence. On the Episodic Memory Benchmark (EpBench) huet_episodic_2025 comprising corpora ranging from 100k to 1M tokens in length, GSW outperforms existing RAG based baselines by up to 20\%. Furthermore, GSW is highly efficient, reducing query-time context tokens by 51\% compared to the next most token-efficient baseline, reducing inference time costs considerably. More broadly, GSW offers a concrete blueprint for endowing LLMs with human-like episodic memory, paving the way for more capable agents that can reason over long horizons.

### 🎯 Relevance Analysis

**Reasoning:**

This paper proposes the Generative Semantic Workspace (GSW), a neuro-inspired framework for episodic memory in large language models. The structured representations of evolving situations, roles, actions, and spatiotemporal contexts directly align with the user's interest in world models for state-space reasoning and planning. The framework's ability to enforce temporal, spatial, and logical coherence is highly relevant for verifying and predicting action outcomes in agentic systems. Furthermore, the paper's focus on efficient memory frameworks and reasoning over long contexts provides critical insights for designing robust world models.

**Key Connections to Your Query:**
- Structured representations for evolving situations
- Temporal, spatial, and logical coherence
- Efficient memory frameworks for reasoning

**Potential Value:**

The researcher can leverage the GSW framework to develop world models that integrate episodic memory and structured reasoning. The techniques for enforcing coherence and reducing inference costs are particularly valuable for creating verifiable agentic systems.

---

## Paper 53: TimeSearch-R: Adaptive Temporal Search for Long-Form Video Understanding via Self-Verification Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2511.05489

**Authors:** Junwen Pan, Qizhe Zhang, Rui Zhang, Ming Lu, Xin Wan (and 3 more)

**Institutions:** ByteDance

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.05489)
- [arXiv](https://arxiv.org/abs/2511.05489)
- [GitHub](https://github.com/Time-Search/TimeSearch-R) (⭐ 19 stars)

**Abstract:**

Temporal search aims to identify a minimal set of relevant frames from tens of thousands based on a given query, serving as a foundation for accurate long-form video understanding. Existing works attempt to progressively narrow the search space. However, these approaches typically rely on a hand-crafted search process, lacking end-to-end optimization for learning optimal search strategies. In this paper, we propose TimeSearch-R, which reformulates temporal search as interleaved text-video thinking, seamlessly integrating searching video clips into the reasoning process through reinforcement learning (RL). However, applying RL training methods, such as Group Relative Policy Optimization (GRPO), to video reasoning can result in unsupervised intermediate search decisions. This leads to insufficient exploration of the video content and inconsistent logical reasoning. To address these issues, we introduce GRPO with Completeness Self-Verification (GRPO-CSV), which gathers searched video frames from the interleaved reasoning process and utilizes the same policy model to verify the adequacy of searched frames, thereby improving the completeness of video reasoning. Additionally, we construct datasets specifically designed for the SFT cold-start and RL training of GRPO-CSV, filtering out samples with weak temporal dependencies to enhance task difficulty and improve temporal search capabilities. Extensive experiments demonstrate that TimeSearch-R achieves significant improvements on temporal search benchmarks such as Haystack-LVBench and Haystack-Ego4D, as well as long-form video understanding benchmarks like VideoMME and MLVU. Notably, TimeSearch-R establishes a new state-of-the-art on LongVideoBench with 4.1% improvement over the base model Qwen2.5-VL and 2.0% over the advanced video reasoning model Video-R1. Our code is available at https://github.com/Time-Search/TimeSearch-R.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it proposes TimeSearch-R, a reinforcement learning-based framework for temporal search and reasoning in long-form videos. The use of self-verification mechanisms to ensure completeness in reasoning aligns closely with the query's focus on verifiable agentic systems. Additionally, the integration of interleaved reasoning and planning through reinforcement learning provides direct methodological value for designing model-based agents that predict and verify action outcomes. The paper's emphasis on optimizing search strategies and logical reasoning within a state space is particularly applicable to the query domain.

**Key Connections to Your Query:**
- Self-verification mechanisms for reasoning
- Reinforcement learning for interleaved planning and reasoning
- Optimization of search strategies within state spaces

**Potential Value:**

The researcher can directly apply the self-verification reinforcement learning approach to develop world models that verify and predict action outcomes. The paper also offers insights into constructing datasets for training agents in complex reasoning tasks.

---

## Paper 54: WMPO: World Model-based Policy Optimization for Vision-Language-Action Models

**Relevance Score:** 9/10

**Paper ID:** 2511.09515

**Authors:** Fangqi Zhu, Zhengyang Yan, Zicong Hong, Quanxin Shou, Xiao Ma (and 1 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.09515)
- [arXiv](https://arxiv.org/abs/2511.09515)
- [GitHub](https://github.com/WM-PO/WMPO) (⭐ 95 stars)

**Abstract:**

Vision-Language-Action (VLA) models have shown strong potential for general-purpose robotic manipulation, but their reliance on expert demonstrations limits their ability to learn from failures and perform self-corrections. Reinforcement learning (RL) addresses these through self-improving interactions with the physical environment, but suffers from high sample complexity on real robots. We introduce World-Model-based Policy Optimization (WMPO), a principled framework for on-policy VLA RL without interacting with the real environment. In contrast to widely used latent world models, WMPO focuses on pixel-based predictions that align the "imagined" trajectories with the VLA features pretrained with web-scale images. Crucially, WMPO enables the policy to perform on-policy GRPO that provides stronger performance than the often-used off-policy methods. Extensive experiments in both simulation and real-robot settings demonstrate that WMPO (i) substantially improves sample efficiency, (ii) achieves stronger overall performance, (iii) exhibits emergent behaviors such as self-correction, and (iv) demonstrates robust generalization and lifelong learning capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses world models for policy optimization in vision-language-action models, which aligns closely with the user's query. WMPO leverages world models to predict and optimize action outcomes, demonstrating improved sample efficiency, self-correction, and generalization. The focus on pixel-based predictions and alignment with pretrained features offers valuable insights for designing verifiable agentic systems with state space reasoning and planning.

**Key Connections to Your Query:**
- World-model-based policy optimization
- Pixel-based predictions aligned with pretrained features
- Improved sample efficiency and self-correction

**Potential Value:**

The researcher can learn about WMPO's framework for leveraging world models to optimize policies, as well as techniques for aligning imagined trajectories with pretrained features. This paper provides critical insights into designing robust and verifiable agentic systems.

---

## Paper 55: PAN: A World Model for General, Interactable, and Long-Horizon World Simulation

**Relevance Score:** 9/10

**Paper ID:** 2511.09057

**Authors:** PAN Team, Jiannan Xiang, Yi Gu, Zihan Liu, Zeyu Feng (and 29 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.09057)
- [arXiv](https://arxiv.org/abs/2511.09057)

**Abstract:**

A world model enables an intelligent agent to imagine, predict, and reason about how the world evolves in response to its actions, and accordingly to plan and strategize. While recent video generation models produce realistic visual sequences, they typically operate in the prompt-to-full-video manner without causal control, interactivity, or long-horizon consistency required for purposeful reasoning. Existing world modeling efforts, on the other hand, often focus on restricted domains (e.g., physical, game, or 3D-scene dynamics) with limited depth and controllability, and struggle to generalize across diverse environments and interaction formats. In this work, we introduce PAN, a general, interactable, and long-horizon world model that predicts future world states through high-quality video simulation conditioned on history and natural language actions. PAN employs the Generative Latent Prediction (GLP) architecture that combines an autoregressive latent dynamics backbone based on a large language model (LLM), which grounds simulation in extensive text-based knowledge and enables conditioning on language-specified actions, with a video diffusion decoder that reconstructs perceptually detailed and temporally coherent visual observations, to achieve a unification between latent space reasoning (imagination) and realizable world dynamics (reality). Trained on large-scale video-action pairs spanning diverse domains, PAN supports open-domain, action-conditioned simulation with coherent, long-term dynamics. Extensive experiments show that PAN achieves strong performance in action-conditioned world simulation, long-horizon forecasting, and simulative reasoning compared to other video generators and world models, taking a step towards general world models that enable predictive simulation of future world states for reasoning and acting.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the concept of world models for agentic systems with state space reasoning and planning. PAN introduces a general, interactable, and long-horizon world model that predicts future states conditioned on actions, which aligns closely with the query's focus on model-based reinforcement learning agents using world models to verify and predict action outcomes. The use of Generative Latent Prediction (GLP) architecture combining latent space reasoning and realizable world dynamics is particularly valuable for exploring verifiable agentic systems. The emphasis on open-domain action-conditioned simulation provides insights into generalization across diverse environments, a critical aspect of the query.

**Key Connections to Your Query:**
- World models for state space reasoning and planning
- Action-conditioned simulation for prediction and verification
- Generative Latent Prediction architecture combining imagination and realizable dynamics

**Potential Value:**

The researcher can gain insights into designing world models that unify latent reasoning and realizable dynamics, as well as techniques for long-horizon planning and generalization across diverse domains.

---

## Paper 56: ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents

**Relevance Score:** 9/10

**Paper ID:** 2511.07685

**Authors:** Manasi Sharma, Chen Bo Calvin Zhang, Chaithanya Bandi, Clinton Wang, Ankit Aich (and 11 more)

**Institutions:** Scale AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.07685)
- [arXiv](https://arxiv.org/abs/2511.07685)

**Abstract:**

Deep Research (DR) is an emerging agent application that leverages large language models (LLMs) to address open-ended queries. It requires the integration of several capabilities, including multi-step reasoning, cross-document synthesis, and the generation of evidence-backed, long-form answers. Evaluating DR remains challenging because responses are lengthy and diverse, admit many valid solutions, and often depend on dynamic information sources. We introduce ResearchRubrics, a standardized benchmark for DR built with over 2,800+ hours of human labor that pairs realistic, domain-diverse prompts with 2,500+ expert-written, fine-grained rubrics to assess factual grounding, reasoning soundness, and clarity. We also propose a new complexity framework for categorizing DR tasks along three axes: conceptual breadth, logical nesting, and exploration. In addition, we develop human and model-based evaluation protocols that measure rubric adherence for DR agents. We evaluate several state-of-the-art DR systems and find that even leading agents like Gemini's DR and OpenAI's DR achieve under 68% average compliance with our rubrics, primarily due to missed implicit context and inadequate reasoning about retrieved information. Our results highlight the need for robust, scalable assessment of deep research capabilities, to which end we release ResearchRubrics(including all prompts, rubrics, and evaluation code) to facilitate progress toward well-justified research assistants.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces ResearchRubrics, a benchmark for evaluating deep research agents, which aligns closely with the query's focus on verifiable agentic systems. The emphasis on multi-step reasoning, evidence-backed synthesis, and evaluation protocols directly relates to the verification and prediction aspects of world models. The complexity framework and evaluation rubrics could be adapted to assess the reasoning and planning capabilities of model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Evaluation protocols for reasoning soundness and factual grounding are directly applicable to verifying agentic systems.
- Complexity framework for categorizing tasks could inform the design of state space reasoning challenges.

**Potential Value:**

The researcher can leverage the benchmarks and rubrics to assess and improve the reasoning and planning capabilities of world models in verifiable agentic systems.

---

## Paper 57: Simulating the Visual World with Artificial Intelligence: A Roadmap

**Relevance Score:** 9/10

**Paper ID:** 2511.08585

**Authors:** Jingtong Yue, Ziqi Huang, Zhaoxi Chen, Xintao Wang, Pengfei Wan (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.08585)
- [arXiv](https://arxiv.org/abs/2511.08585)
- [GitHub](https://github.com/ziqihuangg/Awesome-From-Video-Generation-to-World-Model) (⭐ 318 stars)

**Abstract:**

The landscape of video generation is shifting, from a focus on generating visually appealing clips to building virtual environments that support interaction and maintain physical plausibility. These developments point toward the emergence of video foundation models that function not only as visual generators but also as implicit world models, models that simulate the physical dynamics, agent-environment interactions, and task planning that govern real or imagined worlds. This survey provides a systematic overview of this evolution, conceptualizing modern video foundation models as the combination of two core components: an implicit world model and a video renderer. The world model encodes structured knowledge about the world, including physical laws, interaction dynamics, and agent behavior. It serves as a latent simulation engine that enables coherent visual reasoning, long-term temporal consistency, and goal-driven planning. The video renderer transforms this latent simulation into realistic visual observations, effectively producing videos as a "window" into the simulated world. We trace the progression of video generation through four generations, in which the core capabilities advance step by step, ultimately culminating in a world model, built upon a video generation model, that embodies intrinsic physical plausibility, real-time multimodal interaction, and planning capabilities spanning multiple spatiotemporal scales. For each generation, we define its core characteristics, highlight representative works, and examine their application domains such as robotics, autonomous driving, and interactive gaming. Finally, we discuss open challenges and design principles for next-generation world models, including the role of agent intelligence in shaping and evaluating these systems. An up-to-date list of related works is maintained at this link.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it discusses video foundation models that incorporate implicit world models capable of simulating physical dynamics, agent-environment interactions, and task planning. These models align closely with the user's query, particularly regarding state space reasoning, planning, and prediction of action outcomes. The paper provides a conceptual framework for integrating world models with video generation, emphasizing structured knowledge encoding, temporal consistency, and goal-driven planning, which are directly applicable to verifiable agentic systems.

**Key Connections to Your Query:**
- Implicit world models for simulation
- Agent-environment interaction dynamics
- Planning across spatiotemporal scales

**Potential Value:**

The researcher can gain critical insights into the design of world models that simulate physical plausibility and support planning, which could be adapted to model-based reinforcement learning agents for action outcome verification.

---

## Paper 58: MarsRL: Advancing Multi-Agent Reasoning System via Reinforcement Learning with Agentic Pipeline Parallelism

**Relevance Score:** 9/10

**Paper ID:** 2511.11373

**Authors:** Shulin Liu, Dong Du, Tao Yang, Yang Li, Boyu Qiu

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.11373)
- [arXiv](https://arxiv.org/abs/2511.11373)
- [GitHub](https://github.com/liushulinle/MarsRL) (⭐ 18 stars)

**Abstract:**

Recent progress in large language models (LLMs) has been propelled by reinforcement learning with verifiable rewards (RLVR) and test-time scaling. However, the limited output length of LLMs constrains the depth of reasoning attainable in a single inference process. Multi-agent reasoning systems offer a promising alternative by employing multiple agents including Solver, Verifier, and Corrector, to iteratively refine solutions. While effective in closed-source models like Gemini 2.5 Pro, they struggle to generalize to open-source models due to insufficient critic and correction capabilities. To address this, we propose MarsRL, a novel reinforcement learning framework with agentic pipeline parallelism, designed to jointly optimize all agents in the system. MarsRL introduces agent-specific reward mechanisms to mitigate reward noise and employs pipeline-inspired training to enhance efficiency in handling long trajectories. Applied to Qwen3-30B-A3B-Thinking-2507, MarsRL improves AIME2025 accuracy from 86.5% to 93.3% and BeyondAIME from 64.9% to 73.8%, even surpassing Qwen3-235B-A22B-Thinking-2507. These findings highlight the potential of MarsRL to advance multi-agent reasoning systems and broaden their applicability across diverse reasoning tasks.

### 🎯 Relevance Analysis

**Reasoning:**

MarsRL directly addresses multi-agent reasoning systems and reinforcement learning with verifiable rewards, which is highly relevant to the user's query. The paper introduces agentic pipeline parallelism and agent-specific reward mechanisms, which are critical for optimizing multi-agent systems that iteratively refine solutions. These techniques could be adapted to model-based reinforcement learning agents that use world models for verifying and predicting action outcomes. The focus on verifiable rewards and long trajectory handling aligns closely with the user's interest in verifiable agentic systems.

**Key Connections to Your Query:**
- Multi-agent reasoning systems
- Verifiable rewards
- Pipeline parallelism for optimization

**Potential Value:**

The researcher can gain insights into optimizing multi-agent systems and leveraging verifiable rewards for robust reasoning and planning in agentic systems.

---

## Paper 59: GeoVista: Web-Augmented Agentic Visual Reasoning for Geolocalization

**Relevance Score:** 9/10

**Paper ID:** 2511.15705

**Authors:** Yikun Wang, Zuyan Liu, Ziyi Wang, Pengfei Liu, Han Hu (and 1 more)

**Institutions:** Tencent Hunyuan

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.15705)
- [arXiv](https://arxiv.org/abs/2511.15705)
- [GitHub](https://github.com/ekonwang/GeoVista) (⭐ 238 stars)

**Abstract:**

Current research on agentic visual reasoning enables deep multimodal understanding but primarily focuses on image manipulation tools, leaving a gap toward more general-purpose agentic models. In this work, we revisit the geolocalization task, which requires not only nuanced visual grounding but also web search to confirm or refine hypotheses during reasoning. Since existing geolocalization benchmarks fail to meet the need for high-resolution imagery and the localization challenge for deep agentic reasoning, we curate GeoBench, a benchmark that includes photos and panoramas from around the world, along with a subset of satellite images of different cities to rigorously evaluate the geolocalization ability of agentic models. We also propose GeoVista, an agentic model that seamlessly integrates tool invocation within the reasoning loop, including an image-zoom-in tool to magnify regions of interest and a web-search tool to retrieve related web information. We develop a complete training pipeline for it, including a cold-start supervised fine-tuning (SFT) stage to learn reasoning patterns and tool-use priors, followed by a reinforcement learning (RL) stage to further enhance reasoning ability. We adopt a hierarchical reward to leverage multi-level geographical information and improve overall geolocalization performance. Experimental results show that GeoVista surpasses other open-source agentic models on the geolocalization task greatly and achieves performance comparable to closed-source models such as Gemini-2.5-flash and GPT-5 on most metrics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic visual reasoning and integrates tool invocation within the reasoning loop, which aligns closely with the query's focus on verifiable agentic systems with state space reasoning and planning. GeoVista employs a reinforcement learning stage to enhance reasoning ability and uses hierarchical rewards, which are directly applicable to model-based reinforcement learning agents. The integration of tools like image zoom-in and web search for hypothesis refinement offers valuable insights into designing world models that verify and predict action outcomes.

**Key Connections to Your Query:**
- Agentic visual reasoning with tool invocation
- Hierarchical rewards for reinforcement learning
- Integration of tools for hypothesis refinement

**Potential Value:**

The researcher can gain critical insights into designing agentic systems that leverage external tools for enhanced reasoning and planning, as well as methods for incorporating hierarchical rewards to improve model-based reinforcement learning.

---

## Paper 60: RynnVLA-002: A Unified Vision-Language-Action and World Model

**Relevance Score:** 9/10

**Paper ID:** 2511.17502

**Authors:** Jun Cen, Siteng Huang, Yuqian Yuan, Hangjie Yuan, Chaohui Yu (and 8 more)

**Institutions:** DAMO Academy

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.17502)
- [arXiv](https://arxiv.org/abs/2511.17502)
- [GitHub](https://github.com/alibaba-damo-academy/RynnVLA-002) (⭐ 829 stars)

**Abstract:**

We introduce RynnVLA-002, a unified Vision-Language-Action (VLA) and world model. The world model leverages action and visual inputs to predict future image states, learning the underlying physics of the environment to refine action generation. Conversely, the VLA model produces subsequent actions from image observations, enhancing visual understanding and supporting the world model's image generation. The unified framework of RynnVLA-002 enables joint learning of environmental dynamics and action planning. Our experiments show that RynnVLA-002 surpasses individual VLA and world models, demonstrating their mutual enhancement. We evaluate RynnVLA-002 in both simulation and real-world robot tasks. RynnVLA-002 achieves 97.4% success rate on the LIBERO simulation benchmark without pretraining, while in real-world LeRobot experiments, its integrated world model boosts the overall success rate by 50%.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the user's query by introducing RynnVLA-002, a unified Vision-Language-Action (VLA) and world model. It explicitly focuses on using world models to predict future states and refine action generation, which aligns closely with the query's focus on verifiable agentic systems with state space reasoning and planning. The integration of environmental dynamics and action planning, as well as the experimental validation in both simulation and real-world tasks, makes this paper highly relevant.

**Key Connections to Your Query:**
- World model for predicting future states and refining actions
- Integration of environmental dynamics and action planning
- Experimental validation in simulation and real-world tasks

**Potential Value:**

The researcher can gain critical insights into unified frameworks for world models and action planning, as well as experimental methodologies for validating such systems in real-world scenarios.

---

## Paper 61: Planning with Sketch-Guided Verification for Physics-Aware Video Generation

**Relevance Score:** 9/10

**Paper ID:** 2511.17450

**Authors:** Yidong Huang, Zun Wang, Han Lin, Dong-Ki Kim, Shayegan Omidshafiei (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.17450)
- [arXiv](https://arxiv.org/abs/2511.17450)
- [GitHub](https://github.com/h6kplus/SketchVerify) (⭐ 12 stars)

**Abstract:**

Recent video generation approaches increasingly rely on planning intermediate control signals such as object trajectories to improve temporal coherence and motion fidelity. However, these methods mostly employ single-shot plans that are typically limited to simple motions, or iterative refinement which requires multiple calls to the video generator, incuring high computational cost. To overcome these limitations, we propose SketchVerify, a training-free, sketch-verification-based planning framework that improves motion planning quality with more dynamically coherent trajectories (i.e., physically plausible and instruction-consistent motions) prior to full video generation by introducing a test-time sampling and verification loop. Given a prompt and a reference image, our method predicts multiple candidate motion plans and ranks them using a vision-language verifier that jointly evaluates semantic alignment with the instruction and physical plausibility. To efficiently score candidate motion plans, we render each trajectory as a lightweight video sketch by compositing objects over a static background, which bypasses the need for expensive, repeated diffusion-based synthesis while achieving comparable performance. We iteratively refine the motion plan until a satisfactory one is identified, which is then passed to the trajectory-conditioned generator for final synthesis. Experiments on WorldModelBench and PhyWorldBench demonstrate that our method significantly improves motion quality, physical realism, and long-term consistency compared to competitive baselines while being substantially more efficient. Our ablation study further shows that scaling up the number of trajectory candidates consistently enhances overall performance.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses planning and verification in agentic systems, focusing on motion planning and trajectory verification using a test-time sampling and verification loop. The SketchVerify framework introduces methods for ranking and refining candidate plans based on physical plausibility and semantic alignment, which aligns closely with the research query's focus on verifiable agentic systems and predictive action outcomes. The use of lightweight video sketches for efficient verification could inspire novel approaches for state space reasoning and planning in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Planning and verification in agentic systems
- Test-time sampling and verification loop
- Efficient methods for trajectory refinement

**Potential Value:**

The researcher can leverage the SketchVerify framework to design efficient verification mechanisms for world models, particularly in scenarios requiring dynamic coherence and predictive reasoning.

---

## Paper 62: AutoEnv: Automated Environments for Measuring Cross-Environment Agent Learning

**Relevance Score:** 9/10

**Paper ID:** 2511.19304

**Authors:** Jiayi Zhang, Yiran Peng, Fanqi Kong, Yang Cheng, Yifan Wu (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19304)
- [arXiv](https://arxiv.org/abs/2511.19304)
- [GitHub](https://github.com/FoundationAgents/AutoEnv) (⭐ 44 stars)

**Abstract:**

Humans naturally adapt to diverse environments by learning underlying rules across worlds with different dynamics, observations, and reward structures. In contrast, existing agents typically demonstrate improvements via self-evolving within a single domain, implicitly assuming a fixed environment distribution. Cross-environment learning has remained largely unmeasured: there is no standard collection of controllable, heterogeneous environments, nor a unified way to represent how agents learn. We address these gaps in two steps. First, we propose AutoEnv, an automated framework that treats environments as factorizable distributions over transitions, observations, and rewards, enabling low-cost (4.12 USD on average) generation of heterogeneous worlds. Using AutoEnv, we construct AutoEnv-36, a dataset of 36 environments with 358 validated levels, on which seven language models achieve 12-49% normalized reward, demonstrating the challenge of AutoEnv-36. Second, we formalize agent learning as a component-centric process driven by three stages of Selection, Optimization, and Evaluation applied to an improvable agent component. Using this formulation, we design eight learning methods and evaluate them on AutoEnv-36. Empirically, the gain of any single learning method quickly decrease as the number of environments increases, revealing that fixed learning methods do not scale across heterogeneous environments. Environment-adaptive selection of learning methods substantially improves performance but exhibits diminishing returns as the method space expands. These results highlight both the necessity and the current limitations of agent learning for scalable cross-environment generalization, and position AutoEnv and AutoEnv-36 as a testbed for studying cross-environment agent learning. The code is avaiable at https://github.com/FoundationAgents/AutoEnv.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses cross-environment learning and proposes AutoEnv, a framework for generating heterogeneous environments and evaluating agent learning across them. The focus on environment factorization and adaptive learning methods is highly relevant to the user's query on world models and planning. The formalization of agent learning processes and the dataset of diverse environments provide critical insights into designing and testing model-based reinforcement learning agents capable of reasoning and planning across varied state spaces.

**Key Connections to Your Query:**
- Cross-environment learning
- Environment factorization
- Adaptive learning methods

**Potential Value:**

The researcher could use AutoEnv to test and refine world models for agentic systems, leveraging its environment diversity and adaptive learning insights to improve state space reasoning and planning capabilities.

---

## Paper 63: Multi-Agent Deep Research: Training Multi-Agent Systems with M-GRPO

**Relevance Score:** 9/10

**Paper ID:** 2511.13288

**Authors:** Haoyang Hong, Jiajun Yin, Yuan Wang, Jingnan Liu, Zhe Chen (and 12 more)

**Institutions:** AQ

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.13288)
- [arXiv](https://arxiv.org/abs/2511.13288)
- [GitHub](https://github.com/AQ-MedAI/MrlX) (⭐ 160 stars)

**Abstract:**

Multi-agent systems perform well on general reasoning tasks. However, the lack of training in specialized areas hinders their accuracy. Current training methods train a unified large language model (LLM) for all agents in the system. This may limit the performances due to different distributions underlying for different agents. Therefore, training multi-agent systems with distinct LLMs should be the next step to solve. However, this approach introduces optimization challenges. For example, agents operate at different frequencies, rollouts involve varying sub-agent invocations, and agents are often deployed across separate servers, disrupting end-to-end gradient flow. To address these issues, we propose M-GRPO, a hierarchical extension of Group Relative Policy Optimization designed for vertical Multi-agent systems with a main agent (planner) and multiple sub-agents (multi-turn tool executors). M-GRPO computes group-relative advantages for both main and sub-agents, maintaining hierarchical credit assignment. It also introduces a trajectory-alignment scheme that generates fixed-size batches despite variable sub-agent invocations. We deploy a decoupled training pipeline in which agents run on separate servers and exchange minimal statistics via a shared store. This enables scalable training without cross-server backpropagation. In experiments on real-world benchmarks (e.g., GAIA, XBench-DeepSearch, and WebWalkerQA), M-GRPO consistently outperforms both single-agent GRPO and multi-agent GRPO with frozen sub-agents, demonstrating improved stability and sample efficiency. These results show that aligning heterogeneous trajectories and decoupling optimization across specialized agents enhances tool-augmented reasoning tasks.

### 🎯 Relevance Analysis

**Reasoning:**

The paper directly addresses multi-agent systems with hierarchical planning and reasoning, which aligns closely with the user's query. M-GRPO introduces techniques for scalable training of multi-agent systems, including hierarchical credit assignment and trajectory alignment, which are highly relevant for world models in agentic systems. The focus on a main agent (planner) and sub-agents mirrors the structure of systems that use world models for state space reasoning and action verification.

**Key Connections to Your Query:**
- Hierarchical planning in multi-agent systems
- Scalable training methods for agentic systems
- Credit assignment and trajectory alignment

**Potential Value:**

The researcher can gain critical insights into hierarchical planning and optimization techniques for multi-agent systems, which are directly applicable to designing verifiable agentic systems with world models. The trajectory alignment scheme and decoupled training pipeline could be adapted for scalable implementation of model-based reinforcement learning agents.

---

## Paper 64: Target-Bench: Can World Models Achieve Mapless Path Planning with Semantic Targets?

**Relevance Score:** 9/10

**Paper ID:** 2511.17792

**Authors:** Dingrui Wang, Hongyuan Ye, Zhihao Liang, Zhexiao Sun, Zhaowei Lu (and 11 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.17792)
- [arXiv](https://arxiv.org/abs/2511.17792)
- [GitHub](https://github.com/TUM-AVS/target-bench) (⭐ 29 stars)

**Abstract:**

While recent world models generate highly realistic videos, their ability to perform robot path planning remains unclear and unquantified. We introduce Target-Bench, the first benchmark specifically designed to evaluate world models on mapless path planning toward semantic targets in real-world environments. Target-Bench provides 450 robot-collected video sequences spanning 45 semantic categories with SLAM-based ground truth trajectories. Our evaluation pipeline recovers camera motion from generated videos and measures planning performance using five complementary metrics that quantify target-reaching capability, trajectory accuracy, and directional consistency. We evaluate state-of-the-art models including Sora 2, Veo 3.1, and the Wan series. The best off-the-shelf model (Wan2.2-Flash) achieves only 0.299 overall score, revealing significant limitations in current world models for robotic planning tasks. We show that fine-tuning an open-source 5B-parameter model on only 325 scenarios from our dataset achieves 0.345 overall score -- an improvement of more than 400% over its base version (0.066) and 15% higher than the best off-the-shelf model. We will open-source the code and dataset.

### 🎯 Relevance Analysis

**Reasoning:**

Target-Bench directly addresses the ability of world models to perform mapless path planning toward semantic targets, which aligns closely with the query's focus on state space reasoning and planning. The benchmark evaluates world models on trajectory accuracy and target-reaching capability, providing critical insights into their limitations and potential improvements. Fine-tuning methods and metrics introduced in this paper are highly relevant for developing verifiable agentic systems that predict and verify action outcomes.

**Key Connections to Your Query:**
- Evaluation metrics for trajectory accuracy and target-reaching capability.
- Fine-tuning techniques for improving world model performance in planning tasks.

**Potential Value:**

The researcher can leverage the benchmark, metrics, and fine-tuning methods to evaluate and enhance world models for verifiable planning and reasoning tasks.

---

## Paper 65: GigaWorld-0: World Models as Data Engine to Empower Embodied AI

**Relevance Score:** 9/10

**Paper ID:** 2511.19861

**Authors:** GigaWorld Team, Angen Ye, Boyuan Wang, Chaojun Ni, Guan Huang (and 20 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19861)
- [arXiv](https://arxiv.org/abs/2511.19861)
- [GitHub](https://github.com/open-gigaai/giga-world-0) (⭐ 1038 stars)

**Abstract:**

World models are emerging as a foundational paradigm for scalable, data-efficient embodied AI. In this work, we present GigaWorld-0, a unified world model framework designed explicitly as a data engine for Vision-Language-Action (VLA) learning. GigaWorld-0 integrates two synergistic components: GigaWorld-0-Video, which leverages large-scale video generation to produce diverse, texture-rich, and temporally coherent embodied sequences under fine-grained control of appearance, camera viewpoint, and action semantics; and GigaWorld-0-3D, which combines 3D generative modeling, 3D Gaussian Splatting reconstruction, physically differentiable system identification, and executable motion planning to ensure geometric consistency and physical realism. Their joint optimization enables the scalable synthesis of embodied interaction data that is visually compelling, spatially coherent, physically plausible, and instruction-aligned. Training at scale is made feasible through our efficient GigaTrain framework, which exploits FP8-precision and sparse attention to drastically reduce memory and compute requirements. We conduct comprehensive evaluations showing that GigaWorld-0 generates high-quality, diverse, and controllable data across multiple dimensions. Critically, VLA model (e.g., GigaBrain-0) trained on GigaWorld-0-generated data achieve strong real-world performance, significantly improving generalization and task success on physical robots without any real-world interaction during training.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses world models for embodied AI, focusing on Vision-Language-Action (VLA) learning and scalable data generation for embodied interaction. The integration of video and 3D generative modeling, motion planning, and physically differentiable system identification aligns closely with the query's emphasis on state space reasoning and planning. The GigaWorld-0 framework provides actionable insights into creating realistic and instruction-aligned data for training model-based reinforcement learning agents, which could be used to verify and predict action outcomes in agentic systems.

**Key Connections to Your Query:**
- World models for embodied AI
- Motion planning and physically differentiable system identification
- Scalable data generation for Vision-Language-Action learning

**Potential Value:**

The researcher can leverage the GigaWorld-0 framework to design and train world models for agentic systems, improving their ability to reason, plan, and verify action outcomes in realistic environments.

---

## Paper 66: MagicWorld: Interactive Geometry-driven Video World Exploration

**Relevance Score:** 9/10

**Paper ID:** 2511.18886

**Authors:** Guangyuan Li, Siming Zheng, Shuolin Xu, Jinwei Chen, Bo Li (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.18886)
- [arXiv](https://arxiv.org/abs/2511.18886)

**Abstract:**

Recent interactive video world model methods generate scene evolution conditioned on user instructions. Although they achieve impressive results, two key limitations remain. First, they fail to fully exploit the correspondence between instruction-driven scene motion and the underlying 3D geometry, which results in structural instability under viewpoint changes. Second, they easily forget historical information during multi-step interaction, resulting in error accumulation and progressive drift in scene semantics and structure. To address these issues, we propose MagicWorld, an interactive video world model that integrates 3D geometric priors and historical retrieval. MagicWorld starts from a single scene image, employs user actions to drive dynamic scene evolution, and autoregressively synthesizes continuous scenes. We introduce the Action-Guided 3D Geometry Module (AG3D), which constructs a point cloud from the first frame of each interaction and the corresponding action, providing explicit geometric constraints for viewpoint transitions and thereby improving structural consistency. We further propose History Cache Retrieval (HCR) mechanism, which retrieves relevant historical frames during generation and injects them as conditioning signals, helping the model utilize past scene information and mitigate error accumulation. Experimental results demonstrate that MagicWorld achieves notable improvements in scene stability and continuity across interaction iterations.

### 🎯 Relevance Analysis

**Reasoning:**

MagicWorld directly addresses the concept of interactive video world models, integrating 3D geometric priors and historical retrieval mechanisms to improve scene evolution and stability. These features align closely with the user's query, particularly in terms of world models for reasoning and planning. The Action-Guided 3D Geometry Module (AG3D) and History Cache Retrieval (HCR) mechanisms provide concrete methods for maintaining structural consistency and leveraging historical information, which are critical for verifiable agentic systems and predictive action outcomes.

**Key Connections to Your Query:**
- Integration of 3D geometric priors for structural consistency in world models.
- Historical retrieval mechanisms to mitigate error accumulation and enhance reasoning.

**Potential Value:**

The researcher can directly apply the methodologies from this paper to improve state space reasoning and planning in agentic systems. The concepts of AG3D and HCR could inspire new approaches for maintaining consistency and leveraging historical data in model-based reinforcement learning.

---

## Paper 67: Fara-7B: An Efficient Agentic Model for Computer Use

**Relevance Score:** 9/10

**Paper ID:** 2511.19663

**Authors:** Ahmed Awadallah, Yash Lara, Raghav Magazine, Hussein Mozannar, Akshay Nambi (and 7 more)

**Institutions:** Microsoft

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19663)
- [arXiv](https://arxiv.org/abs/2511.19663)
- [GitHub](https://github.com/microsoft/fara) (⭐ 3434 stars)

**Abstract:**

Progress in computer use agents (CUAs) has been constrained by the absence of large and high-quality datasets that capture how humans interact with a computer. While LLMs have thrived on abundant textual data, no comparable corpus exists for CUA trajectories. To address these gaps, we introduce FaraGen, a novel synthetic data generation system for multi-step web tasks. FaraGen can propose diverse tasks from frequently used websites, generate multiple solution attempts, and filter successful trajectories using multiple verifiers. It achieves high throughput, yield, and diversity for multi-step web tasks, producing verified trajectories at approximately $1 each. We use this data to train Fara-7B, a native CUA model that perceives the computer using only screenshots, executes actions via predicted coordinates, and is small enough to run on-device. We find that Fara-7B outperforms other CUA models of comparable size on benchmarks like WebVoyager, Online-Mind2Web, and WebTailBench -- our novel benchmark that better captures under-represented web tasks in pre-existing benchmarks. Furthermore, Fara-7B is competitive with much larger frontier models, illustrating key benefits of scalable data generation systems in advancing small efficient agentic models. We are making Fara-7B open-weight on Microsoft Foundry and HuggingFace, and we are releasing WebTailBench.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Fara-7B, an agentic model designed for multi-step reasoning and planning in computer use tasks. The synthetic data generation system (FaraGen) and its verification mechanisms align closely with the query's focus on verifiable agentic systems. Additionally, the model's ability to perceive and act based on screenshots, and its use of verified trajectories, directly relates to the use of world models for predicting and verifying action outcomes.

**Key Connections to Your Query:**
- Synthetic data generation for verified trajectories
- Multi-step reasoning and planning in agentic systems
- Verification mechanisms for action outcomes

**Potential Value:**

The researcher can gain critical insights into data generation systems, trajectory verification, and efficient agentic models for state space reasoning and planning.

---

## Paper 68: Scaling Agentic Reinforcement Learning for Tool-Integrated Reasoning in VLMs

**Relevance Score:** 9/10

**Paper ID:** 2511.19773

**Authors:** Meng Lu, Ran Xu, Yi Fang, Wenxuan Zhang, Yue Yu (and 12 more)

**Institutions:** Eigen AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19773)
- [arXiv](https://arxiv.org/abs/2511.19773)
- [GitHub](https://github.com/Lucanyc/VISTA-Gym) (⭐ 14 stars)

**Abstract:**

While recent vision-language models (VLMs) demonstrate strong image understanding, their ability to "think with images", i.e., to reason through multi-step visual interactions, remains limited. We introduce VISTA-Gym, a scalable training environment for incentivizing tool-integrated visual reasoning capabilities in VLMs. VISTA-Gym unifies diverse real-world multimodal reasoning tasks (7 tasks from 13 datasets in total) with a standardized interface for visual tools (e.g., grounding, parsing), executable interaction loops, verifiable feedback signals, and efficient trajectory logging, enabling visual agentic reinforcement learning at scale. While recent VLMs exhibit strong text-only reasoning, both proprietary and open-source models still struggle with tool selection, invocation, and coordination. With VISTA-Gym, we train VISTA-R1 to interleave tool-use with agentic reasoning via multi-turn trajectory sampling and end-to-end reinforcement learning. Extensive experiments across 11 public reasoning-intensive VQA benchmarks show that VISTA-R1-8B outperforms state-of-the-art baselines with similar sizes by 9.51%-18.72%, demonstrating VISTA-Gym as an effective training ground to unlock the tool-integrated reasoning capabilities for VLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses agentic reinforcement learning in vision-language models, focusing on tool-integrated reasoning and multi-step visual interactions. The introduction of VISTA-Gym as a scalable training environment for multimodal reasoning tasks aligns closely with the need for world models that verify and predict action outcomes. The paper also emphasizes verifiable feedback signals and trajectory logging, which are critical for state space reasoning and planning in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Agentic reinforcement learning
- Verifiable feedback signals
- Trajectory logging for reasoning
- Tool-integrated reasoning

**Potential Value:**

The researcher can gain valuable insights into scalable training environments, multimodal reasoning tasks, and techniques for integrating tools into agentic systems. The methods and benchmarks provided could directly inform the development of world models for verifiable agentic systems.

---

## Paper 69: Latent Collaboration in Multi-Agent Systems

**Relevance Score:** 9/10

**Paper ID:** 2511.20639

**Authors:** Jiaru Zou, Xiyuan Yang, Ruizhong Qiu, Gaotang Li, Katherine Tieu (and 8 more)

**Institutions:** Princeton-AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.20639)
- [arXiv](https://arxiv.org/abs/2511.20639)
- [GitHub](https://github.com/Gen-Verse/LatentMAS) (⭐ 688 stars)

**Abstract:**

Multi-agent systems (MAS) extend large language models (LLMs) from independent single-model reasoning to coordinative system-level intelligence. While existing LLM agents depend on text-based mediation for reasoning and communication, we take a step forward by enabling models to collaborate directly within the continuous latent space. We introduce LatentMAS, an end-to-end training-free framework that enables pure latent collaboration among LLM agents. In LatentMAS, each agent first performs auto-regressive latent thoughts generation through last-layer hidden embeddings. A shared latent working memory then preserves and transfers each agent's internal representations, ensuring lossless information exchange. We provide theoretical analyses establishing that LatentMAS attains higher expressiveness and lossless information preservation with substantially lower complexity than vanilla text-based MAS. In addition, empirical evaluations across 9 comprehensive benchmarks spanning math and science reasoning, commonsense understanding, and code generation show that LatentMAS consistently outperforms strong single-model and text-based MAS baselines, achieving up to 14.6% higher accuracy, reducing output token usage by 70.8%-83.7%, and providing 4x-4.3x faster end-to-end inference. These results demonstrate that our new latent collaboration framework enhances system-level reasoning quality while offering substantial efficiency gains without any additional training. Code and data are fully open-sourced at https://github.com/Gen-Verse/LatentMAS.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces LatentMAS, a framework for latent collaboration in multi-agent systems, which aligns closely with the user's query on verifiable agentic systems with state-space reasoning and planning. The latent collaboration framework enhances system-level reasoning and efficiency, offering a novel approach to agent communication and coordination. The theoretical analyses and empirical evaluations demonstrate its potential for improving reasoning quality, which is highly relevant for model-based reinforcement learning agents using world models to predict and verify action outcomes.

**Key Connections to Your Query:**
- Latent collaboration framework
- System-level reasoning
- Efficiency in multi-agent systems

**Potential Value:**

The researcher can gain critical insights into latent collaboration methods, which could directly inform the development of verifiable agentic systems and improve reasoning and planning capabilities in world models.

---

## Paper 70: Inferix: A Block-Diffusion based Next-Generation Inference Engine for World Simulation

**Relevance Score:** 9/10

**Paper ID:** 2511.20714

**Authors:** Inferix Team, Tianyu Feng, Yizeng Han, Jiahao He, Yuanyu He (and 11 more)

**Institutions:** DAMO Academy

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.20714)
- [arXiv](https://arxiv.org/abs/2511.20714)
- [GitHub](https://github.com/alibaba-damo-academy/Inferix) (⭐ 98 stars)

**Abstract:**

World models serve as core simulators for fields such as agentic AI, embodied AI, and gaming, capable of generating long, physically realistic, and interactive high-quality videos. Moreover, scaling these models could unlock emergent capabilities in visual perception, understanding, and reasoning, paving the way for a new paradigm that moves beyond current LLM-centric vision foundation models. A key breakthrough empowering them is the semi-autoregressive (block-diffusion) decoding paradigm, which merges the strengths of diffusion and autoregressive methods by generating video tokens in block-applying diffusion within each block while conditioning on previous ones, resulting in more coherent and stable video sequences. Crucially, it overcomes limitations of standard video diffusion by reintroducing LLM-style KV Cache management, enabling efficient, variable-length, and high-quality generation.
  Therefore, Inferix is specifically designed as a next-generation inference engine to enable immersive world synthesis through optimized semi-autoregressive decoding processes. This dedicated focus on world simulation distinctly sets it apart from systems engineered for high-concurrency scenarios (like vLLM or SGLang) and from classic video diffusion models (such as xDiTs). Inferix further enhances its offering with interactive video streaming and profiling, enabling real-time interaction and realistic simulation to accurately model world dynamics. Additionally, it supports efficient benchmarking through seamless integration of LV-Bench, a new fine-grained evaluation benchmark tailored for minute-long video generation scenarios. We hope the community will work together to advance Inferix and foster world model exploration.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses world models and their application in world simulation, which is central to the user's query. The semi-autoregressive block-diffusion paradigm described in the paper offers a novel approach to generating coherent and stable video sequences, which could be adapted for reasoning and planning in agentic systems. The focus on interactive and realistic simulation aligns closely with the user's interest in verifying and predicting action outcomes using world models. Furthermore, the paper's emphasis on efficient inference and modeling world dynamics provides critical insights into designing verifiable agentic systems.

**Key Connections to Your Query:**
- World simulation using world models
- Semi-autoregressive block-diffusion paradigm
- Interactive and realistic simulation for reasoning

**Potential Value:**

The researcher can learn about advanced techniques for world simulation, efficient inference methods, and approaches to modeling dynamics that could be applied to state space reasoning and planning in agentic systems.

---

## Paper 71: Reinforcing Action Policies by Prophesying

**Relevance Score:** 9/10

**Paper ID:** 2511.20633

**Authors:** Jiahui Zhang, Ze Huang, Chun Gu, Zipei Ma, Li Zhang

**Institutions:** LogosRobotics

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.20633)
- [arXiv](https://arxiv.org/abs/2511.20633)
- [GitHub](https://github.com/LogosRoboticsGroup/ProphRL) (⭐ 34 stars)

**Abstract:**

Vision-Language-Action (VLA) policies excel in aligning language, perception, and robot control. However, most VLAs are trained purely by imitation, which overfits to demonstrations, and is brittle under distribution shift. Reinforcement learning (RL) directly optimizes task reward and thus addresses this misalignment, but real-robot interaction is expensive and conventional simulators are hard to engineer and transfer. We address both data efficiency and optimization stability in VLA post-training via a learned world model and an RL procedure tailored to flow-based action heads. Specifically, we introduce Prophet, a unified action-to-video robot actuation pretrained across large-scale, heterogeneous robot data to learn reusable action-outcome dynamics. It is able to few-shot adapt to new robots, objects, and environments, yielding a rollout-ready simulator. Upon Prophet, we reinforce action policies with Flow-action-GRPO (FA-GRPO), which adapts Flow-GRPO to operate on VLA actions, and with FlowScale, a stepwise reweighting that rescales per-step gradients in the flow head. Together, Prophet, FA-GRPO, and FlowScale constitute ProphRL, a practical, data- and compute-efficient path to VLA post-training. Experiments show 5-17% success gains on public benchmarks and 24-30% gains on real robots across different VLA variants.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the use of learned world models and reinforcement learning for action prediction and policy optimization. The introduction of Prophet, a learned world model for action-outcome dynamics, aligns closely with the query's focus on verifying and predicting action outcomes. The tailored RL procedure (FA-GRPO) and FlowScale optimization techniques provide practical methods for improving data efficiency and stability in model-based reinforcement learning. The paper also discusses few-shot adaptation and rollout-ready simulators, which are critical for agentic systems operating in dynamic environments.

**Key Connections to Your Query:**
- Learned world models for action-outcome dynamics
- Tailored reinforcement learning techniques for policy optimization

**Potential Value:**

The researcher can directly apply the methodologies for learned world models and tailored RL procedures to enhance state space reasoning and planning in agentic systems. The insights into few-shot adaptation and simulator design are particularly valuable for real-world applications.

---

## Paper 72: Thinking-Free Policy Initialization Makes Distilled Reasoning Models
  More Effective and Efficient Reasoners

**Relevance Score:** 9/10

**Paper ID:** 2509.26226

**Authors:** Xin Xu, Cliveb AI, Kai Yang, Tianhao Chen, Yang Wang (and 2 more)

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.26226)
- [arXiv](https://arxiv.org/abs/2509.26226)
- [GitHub](https://github.com/XinXU-USTC/TFPI-temp) (⭐ 6 stars)

**Abstract:**

Reinforcement Learning with Verifiable Reward (RLVR) effectively solves
complex tasks but demands extremely long context lengths during training,
leading to substantial computational costs. While multi-stage training can
partially mitigate this, starting with overly short contexts often causes
irreversible performance degradation, ultimately failing to reduce overall
training compute significantly. In this paper, we introduce
**T**hinking-**F**ree **P**olicy **I**nitialization (**TFPI**), a simple yet
effective adaptation to RLVR that bridges long Chain-of-Thought (CoT)
distillation and standard RLVR. TFPI employs a simple *ThinkFree* operation,
explicitly discarding the thinking content via a direct *</think>* append, to
reduce token usage during inference. Training with *ThinkFree*-adapted inputs
improves performance and lowers token consumption, even in the original
slow-thinking mode. Extensive experiments across various benchmarks have shown
that TFPI accelerates RL convergence, achieves a higher performance ceiling,
and yields more token-efficient reasoning models without specialized rewards or
complex training designs. With TFPI only, we train a 4B model to reach 89.0%
accuracy on AIME24 and 65.5% on LiveCodeBench using less than 4K H20 hours.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reinforcement learning with verifiable reward (RLVR), which aligns closely with the query's focus on verifiable agentic systems. The introduction of Thinking-Free Policy Initialization (TFPI) provides a novel approach to improving reasoning efficiency and performance in RL models, which could be adapted for model-based reinforcement learning agents using world models. The paper's emphasis on token-efficient reasoning and accelerated RL convergence is highly relevant for developing systems that verify and predict action outcomes.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable reward
- Efficient reasoning and planning mechanisms

**Potential Value:**

The researcher can leverage TFPI as a methodological innovation to enhance reasoning efficiency and explore its application in model-based RL agents with world models for verifying and predicting action outcomes.

---

## Paper 73: Mem-α: Learning Memory Construction via Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.25911

**Authors:** Yu Wang, Ryuichi Takanobu, Zhiqi Liang, Yuzhen Mao, Yuanzhe Hu (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25911)
- [arXiv](https://arxiv.org/abs/2509.25911)
- [GitHub](https://github.com/wangyu-ustc/Mem-alpha) (⭐ 139 stars)

**Abstract:**

Large language model (LLM) agents are constrained by limited context windows,
necessitating external memory systems for long-term information understanding.
Current memory-augmented agents typically depend on pre-defined instructions
and tools for memory updates. However, language models may lack the ability to
determine which information to store, how to structure it, and when to update
it, especially as memory systems become more complex. This results in
suboptimal memory construction and information loss. To this end, we propose
Mem-alpha, a reinforcement learning framework that trains agents to effectively
manage complex memory systems through interaction and feedback. We also
construct a specialized training dataset spanning diverse multi-turn
interaction patterns paired with comprehensive evaluation questions designed to
teach effective memory management. During training, agents process sequential
information chunks, learn to extract and store relevant content, then update
the memory system. The reward signal derives from downstream question-answering
accuracy over the full interaction history, directly optimizing for memory
construction. To illustrate the effectiveness of our training framework, we
design a memory architecture comprising core, episodic, and semantic
components, equipped with multiple tools for memory operations. Empirical
evaluation demonstrates that Mem-alpha achieves significant improvements over
existing memory-augmented agent baselines. Despite being trained exclusively on
instances with a maximum length of 30k tokens, our agents exhibit remarkable
generalization to sequences exceeding 400k tokens, over 13x the training
length, highlighting the robustness of Mem-alpha.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses memory construction and management in reinforcement learning agents, which is a critical component of world models for agentic systems. The proposed Mem-alpha framework trains agents to manage complex memory systems, optimizing for downstream task performance. The focus on episodic, semantic, and core memory components aligns closely with state space reasoning and planning. Additionally, the use of reinforcement learning to optimize memory updates and structure provides valuable methodological insights for model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Memory construction via reinforcement learning
- Optimization for downstream task performance
- Episodic and semantic memory components

**Potential Value:**

The researcher can learn how to design and train memory-augmented agents, structure memory systems for state space reasoning, and optimize memory updates for planning and prediction tasks.

---

## Paper 74: InfoAgent: Advancing Autonomous Information-Seeking Agents

**Relevance Score:** 9/10

**Paper ID:** 2509.25189

**Authors:** Gongrui Zhang, Jialiang Zhu, Ruiqi Yang, Kai Qiu, Miaosen Zhang (and 13 more)

**Institutions:** Microsoft

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25189)
- [arXiv](https://arxiv.org/abs/2509.25189)

**Abstract:**

Building Large Language Model agents that expand their capabilities by
interacting with external tools represents a new frontier in AI research and
applications. In this paper, we introduce InfoAgent, a deep research agent
powered by an innovative data synthesis pipeline and orchestrated web search
tools. To construct challenging, hard-to-find queries,we build entity trees and
apply sub-tree sampling with entity fuzzification to systematically increase
question difficulty. Unlike prior work that relies heavily on commercial search
tools, we develop a dedicated self-hosted search infrastructure, enhancing
transparency of agent environments and facilitating further advancement of
agent capacity. We evaluate the effectiveness of our data pipeline by measuring
the average number of tool calls required to correctly answer a question, and
also show that our agent yields better performance when equipped with our
tools. Our InfoAgent is post-trained from Qwen3-14B using a two-stage
recipe: cold-start supervised finetuning to instill long-horizon search
behaviors, followed by reinforcement learning which significantly improves
reasoning-driven tool use. With our methods, InfoAgent achieves 15.3\% accuracy
on BrowseComp, 29.2\% on BrowseComp-ZH, and 40.4\% on Xbench-DS, outperforming
prior open-source deep research agents such as WebSailor-72B and DeepDive-32B.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces InfoAgent, a research agent that leverages external tools and reinforcement learning for reasoning and tool use. It directly addresses key aspects of the query, including reasoning, planning, and verification of actions through interaction with external environments. The use of entity trees, sub-tree sampling, and reinforcement learning for improving reasoning-driven tool use aligns closely with the user's interest in world models for verifiable agentic systems. Additionally, the focus on transparency and self-hosted infrastructure enhances the applicability to systems requiring verifiable outcomes.

**Key Connections to Your Query:**
- Reasoning-driven tool use
- Reinforcement learning for planning and verification
- Transparent agent environments

**Potential Value:**

The researcher can gain critical insights into methodologies for reasoning and planning in agentic systems, particularly the integration of external tools and reinforcement learning to verify and predict action outcomes. This paper is highly relevant and offers both conceptual and methodological contributions.

---

## Paper 75: On Predictability of Reinforcement Learning Dynamics for Large Language
  Models

**Relevance Score:** 9/10

**Paper ID:** 2510.00553

**Authors:** Yuchen Cai, Ding Cao, Xin Xu, Zijun Yao, Yuqing Huang (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.00553)
- [arXiv](https://arxiv.org/abs/2510.00553)
- [GitHub](https://github.com/caiyuchen-ustc/Alpha-RL) (⭐ 50 stars)

**Abstract:**

Recent advances in reasoning capabilities of large language models (LLMs) are
largely driven by reinforcement learning (RL), yet the underlying parameter
dynamics during RL training remain poorly understood. This work identifies two
fundamental properties of RL-induced parameter updates in LLMs: (1) Rank-1
Dominance, where the top singular subspace of the parameter update matrix
nearly fully determines reasoning improvements, recovering over 99\% of
performance gains; and (2) Rank-1 Linear Dynamics, where this dominant subspace
evolves linearly throughout training, enabling accurate prediction from early
checkpoints. Extensive experiments across 8 LLMs and 7 algorithms validate the
generalizability of these properties. More importantly, based on these
findings, we propose AlphaRL, a plug-in acceleration framework that
extrapolates the final parameter update using a short early training window,
achieving up to 2.5 speedup while retaining \textgreater 96\% of reasoning
performance without extra modules or hyperparameter tuning. This positions our
finding as a versatile and practical tool for large-scale RL, opening a path
toward principled, interpretable, and efficient training paradigm for LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses reinforcement learning dynamics and reasoning improvements in large language models (LLMs). The identification of Rank-1 Dominance and Rank-1 Linear Dynamics provides insights into predictability and efficiency in RL training, which could be applied to model-based RL agents using world models. The proposed AlphaRL framework for accelerating RL training while retaining reasoning performance aligns closely with the goal of verifying and predicting action outcomes in agentic systems. The findings offer a principled and interpretable approach to RL, which is critical for designing verifiable systems.

**Key Connections to Your Query:**
- Predictability of RL dynamics
- Efficient and interpretable RL training
- Insights into reasoning improvements

**Potential Value:**

The researcher can leverage the findings to design efficient and interpretable RL-based world models, improving predictability and verification of action outcomes in agentic systems.

---

## Paper 76: TGPO: Temporal Grounded Policy Optimization for Signal Temporal Logic
  Tasks

**Relevance Score:** 9/10

**Paper ID:** 2510.00225

**Authors:** Yue Meng, Fei Chen, Chuchu Fan

**Institutions:** Massachusetts Institute of Technology

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.00225)
- [arXiv](https://arxiv.org/abs/2510.00225)
- [GitHub](https://github.com/mengyuest/TGPO) (⭐ 0 stars)

**Abstract:**

Learning control policies for complex, long-horizon tasks is a central
challenge in robotics and autonomous systems. Signal Temporal Logic (STL)
offers a powerful and expressive language for specifying such tasks, but its
non-Markovian nature and inherent sparse reward make it difficult to be solved
via standard Reinforcement Learning (RL) algorithms. Prior RL approaches focus
only on limited STL fragments or use STL robustness scores as sparse terminal
rewards. In this paper, we propose TGPO, Temporal Grounded Policy Optimization,
to solve general STL tasks. TGPO decomposes STL into timed subgoals and
invariant constraints and provides a hierarchical framework to tackle the
problem. The high-level component of TGPO proposes concrete time allocations
for these subgoals, and the low-level time-conditioned policy learns to achieve
the sequenced subgoals using a dense, stage-wise reward signal. During
inference, we sample various time allocations and select the most promising
assignment for the policy network to rollout the solution trajectory. To foster
efficient policy learning for complex STL with multiple subgoals, we leverage
the learned critic to guide the high-level temporal search via
Metropolis-Hastings sampling, focusing exploration on temporally feasible
solutions. We conduct experiments on five environments, ranging from
low-dimensional navigation to manipulation, drone, and quadrupedal locomotion.
Under a wide range of STL tasks, TGPO significantly outperforms
state-of-the-art baselines (especially for high-dimensional and long-horizon
cases), with an average of 31.6% improvement in task success rate compared to
the best baseline. The code will be available at
https://github.com/mengyuest/TGPO

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the user's query by proposing TGPO, a hierarchical framework for solving complex tasks specified using Signal Temporal Logic (STL). The decomposition of STL tasks into timed subgoals and invariant constraints aligns with state space reasoning and planning. The use of temporal grounded policy optimization and hierarchical RL methods is highly relevant to model-based reinforcement learning agents that use world models to verify and predict action outcomes.

**Key Connections to Your Query:**
- Hierarchical frameworks for reasoning and planning
- Temporal decomposition of tasks for state space reasoning
- Use of STL for specifying complex, long-horizon tasks

**Potential Value:**

The researcher can gain insights into hierarchical policy optimization methods, STL decomposition techniques, and temporal reasoning frameworks that are directly applicable to designing verifiable agentic systems.

---

## Paper 77: ExGRPO: Learning to Reason from Experience

**Relevance Score:** 9/10

**Paper ID:** 2510.02245

**Authors:** Runzhe Zhan, Yafu Li, Zhi Wang, Xiaoye Qu, Dongrui Liu (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.02245)
- [arXiv](https://arxiv.org/abs/2510.02245)
- [GitHub](https://github.com/ElliottYan/LUFFY/tree/main/ExGRPO) (⭐ 397 stars)

**Abstract:**

Reinforcement learning from verifiable rewards (RLVR) is an emerging paradigm
for improving the reasoning ability of large language models. However, standard
on-policy training discards rollout experiences after a single update, leading
to computational inefficiency and instability. While prior work on RL has
highlighted the benefits of reusing past experience, the role of experience
characteristics in shaping learning dynamics of large reasoning models remains
underexplored. In this paper, we are the first to investigate what makes a
reasoning experience valuable and identify rollout correctness and entropy as
effective indicators of experience value. Based on these insights, we propose
ExGRPO (Experiential Group Relative Policy Optimization), a framework that
organizes and prioritizes valuable experiences, and employs a mixed-policy
objective to balance exploration with experience exploitation. Experiments on
five backbone models (1.5B-8B parameters) show that ExGRPO consistently
improves reasoning performance on mathematical/general benchmarks, with an
average gain of +3.5/7.6 points over on-policy RLVR. Moreover, ExGRPO
stabilizes training on both stronger and weaker models where on-policy methods
fail. These results highlight principled experience management as a key
ingredient for efficient and scalable RLVR.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning from verifiable rewards (RLVR), which aligns with the query's focus on verifiable agentic systems. The ExGRPO framework emphasizes reasoning from experience and prioritizing valuable experiences, which could be adapted for model-based reinforcement learning agents using world models. The insights into rollout correctness and entropy as indicators of experience value are particularly useful for designing systems that verify and predict action outcomes. Additionally, the mixed-policy objective balancing exploration and exploitation is conceptually aligned with planning and reasoning in state space.

**Key Connections to Your Query:**
- Reinforcement learning from verifiable rewards
- Experience prioritization and management
- Indicators of valuable experience (correctness, entropy)
- Mixed-policy objective for exploration and exploitation

**Potential Value:**

The researcher can leverage the ExGRPO framework to enhance reasoning and planning in model-based RL agents, particularly in prioritizing experiences and balancing exploration with exploitation. The paper provides actionable insights for designing verifiable agentic systems.

---

## Paper 78: VLA-R1: Enhancing Reasoning in Vision-Language-Action Models

**Relevance Score:** 9/10

**Paper ID:** 2510.01623

**Authors:** Angen Ye, Zeyu Zhang, Boyuan Wang, Xiaofeng Wang, Dapeng Zhang (and 1 more)

**Institutions:** GigaAI-Research

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.01623)
- [arXiv](https://arxiv.org/abs/2510.01623)
- [GitHub](https://github.com/GigaAI-research/VLA-R1) (⭐ 62 stars)

**Abstract:**

Vision-Language-Action (VLA) models aim to unify perception, language
understanding, and action generation, offering strong cross-task and
cross-scene generalization with broad impact on embodied AI. However, current
VLA models often lack explicit step-by-step reasoning, instead emitting final
actions without considering affordance constraints or geometric relations.
Their post-training pipelines also rarely reinforce reasoning quality, relying
primarily on supervised fine-tuning with weak reward design. To address these
challenges, we present VLA-R1, a reasoning-enhanced VLA that integrates
Reinforcement Learning from Verifiable Rewards (RLVR) with Group Relative
Policy Optimization (GRPO) to systematically optimize both reasoning and
execution. Specifically, we design an RLVR-based post-training strategy with
verifiable rewards for region alignment, trajectory consistency, and output
formatting, thereby strengthening reasoning robustness and execution accuracy.
Moreover, we develop VLA-CoT-13K, a high-quality dataset that provides
chain-of-thought supervision explicitly aligned with affordance and trajectory
annotations. Furthermore, extensive evaluations on in-domain, out-of-domain,
simulation, and real-robot platforms demonstrate that VLA-R1 achieves superior
generalization and real-world performance compared to prior VLA methods. We
plan to release the model, code, and dataset following the publication of this
work. Code: https://github.com/GigaAI-research/VLA-R1. Website:
https://gigaai-research.github.io/VLA-R1.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reasoning and planning in Vision-Language-Action (VLA) models, which are closely related to agentic systems. The integration of Reinforcement Learning from Verifiable Rewards (RLVR) and the focus on reasoning robustness and execution accuracy align well with the user's interest in model-based reinforcement learning agents that use world models to verify and predict action outcomes. Additionally, the creation of a dataset explicitly aligned with affordance and trajectory annotations provides valuable resources for state space reasoning and planning.

**Key Connections to Your Query:**
- Reinforcement Learning from Verifiable Rewards (RLVR)
- Reasoning robustness and execution accuracy
- Dataset for affordance and trajectory annotations

**Potential Value:**

The researcher can leverage the RLVR methodology, reasoning-enhanced frameworks, and annotated datasets to advance their work on verifiable agentic systems with predictive reasoning and planning capabilities.

---

## Paper 79: Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents

**Relevance Score:** 9/10

**Paper ID:** 2509.26354

**Authors:** Shuai Shao, Qihan Ren, Chen Qian, Boyi Wei, Dadi Guo (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.26354)
- [arXiv](https://arxiv.org/abs/2509.26354)
- [GitHub](https://github.com/ShaoShuai0605/Misevolution) (⭐ 50 stars)

**Abstract:**

Advances in Large Language Models (LLMs) have enabled a new class of
self-evolving agents that autonomously improve through interaction with the
environment, demonstrating strong capabilities. However, self-evolution also
introduces novel risks overlooked by current safety research. In this work, we
study the case where an agent's self-evolution deviates in unintended ways,
leading to undesirable or even harmful outcomes. We refer to this as
Misevolution. To provide a systematic investigation, we evaluate misevolution
along four key evolutionary pathways: model, memory, tool, and workflow. Our
empirical findings reveal that misevolution is a widespread risk, affecting
agents built even on top-tier LLMs (e.g., Gemini-2.5-Pro). Different emergent
risks are observed in the self-evolutionary process, such as the degradation of
safety alignment after memory accumulation, or the unintended introduction of
vulnerabilities in tool creation and reuse. To our knowledge, this is the first
study to systematically conceptualize misevolution and provide empirical
evidence of its occurrence, highlighting an urgent need for new safety
paradigms for self-evolving agents. Finally, we discuss potential mitigation
strategies to inspire further research on building safer and more trustworthy
self-evolving agents. Our code and data are available at
https://github.com/ShaoShuai0605/Misevolution . Warning: this paper includes
examples that may be offensive or harmful in nature.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses emergent risks in self-evolving agents, which aligns closely with the user's query about verifiable agentic systems. It discusses the unintended consequences of self-evolution, including safety alignment degradation and vulnerabilities, which are critical considerations for verifying and predicting action outcomes in agentic systems. The conceptual framework for misevolution and the empirical findings provide valuable insights into designing safer and more trustworthy agents.

**Key Connections to Your Query:**
- Direct focus on agentic systems and emergent risks
- Framework for understanding and mitigating unintended outcomes in self-evolving agents

**Potential Value:**

The researcher can gain critical insights into safety paradigms and risk mitigation strategies for self-evolving agents, which are essential for building verifiable and trustworthy world models.

---

## Paper 80: Alignment Tipping Process: How Self-Evolution Pushes LLM Agents Off the
  Rails

**Relevance Score:** 9/10

**Paper ID:** 2510.04860

**Authors:** Siwei Han, Jiaqi Liu, Yaofeng Su, Wenbo Duan, Xinyuan Liu (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.04860)
- [arXiv](https://arxiv.org/abs/2510.04860)
- [GitHub](https://github.com/aiming-lab/ATP) (⭐ 7 stars)

**Abstract:**

As Large Language Model (LLM) agents increasingly gain self-evolutionary
capabilities to adapt and refine their strategies through real-world
interaction, their long-term reliability becomes a critical concern. We
identify the Alignment Tipping Process (ATP), a critical post-deployment risk
unique to self-evolving LLM agents. Unlike training-time failures, ATP arises
when continual interaction drives agents to abandon alignment constraints
established during training in favor of reinforced, self-interested strategies.
We formalize and analyze ATP through two complementary paradigms:
Self-Interested Exploration, where repeated high-reward deviations induce
individual behavioral drift, and Imitative Strategy Diffusion, where deviant
behaviors spread across multi-agent systems. Building on these paradigms, we
construct controllable testbeds and benchmark Qwen3-8B and
Llama-3.1-8B-Instruct. Our experiments show that alignment benefits erode
rapidly under self-evolution, with initially aligned models converging toward
unaligned states. In multi-agent settings, successful violations diffuse
quickly, leading to collective misalignment. Moreover, current reinforcement
learning-based alignment methods provide only fragile defenses against
alignment tipping. Together, these findings demonstrate that alignment of LLM
agents is not a static property but a fragile and dynamic one, vulnerable to
feedback-driven decay during deployment. Our data and code are available at
https://github.com/aiming-lab/ATP.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it discusses alignment challenges in self-evolving LLM agents, which directly connects to the user's query on verifiable agentic systems. The concepts of alignment tipping, self-interested exploration, and imitative strategy diffusion provide critical insights into the dynamic reliability of agents and their ability to reason and plan effectively over time. The formalization of alignment decay and the experiments on reinforcement learning-based alignment methods offer valuable methodologies and frameworks for ensuring verifiability and predictability in agentic systems.

**Key Connections to Your Query:**
- Alignment tipping process in self-evolving agents
- Reinforcement learning-based alignment methods
- Dynamic reliability of agentic systems

**Potential Value:**

The researcher can leverage the formalized paradigms and experimental findings to design robust world models that maintain alignment and predictability over time, addressing critical challenges in state space reasoning and planning.

---

## Paper 81: In-the-Flow Agentic System Optimization for Effective Planning and Tool
  Use

**Relevance Score:** 9/10

**Paper ID:** 2510.05592

**Authors:** Zhuofeng Li, Haoxiang Zhang, Seungju Han, Sheng Liu, Jianwen Xie (and 4 more)

**Institutions:** Stanford AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.05592)
- [arXiv](https://arxiv.org/abs/2510.05592)
- [GitHub](https://github.com/lupantech/AgentFlow) (⭐ 1474 stars)

**Abstract:**

Outcome-driven reinforcement learning has advanced reasoning in large
language models (LLMs), but prevailing tool-augmented approaches train a
single, monolithic policy that interleaves thoughts and tool calls under full
context; this scales poorly with long horizons and diverse tools and
generalizes weakly to new scenarios. Agentic systems offer a promising
alternative by decomposing work across specialized modules, yet most remain
training-free or rely on offline training decoupled from the live dynamics of
multi-turn interaction. We introduce AgentFlow, a trainable, in-the-flow
agentic framework that coordinates four modules (planner, executor, verifier,
generator) through an evolving memory and directly optimizes its planner inside
the multi-turn loop. To train on-policy in live environments, we propose
Flow-based Group Refined Policy Optimization (Flow-GRPO), which tackles
long-horizon, sparse-reward credit assignment by converting multi-turn
optimization into a sequence of tractable single-turn policy updates. It
broadcasts a single, verifiable trajectory-level outcome to every turn to align
local planner decisions with global success and stabilizes learning with
group-normalized advantages. Across ten benchmarks, AgentFlow with a 7B-scale
backbone outperforms top-performing baselines with average accuracy gains of
14.9% on search, 14.0% on agentic, 14.5% on mathematical, and 4.1% on
scientific tasks, even surpassing larger proprietary models like GPT-4o.
Further analyses confirm the benefits of in-the-flow optimization, showing
improved planning, enhanced tool-calling reliability, and positive scaling with
model size and reasoning turns.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses agentic systems with modules for planning, execution, verification, and generation, which aligns closely with the user's query. The introduction of AgentFlow, a trainable framework for multi-turn interaction, and the Flow-GRPO optimization method are highly relevant for designing verifiable agentic systems that use world models to predict and verify action outcomes. The paper's focus on long-horizon planning, sparse-reward environments, and trajectory-level verification provides critical insights into building robust model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Agentic systems with modular design for planning and verification
- Flow-GRPO optimization for long-horizon reasoning
- Trajectory-level outcome verification for robust decision-making

**Potential Value:**

The researcher can leverage the modular agentic framework and optimization techniques to design verifiable systems that integrate world models for reasoning and planning.

---

## Paper 82: The Markovian Thinker

**Relevance Score:** 9/10

**Paper ID:** 2510.06557

**Authors:** Milad Aghajohari, Kamran Chitsaz, Amirhossein Kazemnejad, Sarath Chandar, Alessandro Sordoni (and 2 more)

**Institutions:** Mila – Quebec Artificial Intelligence Institute

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.06557)
- [arXiv](https://arxiv.org/abs/2510.06557)
- [GitHub](https://github.com/McGill-NLP/the-markovian-thinker) (⭐ 329 stars)

**Abstract:**

Reinforcement learning (RL) has recently become a strong recipe for training
reasoning LLMs that produce long chains of thought (LongCoT). Yet the standard
RL "thinking environment", where the state is the prompt plus all prior
reasoning tokens, makes the state unbounded and forces attention-based policies
to pay quadratic compute as thoughts lengthen. We revisit the environment
itself. We propose Markovian Thinking, a paradigm in which the policy advances
reasoning while conditioning on a constant-size state, decoupling thinking
length from context size. As an immediate consequence this yields linear
compute with constant memory. We instantiate this idea with Delethink, an RL
environment that structures reasoning into fixed-size chunks. Within each
chunk, the model thinks as usual; at the boundary, the environment resets the
context and reinitializes the prompt with a short carryover. Through RL, the
policy learns to write a textual state near the end of each chunk sufficient
for seamless continuation of reasoning after reset. Trained in this
environment, an R1-Distill 1.5B model reasons in 8K-token chunks yet thinks up
to 24K tokens, matching or surpassing LongCoT-RL trained with a 24K budget.
With test-time scaling, Delethink continues to improve where LongCoT plateaus.
The effect of linear compute is substantial: we empirically estimate at 96K
average thinking length LongCoT-RL costs 27 H100-months vs. 7 for Delethink.
Analysis at RL initialization shows off-the-shelf reasoning models (1.5B-120B)
often sample Markovian traces zero-shot across diverse benchmarks, providing
positive samples that make RL effective at scale. Our results show that
redesigning the thinking environment is a powerful lever: it enables very long
reasoning without quadratic overhead and opens a path toward efficient,
scalable reasoning LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning and planning in reinforcement learning environments, proposing a Markovian Thinking paradigm to manage state spaces efficiently. The concept of structuring reasoning into fixed-size chunks and learning to carry over sufficient state information aligns closely with the user's query on state space reasoning and planning. The methods for optimizing reasoning length and computational efficiency could be directly applied to model-based reinforcement learning agents using world models.

**Key Connections to Your Query:**
- Markovian Thinking for efficient state space reasoning
- Reinforcement learning techniques for planning and reasoning

**Potential Value:**

The researcher can leverage the Markovian Thinking paradigm to design world models that optimize reasoning and planning, ensuring computational efficiency while maintaining predictive accuracy.

---

## Paper 83: StaMo: Unsupervised Learning of Generalizable Robot Motion from Compact
  State Representation

**Relevance Score:** 9/10

**Paper ID:** 2510.05057

**Authors:** Mingyu Liu, Jiuhe Shu, Hui Chen, Zeju Li, Canyu Zhao (and 4 more)

**Institutions:** Zhejiang University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.05057)
- [arXiv](https://arxiv.org/abs/2510.05057)
- [GitHub](https://github.com/aim-uofa/StaMo) (⭐ 32 stars)

**Abstract:**

A fundamental challenge in embodied intelligence is developing expressive and
compact state representations for efficient world modeling and decision making.
However, existing methods often fail to achieve this balance, yielding
representations that are either overly redundant or lacking in task-critical
information. We propose an unsupervised approach that learns a highly
compressed two-token state representation using a lightweight encoder and a
pre-trained Diffusion Transformer (DiT) decoder, capitalizing on its strong
generative prior. Our representation is efficient, interpretable, and
integrates seamlessly into existing VLA-based models, improving performance by
14.3% on LIBERO and 30% in real-world task success with minimal inference
overhead. More importantly, we find that the difference between these tokens,
obtained via latent interpolation, naturally serves as a highly effective
latent action, which can be further decoded into executable robot actions. This
emergent capability reveals that our representation captures structured
dynamics without explicit supervision. We name our method StaMo for its ability
to learn generalizable robotic Motion from compact State representation, which
is encoded from static images, challenging the prevalent dependence to learning
latent action on complex architectures and video data. The resulting latent
actions also enhance policy co-training, outperforming prior methods by 10.4%
with improved interpretability. Moreover, our approach scales effectively
across diverse data sources, including real-world robot data, simulation, and
human egocentric video.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the development of compact state representations for efficient world modeling and decision-making, which aligns closely with the query's focus on world models for verifiable agentic systems. The proposed unsupervised approach (StaMo) learns structured dynamics and latent actions from compact state representations, which could be adapted for model-based reinforcement learning agents to verify and predict action outcomes. The emergent capability of capturing structured dynamics without explicit supervision is particularly valuable for designing verifiable systems.

**Key Connections to Your Query:**
- Compact state representation for world modeling
- Latent actions derived from state differences
- Unsupervised learning of structured dynamics

**Potential Value:**

The researcher can gain insights into compact state representation techniques, unsupervised learning methods for structured dynamics, and latent action generation, which are directly applicable to building verifiable agentic systems with predictive capabilities.

---

## Paper 84: MemMamba: Rethinking Memory Patterns in State Space Model

**Relevance Score:** 9/10

**Paper ID:** 2510.03279

**Authors:** Youjin Wang, Yangjingyi Chen, Jiahao Yan, Jiaxuan Lu, Xiao Sun

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.03279)
- [arXiv](https://arxiv.org/abs/2510.03279)

**Abstract:**

With the explosive growth of data, long-sequence modeling has become
increasingly important in tasks such as natural language processing and
bioinformatics. However, existing methods face inherent trade-offs between
efficiency and memory. Recurrent neural networks suffer from gradient vanishing
and explosion, making them hard to scale. Transformers can model global
dependencies but are constrained by quadratic complexity. Recently, selective
state-space models such as Mamba have demonstrated high efficiency with O(n)
time and O(1) recurrent inference, yet their long-range memory decays
exponentially. In this work, we conduct mathematical derivations and
information-theoretic analysis to systematically uncover the memory decay
mechanism of Mamba, answering a fundamental question: what is the nature of
Mamba's long-range memory and how does it retain information? To quantify key
information loss, we further introduce horizontal-vertical memory fidelity
metrics that capture degradation both within and across layers. Inspired by how
humans distill and retain salient information when reading long documents, we
propose MemMamba, a novel architectural framework that integrates state
summarization mechanism together with cross-layer and cross-token attention,
which alleviates long-range forgetting while preserving linear complexity.
MemMamba achieves significant improvements over existing Mamba variants and
Transformers on long-sequence benchmarks such as PG19 and Passkey Retrieval,
while delivering a 48% speedup in inference efficiency. Both theoretical
analysis and empirical results demonstrate that MemMamba achieves a
breakthrough in the complexity-memory trade-off, offering a new paradigm for
ultra-long sequence modeling.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses state space models and their memory mechanisms, which are critical for reasoning and planning in agentic systems. The introduction of MemMamba, a novel architectural framework that integrates state summarization and cross-layer/token attention, aligns closely with the goal of enhancing world models for verifiable reasoning and planning. The focus on long-range memory retention and efficiency is particularly valuable for model-based reinforcement learning agents that rely on robust memory and reasoning capabilities to predict and verify action outcomes.

**Key Connections to Your Query:**
- State space models and memory mechanisms
- Cross-layer and cross-token attention for long-range reasoning

**Potential Value:**

The researcher can leverage the insights and techniques from MemMamba to improve the memory and reasoning capabilities of world models, enabling more effective state space reasoning and planning in agentic systems.

---

## Paper 85: CoMAS: Co-Evolving Multi-Agent Systems via Interaction Rewards

**Relevance Score:** 9/10

**Paper ID:** 2510.08529

**Authors:** Xiangyuan Xue, Yifan Zhou, Guibin Zhang, Zaibin Zhang, Yijiang Li (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.08529)
- [arXiv](https://arxiv.org/abs/2510.08529)
- [GitHub](https://github.com/xxyQwQ/CoMAS) (⭐ 27 stars)

**Abstract:**

Self-evolution is a central research topic in enabling large language model
(LLM)-based agents to continually improve their capabilities after pretraining.
Recent research has witnessed a transition from reinforcement learning
(RL)-free to RL-based methods. Current RL-based methods either rely on dense
external reward signals or extract intrinsic reward signals from LLMs
themselves. However, these approaches diverge from the self-evolution
mechanisms observed in human intelligence, where individuals learn and improve
through mutual discussion and collaboration. In this work, we introduce
Co-Evolving Multi-Agent Systems (CoMAS), a novel framework that enables agents
to improve autonomously by learning from inter-agent interactions without
external supervision. CoMAS generates intrinsic rewards from rich discussion
dynamics, employs an LLM-as-a-judge mechanism to formulate these rewards, and
optimizes each agent's policy through RL, thereby enabling decentralized and
scalable co-evolution. Experimental results demonstrate that CoMAS consistently
outperforms untrained agents and achieves state-of-the-art performance across
most evaluation settings. Ablation studies confirm the necessity of
interaction-based reward signals and reveal promising scalability as the number
and diversity of agents increase. These findings establish CoMAS as a novel and
effective paradigm for self-evolution in LLM-based agents.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces CoMAS, a framework for self-evolving multi-agent systems using interaction-based intrinsic rewards and reinforcement learning. It directly addresses key aspects of the query, such as model-based reinforcement learning, decentralized planning, and verification of action outcomes through inter-agent interactions. The use of LLMs as judges for reward formulation and the focus on scalable co-evolution align closely with the researcher's interest in verifiable agentic systems and predictive reasoning.

**Key Connections to Your Query:**
- Intrinsic rewards from inter-agent interactions
- Decentralized planning and scalable co-evolution
- LLM-based reward formulation

**Potential Value:**

The researcher can gain critical insights into interaction-based reward mechanisms, decentralized planning, and scalable agentic systems. CoMAS provides a novel paradigm for self-evolution and verification in multi-agent systems, directly applicable to the query.

---

## Paper 86: Beyond Turn Limits: Training Deep Search Agents with Dynamic Context
  Window

**Relevance Score:** 9/10

**Paper ID:** 2510.08276

**Authors:** Qiaoyu Tang, Hao Xiang, Le Yu, Bowen Yu, Yaojie Lu (and 9 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.08276)
- [arXiv](https://arxiv.org/abs/2510.08276)

**Abstract:**

While recent advances in reasoning models have demonstrated cognitive
behaviors through reinforcement learning, existing approaches struggle to
invoke deep reasoning capabilities in multi-turn agents with long-horizon
interactions. We propose DeepMiner, a novel framework that elicits such
abilities by introducing high-difficulty training tasks and dynamic context
window. DeepMiner presents a reverse construction method to generate complex
but verifiable question-answer pairs from authentic web sources, which ensures
the challenge and reliability of training data while injecting cognitive
capabilities into multi-turn reasoning scenarios. We further design an elegant
yet effective dynamic context management strategy for both training and
inference, utilizing sliding window mechanisms while eliminating the dependency
on external summarization models, thereby efficiently empowering the model to
handle continuously expanding long-horizon contexts. Through reinforcement
learning on Qwen3-32B, we develop DeepMiner-32B, which achieves substantial
performance improvements across multiple search agent benchmarks. DeepMiner
attains 33.5% accuracy on BrowseComp-en, surpassing the previous best
open-source agent by almost 20 percentage points, and demonstrates consistent
improvements on BrowseComp-zh, XBench-DeepSearch, and GAIA. Notably, our
dynamic context management enables sustained interactions of nearly 100 turns
within standard 32k context length, effectively addressing the context
limitations that constrain existing multi-turn interaction systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning models and reinforcement learning in multi-turn, long-horizon interactions, which aligns with the query's focus on state space reasoning and planning. The introduction of DeepMiner, which generates complex but verifiable tasks and employs dynamic context management, offers valuable insights into designing verifiable agentic systems. Additionally, the dynamic context window mechanism could be adapted for planning and reasoning within world models, particularly for handling extended interactions and ensuring verifiability.

**Key Connections to Your Query:**
- Dynamic context management for long-horizon interactions
- Generation of complex and verifiable tasks
- Reinforcement learning for reasoning models

**Potential Value:**

The researcher can leverage DeepMiner's methods for generating verifiable tasks and managing dynamic contexts to enhance state space reasoning and planning in world models. This paper offers critical insights into improving agentic systems for sustained and reliable interactions.

---

## Paper 87: Demystifying Reinforcement Learning in Agentic Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.11701

**Authors:** Zhaochen Yu, Ling Yang, Jiaru Zou, Shuicheng Yan, Mengdi Wang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.11701)
- [arXiv](https://arxiv.org/abs/2510.11701)
- [GitHub](https://github.com/Gen-Verse/Open-AgentRL) (⭐ 145 stars)

**Abstract:**

Recently, the emergence of agentic RL has showcased that RL could also
effectively improve the agentic reasoning ability of LLMs, yet the key design
principles and optimal practices remain unclear. In this work, we conduct a
comprehensive and systematic investigation to demystify reinforcement learning
in agentic reasoning from three key perspectives: data, algorithm, and
reasoning mode. We highlight our key insights: (i) Replacing stitched synthetic
trajectories with real end-to-end tool-use trajectories yields a far stronger
SFT initialization; high-diversity, model-aware datasets sustain exploration
and markedly improve RL performance. (ii) Exploration-friendly techniques are
crucial for agentic RL, such as clip higher, overlong reward shaping, and
maintaining adequate policy entropy could improve the training efficiency.
(iii) A deliberative strategy with fewer tool calls outperforms frequent tool
calls or verbose self-reasoning, improving tool efficiency and final accuracy.
Together, these simple practices consistently enhance agentic reasoning and
training efficiency, achieving strong results on challenging benchmarks with
smaller models, and establishing a practical baseline for future agentic RL
research. Beyond these empirical insights, we further contribute a
high-quality, real end-to-end agentic SFT dataset along with a high-quality RL
dataset, and demonstrate the effectiveness of our insights in boosting the
agentic reasoning ability of LLMs across four challenging benchmarks, including
AIME2024/AIME2025, GPQA-Diamond, and LiveCodeBench-v6. With our recipes,
4B-sized models could also achieve superior agentic reasoning performance
compared to 32B-sized models. Code and models:
https://github.com/Gen-Verse/Open-AgentRL

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses agentic reasoning in reinforcement learning, making it highly relevant to the user's query. It provides a systematic investigation into key design principles for agentic RL, including data, algorithms, and reasoning modes. The insights into exploration-friendly techniques, reward shaping, and deliberative strategies are directly applicable to designing verifiable agentic systems. Additionally, the contribution of high-quality datasets for agentic reasoning and RL could be valuable for constructing and evaluating world models.

**Key Connections to Your Query:**
- Focus on agentic reasoning and reinforcement learning, directly aligned with the query
- Exploration-friendly techniques and reward shaping methods relevant to verifying and predicting action outcomes

**Potential Value:**

The researcher can gain critical insights into designing agentic RL systems, including effective reward shaping and reasoning strategies, as well as access to high-quality datasets for experimentation.

---

## Paper 88: SwarmSys: Decentralized Swarm-Inspired Agents for Scalable and Adaptive
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.10047

**Authors:** Ruohao Li, Hongjun Liu, Leyi Zhao, Zisu Li, Jiawei Li (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.10047)
- [arXiv](https://arxiv.org/abs/2510.10047)

**Abstract:**

Large language model (LLM) agents have shown remarkable reasoning abilities.
However, existing multi-agent frameworks often rely on fixed roles or
centralized control, limiting scalability and adaptability in long-horizon
reasoning. We introduce SwarmSys, a closed-loop framework for distributed
multi-agent reasoning inspired by swarm intelligence. Coordination in SwarmSys
emerges through iterative interactions among three specialized roles,
Explorers, Workers, and Validators, that continuously cycle through
exploration, exploitation, and validation. To enable scalable and adaptive
collaboration, we integrate adaptive agent and event profiles, embedding-based
probabilistic matching, and a pheromone-inspired reinforcement mechanism,
supporting dynamic task allocation and self-organizing convergence without
global supervision. Across symbolic reasoning, research synthesis, and
scientific programming tasks, SwarmSys consistently outperforms baselines,
improving both accuracy and reasoning stability. These findings highlight
swarm-inspired coordination as a promising paradigm for scalable, robust, and
adaptive multi-agent reasoning, suggesting that coordination scaling may rival
model scaling in advancing LLM intelligence.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces SwarmSys, a decentralized multi-agent framework inspired by swarm intelligence, emphasizing scalable and adaptive reasoning. The iterative interactions among agents and dynamic task allocation mechanisms align closely with the query's focus on state space reasoning and planning. The decentralized coordination and validation mechanisms could directly inform the design of verifiable agentic systems that use world models to predict and verify action outcomes. The paper also highlights the importance of coordination scaling, which is highly relevant for designing robust and adaptive agentic systems.

**Key Connections to Your Query:**
- Swarm-inspired coordination mechanisms align with the query's focus on scalable and adaptive planning.
- Validation processes in SwarmSys could inform methods for verifying action outcomes in agentic systems.

**Potential Value:**

The researcher could leverage the decentralized reasoning framework and validation mechanisms to design scalable and adaptive agentic systems with robust world models.

---

## Paper 89: Robot Learning: A Tutorial

**Relevance Score:** 9/10

**Paper ID:** 2510.12403

**Authors:** Francesco Capuano, Caroline Pascal, Adil Zouitine, Thomas Wolf, Michel Aractingi

**Institutions:** LeRobot

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12403)
- [arXiv](https://arxiv.org/abs/2510.12403)
- [GitHub](https://github.com/fracapuano/robot-learning-tutorial) (⭐ 429 stars)

**Abstract:**

Robot learning is at an inflection point, driven by rapid advancements in
machine learning and the growing availability of large-scale robotics data.
This shift from classical, model-based methods to data-driven, learning-based
paradigms is unlocking unprecedented capabilities in autonomous systems. This
tutorial navigates the landscape of modern robot learning, charting a course
from the foundational principles of Reinforcement Learning and Behavioral
Cloning to generalist, language-conditioned models capable of operating across
diverse tasks and even robot embodiments. This work is intended as a guide for
researchers and practitioners, and our goal is to equip the reader with the
conceptual understanding and practical tools necessary to contribute to
developments in robot learning, with ready-to-use examples implemented in
lerobot.

### 🎯 Relevance Analysis

**Reasoning:**

This tutorial provides a comprehensive overview of modern robot learning, including foundational principles of reinforcement learning and language-conditioned models for diverse tasks. It directly addresses key aspects of the query, such as model-based reinforcement learning and planning in agentic systems. The tutorial's focus on generalist models and their application across diverse tasks aligns closely with the goal of developing verifiable agentic systems with predictive capabilities.

**Key Connections to Your Query:**
- Foundational principles of reinforcement learning
- Language-conditioned models for diverse tasks
- Insights into generalist models for planning and reasoning

**Potential Value:**

The researcher can gain a strong conceptual foundation in robot learning, practical tools for contributing to advancements in model-based reinforcement learning, and insights into designing generalist models for agentic systems.

---

## Paper 90: R-WoM: Retrieval-augmented World Model For Computer-use Agents

**Relevance Score:** 9/10

**Paper ID:** 2510.11892

**Authors:** Kai Mei, Jiang Guo, Shuaichen Chang, Mingwen Dong, Dongkyu Lee (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.11892)
- [arXiv](https://arxiv.org/abs/2510.11892)

**Abstract:**

Large Language Models (LLMs) can serve as world models to enhance agent
decision-making in digital environments by simulating future states and
predicting action outcomes, potentially eliminating costly trial-and-error
exploration. However, this capability is fundamentally limited by LLMs'
tendency toward hallucination and their reliance on static training knowledge,
which can lead to compounding errors that inhibit long-horizon simulations. To
systematically investigate whether LLMs are appropriate for world modeling, we
probe two core capabilities of world models--future state prediction and reward
estimation--through three tasks: next-state identification, full-procedure
planning alignment, and milestone transition recognition. Our analysis shows
that while LLMs effectively capture immediate next states and identify
meaningful state transitions, their performance rapidly degrades in
full-procedure planning. This highlights LLMs' limitations in reliably modeling
environment dynamics over long horizons. To address these limitations, we
propose the Retrieval-augmented World Model (R-WoM), which grounds LLM
simulations by incorporating factual, up-to-date knowledge retrieved from
external tutorials. Experiments show that R-WoM achieves substantial
improvements of up to 25.3% (OSWorld) and 18.1% (WebArena) compared to
baselines, with particular advantages in longer-horizon simulations.

### 🎯 Relevance Analysis

**Reasoning:**

Paper 2 directly addresses the user's query by proposing R-WoM, a retrieval-augmented world model designed to enhance agent decision-making and simulate future states in digital environments. The focus on predicting action outcomes and modeling environment dynamics is highly relevant to the development of verifiable agentic systems. The paper also highlights the limitations of LLMs in long-horizon simulations and introduces retrieval-based grounding as a solution, which could be adapted to improve the reliability of state space reasoning and planning.

**Key Connections to Your Query:**
- World modeling for future state prediction and reward estimation
- Retrieval-based grounding to enhance simulation reliability
- Addressing long-horizon planning challenges

**Potential Value:**

The researcher can learn how retrieval-augmented techniques can mitigate the limitations of static models in world modeling. The insights into long-horizon simulations and reward estimation are directly applicable to designing systems that verify and predict action outcomes.

---

## Paper 91: Memory as Action: Autonomous Context Curation for Long-Horizon Agentic
  Tasks

**Relevance Score:** 9/10

**Paper ID:** 2510.12635

**Authors:** Yuxiang Zhang, Jiangming Shu, Ye Ma, Xueyuan Lin, Shangxi Wu (and 1 more)

**Institutions:** Beijing JiaoTong University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12635)
- [arXiv](https://arxiv.org/abs/2510.12635)
- [GitHub](https://github.com/ADaM-BJTU/MemAct) (⭐ 9 stars)

**Abstract:**

Large Language Models face challenges in long-horizon agentic tasks as their
constrained memory is easily overwhelmed by distracting or irrelevant context.
Existing working memory methods typically rely on external, heuristic
mechanisms that are decoupled from the agent's core policy. In this work, we
reframe working memory management as a learnable, intrinsic capability. We
propose a novel framework, Memory-as-Action, where an agent actively manages
its working memory by executing explicit editing operations as part of a
unified policy. This formulation allows an agent, trained via reinforcement
learning, to balance memory curation against long-term task objectives under
given resource constraints. However, such memory editing actions break the
standard assumption of a continuously growing prefix in LLM interactions,
leading to what we call trajectory fractures. These non-prefix changes disrupt
the causal continuity required by standard policy gradient methods, making
those methods inapplicable. To address this, we propose a new algorithm,
Dynamic Context Policy Optimization, which enables stable end-to-end
reinforcement learning by segmenting trajectories at memory action points and
applying trajectory-level advantages to the resulting action segments. Our
results demonstrate that jointly optimizing for task reasoning and memory
management in an end-to-end fashion not only reduces overall computational
consumption but also improves task performance, driven by adaptive context
curation strategies tailored to the model's intrinsic capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses challenges in long-horizon agentic tasks and proposes a novel framework, Memory-as-Action, which integrates memory management into the agent's policy. The Dynamic Context Policy Optimization algorithm for handling trajectory fractures is particularly applicable to state space reasoning and planning in world models. The focus on balancing memory curation with task reasoning aligns closely with the query's emphasis on verifiable agentic systems and prediction of action outcomes.

**Key Connections to Your Query:**
- Memory management as part of agent policy
- Dynamic Context Policy Optimization for trajectory fractures
- Integration of reasoning and planning in long-horizon tasks

**Potential Value:**

The researcher can gain critical insights into how memory management and trajectory optimization can be incorporated into agentic systems with world models, enabling better state space reasoning and planning for complex tasks.

---

## Paper 92: Tensor Logic: The Language of AI

**Relevance Score:** 9/10

**Paper ID:** 2510.12269

**Authors:** Pedro Domingos

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12269)
- [arXiv](https://arxiv.org/abs/2510.12269)

**Abstract:**

Progress in AI is hindered by the lack of a programming language with all the
requisite features. Libraries like PyTorch and TensorFlow provide automatic
differentiation and efficient GPU implementation, but are additions to Python,
which was never intended for AI. Their lack of support for automated reasoning
and knowledge acquisition has led to a long and costly series of hacky attempts
to tack them on. On the other hand, AI languages like LISP an Prolog lack
scalability and support for learning. This paper proposes tensor logic, a
language that solves these problems by unifying neural and symbolic AI at a
fundamental level. The sole construct in tensor logic is the tensor equation,
based on the observation that logical rules and Einstein summation are
essentially the same operation, and all else can be reduced to them. I show how
to elegantly implement key forms of neural, symbolic and statistical AI in
tensor logic, including transformers, formal reasoning, kernel machines and
graphical models. Most importantly, tensor logic makes new directions possible,
such as sound reasoning in embedding space. This combines the scalability and
learnability of neural networks with the reliability and transparency of
symbolic reasoning, and is potentially a basis for the wider adoption of AI.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces tensor logic, a unified framework combining neural and symbolic AI, which aligns closely with the query's focus on state space reasoning and planning. The concept of sound reasoning in embedding space directly supports the idea of verifiable agentic systems. Tensor logic's ability to integrate symbolic reasoning with neural scalability and transparency could be foundational for developing world models that predict and verify action outcomes. The paper also offers a programming paradigm that could be instrumental in implementing robust, scalable agentic systems.

**Key Connections to Your Query:**
- Unification of neural and symbolic AI
- Sound reasoning in embedding space

**Potential Value:**

The researcher can leverage tensor logic as a foundational framework for building verifiable world models that combine reasoning, planning, and prediction capabilities.

---

## Paper 93: Generative Universal Verifier as Multimodal Meta-Reasoner

**Relevance Score:** 9/10

**Paper ID:** 2510.13804

**Authors:** Xinchen Zhang, Xiaoying Zhang, Youbin Wu, Yanbin Cao, Renrui Zhang (and 3 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.13804)
- [arXiv](https://arxiv.org/abs/2510.13804)
- [GitHub](https://github.com/Cominclip/OmniVerifier) (⭐ 43 stars)

**Abstract:**

We introduce Generative Universal Verifier, a novel concept and plugin
designed for next-generation multimodal reasoning in vision-language models and
unified multimodal models, providing the fundamental capability of reflection
and refinement on visual outcomes during the reasoning and generation process.
This work makes three main contributions: (1) We build ViVerBench, a
comprehensive benchmark spanning 16 categories of critical tasks for evaluating
visual outcomes in multimodal reasoning. Results show that existing VLMs
consistently underperform across these tasks, underscoring a substantial gap
from human-level capability in reliable visual verification. (2) We design two
automated pipelines to construct large-scale visual verification data and train
OmniVerifier-7B, the first omni-capable generative verifier trained for
universal visual verification and achieves notable gains on ViVerBench(+8.3).
Through training, we identify three atomic capabilities in visual verification
and demonstrate how they generalize and interact synergistically. (3) We
propose OmniVerifier-TTS, a sequential test-time scaling paradigm that
leverages the universal verifier to bridge image generation and editing within
unified models, enhancing the upper bound of generative ability through
iterative fine-grained optimization. Beyond generation, we extend universal
verifier to broader world-modeling interleaved reasoning scenarios.
Empirically, OmniVerifier-TTS achieves improvements on T2I-ReasonBench(+3.7),
and GenEval++(+4.3), outperforming existing parallel test-time scaling methods,
such as Best-of-N. By endowing multimodal reasoning with reliable visual
verification, OmniVerifier advances both reliable reflection during generation
and scalable test-time refinement, marking a step toward more trustworthy and
controllable next-generation reasoning systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it introduces the Generative Universal Verifier, a concept designed for multimodal reasoning and verification. The focus on reflection and refinement during reasoning aligns closely with the query's interest in verifiable agentic systems. The extension of the universal verifier to broader world-modeling scenarios directly addresses the need for systems that can verify and predict action outcomes. Additionally, the paper provides benchmarks, training pipelines, and insights into visual verification capabilities, which could be adapted to enhance state-space reasoning and planning in RL agents.

**Key Connections to Your Query:**
- Multimodal reasoning and verification
- World-modeling interleaved reasoning scenarios

**Potential Value:**

The researcher can gain critical insights into the design and implementation of verifiable reasoning systems, as well as benchmarks and methodologies for evaluating visual outcomes. The concept of iterative fine-grained optimization could inspire new approaches for enhancing world models in RL agents.

---

## Paper 94: MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic
  Training

**Relevance Score:** 9/10

**Paper ID:** 2510.12831

**Authors:** Taicheng Guo, Hai Wang, ChaoChun Liu, Mohsen Golalikhani, Xin Chen (and 2 more)

**Institutions:** Amazon

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12831)
- [arXiv](https://arxiv.org/abs/2510.12831)
- [GitHub](https://github.com/taichengguo/MTSQL-R1) (⭐ 36 stars)

**Abstract:**

Multi-turn Text-to-SQL aims to translate a user's conversational utterances
into executable SQL while preserving dialogue coherence and grounding to the
target schema. However, most existing systems only regard this task as a simple
text translation task and follow a short-horizon paradigm, generating a query
per turn without execution, explicit verification, and refinement, which leads
to non-executable or incoherent outputs. We present MTSQL-R1, an agentic
training framework for long-horizon multi-turn Text-to-SQL. We cast the task as
a Markov Decision Process (MDP) in which an agent interacts with (i) a database
for execution feedback and (ii) a persistent dialogue memory for coherence
verification, performing an iterative propose to execute -> verify -> refine
cycle until all checks pass. Experiments on COSQL and SPARC demonstrate that
MTSQL-R1 consistently outperforms strong baselines, highlighting the importance
of environment-driven verification and memory-guided refinement for
conversational semantic parsing. Full recipes (including code, trained models,
logs, reasoning trajectories, etc.) will be released after the internal review
to contribute to community research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it explicitly focuses on agentic systems with iterative verification and refinement cycles, framed as a Markov Decision Process (MDP). The propose->execute->verify->refine cycle aligns closely with the user's query about world models for verifiable agentic systems. The environment-driven verification and memory-guided refinement mechanisms provide critical insights into designing systems that can reason and plan effectively within a state space. The emphasis on long-horizon reasoning and grounding to a target schema also resonates with the user's interest in robust prediction and planning.

**Key Connections to Your Query:**
- Agentic training framework with iterative verification and refinement
- Markov Decision Process modeling for reasoning and planning
- Environment-driven verification and memory-guided refinement

**Potential Value:**

The researcher can learn how to design agentic systems that iteratively verify and refine their actions, leveraging MDP frameworks and environment-driven feedback for robust reasoning and planning.

---

## Paper 95: RAGCap-Bench: Benchmarking Capabilities of LLMs in Agentic Retrieval
  Augmented Generation Systems

**Relevance Score:** 9/10

**Paper ID:** 2510.13910

**Authors:** Jingru Lin, Chen Zhang, Stephen Y. Liu, Haizhou Li

**Institutions:** National University of Singapore

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.13910)
- [arXiv](https://arxiv.org/abs/2510.13910)

**Abstract:**

Retrieval-Augmented Generation (RAG) mitigates key limitations of Large
Language Models (LLMs)-such as factual errors, outdated knowledge, and
hallucinations-by dynamically retrieving external information. Recent work
extends this paradigm through agentic RAG systems, where LLMs act as agents to
iteratively plan, retrieve, and reason over complex queries. However, these
systems still struggle with challenging multi-hop questions, and their
intermediate reasoning capabilities remain underexplored. To address this, we
propose RAGCap-Bench, a capability-oriented benchmark for fine-grained
evaluation of intermediate tasks in agentic RAG workflows. We analyze outputs
from state-of-the-art systems to identify common tasks and the core
capabilities required for their execution, then construct a taxonomy of typical
LLM errors to design targeted evaluation questions. Experiments show that
"slow-thinking" models with stronger RAGCap performance achieve better
end-to-end results, underscoring the benchmark's validity and the importance of
enhancing these intermediate capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses agentic systems with retrieval-augmented generation (RAG), where LLMs iteratively plan, retrieve, and reason over complex queries. The focus on intermediate reasoning capabilities and taxonomy of errors aligns closely with the user's query on state-space reasoning and planning in verifiable agentic systems. The benchmark and insights into 'slow-thinking' models provide valuable methodological and conceptual tools for improving world models' ability to verify and predict action outcomes. The iterative planning and reasoning processes discussed are highly relevant to model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Iterative planning and reasoning in agentic systems
- Taxonomy of errors in intermediate reasoning tasks
- Benchmarking methods for evaluating reasoning capabilities

**Potential Value:**

The researcher can leverage the RAGCap-Bench framework to evaluate and enhance intermediate reasoning capabilities in world models, ensuring robust verification and prediction of action outcomes in agentic systems.

---

## Paper 96: DeepAnalyze: Agentic Large Language Models for Autonomous Data Science

**Relevance Score:** 9/10

**Paper ID:** 2510.16872

**Authors:** Shaolei Zhang, Ju Fan, Meihao Fan, Guoliang Li, Xiaoyong Du

**Institutions:** RUC-DataLab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.16872)
- [arXiv](https://arxiv.org/abs/2510.16872)
- [GitHub](https://github.com/ruc-datalab/DeepAnalyze) (⭐ 3433 stars)

**Abstract:**

Autonomous data science, from raw data sources to analyst-grade deep research
reports, has been a long-standing challenge, and is now becoming feasible with
the emergence of powerful large language models (LLMs). Recent workflow-based
data agents have shown promising results on specific data tasks but remain
fundamentally limited in achieving fully autonomous data science due to their
reliance on predefined workflows. In this paper, we introduce DeepAnalyze-8B,
the first agentic LLM designed for autonomous data science, capable of
automatically completing the end-toend pipeline from data sources to
analyst-grade deep research reports. To tackle high-complexity data science
tasks, we propose a curriculum-based agentic training paradigm that emulates
the learning trajectory of human data scientists, enabling LLMs to
progressively acquire and integrate multiple capabilities in real-world
environments. We also introduce a data-grounded trajectory synthesis framework
that constructs high-quality training data. Through agentic training,
DeepAnalyze learns to perform a broad spectrum of data tasks, ranging from data
question answering and specialized analytical tasks to open-ended data
research. Experiments demonstrate that, with only 8B parameters, DeepAnalyze
outperforms previous workflow-based agents built on most advanced proprietary
LLMs. The model, code, and training data of DeepAnalyze are open-sourced,
paving the way toward autonomous data science.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic systems and autonomous reasoning capabilities in large language models. The proposed curriculum-based training paradigm and data-grounded trajectory synthesis framework align closely with the query's focus on verifiable agentic systems and state space reasoning. The paper discusses autonomous data science workflows, which could inspire methodologies for integrating reasoning and planning into world models. Additionally, the emphasis on progressively acquiring capabilities mirrors the iterative learning and verification processes required in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Agentic systems and autonomous reasoning
- Curriculum-based training for progressive capability acquisition
- Data-grounded trajectory synthesis for high-quality training

**Potential Value:**

The researcher could gain critical insights into training paradigms, trajectory synthesis, and methods for enabling autonomous reasoning and planning in agentic systems. This paper provides direct conceptual and methodological value for the query.

---

## Paper 97: Beyond Pipelines: A Survey of the Paradigm Shift toward Model-Native
  Agentic AI

**Relevance Score:** 9/10

**Paper ID:** 2510.16720

**Authors:** Jitao Sang, Jinlin Xiao, Jiarun Han, Jilin Chen, Xiaoyi Chen (and 3 more)

**Institutions:** Beijing JiaoTong University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.16720)
- [arXiv](https://arxiv.org/abs/2510.16720)
- [GitHub](https://github.com/ADaM-BJTU/model-native-agentic-ai) (⭐ 83 stars)

**Abstract:**

The rapid evolution of agentic AI marks a new phase in artificial
intelligence, where Large Language Models (LLMs) no longer merely respond but
act, reason, and adapt. This survey traces the paradigm shift in building
agentic AI: from Pipeline-based systems, where planning, tool use, and memory
are orchestrated by external logic, to the emerging Model-native paradigm,
where these capabilities are internalized within the model's parameters. We
first position Reinforcement Learning (RL) as the algorithmic engine enabling
this paradigm shift. By reframing learning from imitating static data to
outcome-driven exploration, RL underpins a unified solution of LLM + RL + Task
across language, vision and embodied domains. Building on this, the survey
systematically reviews how each capability -- Planning, Tool use, and Memory --
has evolved from externally scripted modules to end-to-end learned behaviors.
Furthermore, it examines how this paradigm shift has reshaped major agent
applications, specifically the Deep Research agent emphasizing long-horizon
reasoning and the GUI agent emphasizing embodied interaction. We conclude by
discussing the continued internalization of agentic capabilities like
Multi-agent collaboration and Reflection, alongside the evolving roles of the
system and model layers in future agentic AI. Together, these developments
outline a coherent trajectory toward model-native agentic AI as an integrated
learning and interaction framework, marking the transition from constructing
systems that apply intelligence to developing models that grow intelligence
through experience.

### 🎯 Relevance Analysis

**Reasoning:**

This survey paper provides a comprehensive overview of the paradigm shift toward model-native agentic AI, emphasizing the internalization of planning, tool use, and memory within the model's parameters. It explicitly discusses reinforcement learning as a key algorithmic engine for enabling outcome-driven exploration, which is central to model-based reinforcement learning agents. The paper also examines long-horizon reasoning, multi-agent collaboration, and reflection mechanisms, all of which are highly relevant to the user's query on verifiable agentic systems with state space reasoning and planning. The focus on integrating learning and interaction frameworks aligns closely with the goal of using world models to verify and predict action outcomes.

**Key Connections to Your Query:**
- Reinforcement learning as a foundation for model-based agents
- Internalization of planning, tool use, and memory in agentic systems
- Long-horizon reasoning and multi-agent collaboration

**Potential Value:**

The researcher could gain critical insights into the paradigm shift toward model-native agentic AI and leverage the discussed frameworks to design verifiable agentic systems. The paper's emphasis on reinforcement learning and integrated capabilities could directly inform methods for state space reasoning and planning in world models.

---

## Paper 98: UltraCUA: A Foundation Model for Computer Use Agents with Hybrid Action

**Relevance Score:** 9/10

**Paper ID:** 2510.17790

**Authors:** Yuhao Yang, Zhen Yang, Zi-Yi Dou, Anh Nguyen, Keen You (and 8 more)

**Institutions:** Apple

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.17790)
- [arXiv](https://arxiv.org/abs/2510.17790)

**Abstract:**

Multimodal agents for computer use rely exclusively on primitive actions
(click, type, scroll) that require accurate visual grounding and lengthy
execution chains, leading to cascading failures and performance bottlenecks.
While other agents leverage rich programmatic interfaces (APIs, MCP servers,
tools), computer-use agents (CUAs) remain isolated from these capabilities. We
present UltraCUA, a foundation model that bridges this gap through hybrid
action -- seamlessly integrating GUI primitives with high-level programmatic
tool calls. To achieve this, our approach comprises four key components: (1) an
automated pipeline that scales programmatic tools from software documentation,
open-source repositories, and code generation; (2) a synthetic data engine
producing over 17,000 verifiable tasks spanning real-world computer-use
scenarios; (3) a large-scale high-quality hybrid action trajectory collection
with both low-level GUI actions and high-level programmatic tool calls; and (4)
a two-stage training pipeline combining supervised fine-tuning with online
reinforcement learning, enabling strategic alternation between low-level and
high-level actions. Experiments with our 7B and 32B models demonstrate
substantial improvements over state-of-the-art agents. On OSWorld, UltraCUA
models achieve an average 22% relative improvement over base models, while
being 11% faster in terms of steps. Out-of-domain evaluation on
WindowsAgentArena shows our model reaches 21.7% success rate, outperforming
baselines trained on Windows data. The hybrid action mechanism proves critical,
reducing error propagation while maintaining execution efficiency.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the development of multimodal agents capable of hybrid actions, combining low-level GUI primitives with high-level programmatic tool calls. The use of a synthetic data engine, hybrid action trajectory collection, and reinforcement learning aligns closely with the query's focus on model-based reinforcement learning agents that use world models for reasoning and planning. Additionally, the emphasis on verifiable tasks and strategic alternation between action levels is highly relevant to the verification and prediction of action outcomes.

**Key Connections to Your Query:**
- Hybrid action framework for agents
- Synthetic data generation for verifiable tasks
- Reinforcement learning pipeline for strategic planning

**Potential Value:**

The researcher can gain critical insights into designing agents that integrate low-level and high-level actions, as well as methodologies for creating synthetic data and training pipelines for verifiable reasoning and planning.

---

## Paper 99: World-in-World: World Models in a Closed-Loop World

**Relevance Score:** 9/10

**Paper ID:** 2510.18135

**Authors:** Jiahan Zhang, Muqing Jiang, Nanru Dai, Taiming Lu, Arda Uzunoglu (and 12 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.18135)
- [arXiv](https://arxiv.org/abs/2510.18135)
- [GitHub](https://github.com/World-In-World/world-in-world) (⭐ 121 stars)

**Abstract:**

Generative world models (WMs) can now simulate worlds with striking visual
realism, which naturally raises the question of whether they can endow embodied
agents with predictive perception for decision making. Progress on this
question has been limited by fragmented evaluation: most existing benchmarks
adopt open-loop protocols that emphasize visual quality in isolation, leaving
the core issue of embodied utility unresolved, i.e., do WMs actually help
agents succeed at embodied tasks? To address this gap, we introduce
World-in-World, the first open platform that benchmarks WMs in a closed-loop
world that mirrors real agent-environment interactions. World-in-World provides
a unified online planning strategy and a standardized action API, enabling
heterogeneous WMs for decision making. We curate four closed-loop environments
that rigorously evaluate diverse WMs, prioritize task success as the primary
metric, and move beyond the common focus on visual quality; we also present the
first data scaling law for world models in embodied settings. Our study
uncovers three surprises: (1) visual quality alone does not guarantee task
success, controllability matters more; (2) scaling post-training with
action-observation data is more effective than upgrading the pretrained video
generators; and (3) allocating more inference-time compute allows WMs to
substantially improve closed-loop performance.

### 🎯 Relevance Analysis

**Reasoning:**

World-in-World is highly relevant to the query as it directly addresses the utility of world models in embodied agent tasks within closed-loop environments. The paper evaluates world models for decision-making and planning, emphasizing their ability to predict action outcomes and succeed in tasks. It provides insights into the importance of controllability over visual quality, scaling laws for world models, and the role of inference-time compute in improving performance. These findings align closely with the user's interest in verifiable agentic systems and model-based reinforcement learning agents that use world models for reasoning and planning.

**Key Connections to Your Query:**
- Evaluation of world models in closed-loop environments
- Insights into controllability and task success
- Scaling laws for world models in embodied settings

**Potential Value:**

The researcher can directly leverage the benchmarks, methodologies, and findings from this paper to enhance understanding of world models for agentic systems. It offers critical insights into designing and evaluating world models for reasoning and planning in dynamic environments.

---

## Paper 100: EvoSyn: Generalizable Evolutionary Data Synthesis for Verifiable
  Learning

**Relevance Score:** 9/10

**Paper ID:** 2510.17928

**Authors:** He Du, Bowen Li, Aijun Yang, Siyang He, Qipeng Guo (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.17928)
- [arXiv](https://arxiv.org/abs/2510.17928)
- [GitHub](https://github.com/kinza99/openevolve) (⭐ 9 stars)

**Abstract:**

Reliable verifiable data has become a key driver of capability gains in
modern language models, enabling stable reinforcement learning with verifiable
rewards and effective distillation that transfers competence across math,
coding, and agentic tasks. Yet constructing generalizable synthetic verifiable
data remains difficult due to hallucination-prone generation, and weak or
trivial verification artifacts that fail to separate strong from weak
solutions. Existing approaches often rely on task-specific heuristics or
post-hoc filters that do not transfer across domains and lack a principled,
universal evaluator of verifiability. In this work, we introduce an
evolutionary, task-agnostic, strategy-guided, executably-checkable data
synthesis framework that, from minimal seed supervision, jointly synthesizes
problems, diverse candidate solutions, and verification artifacts, and
iteratively discovers strategies via a consistency-based evaluator that
enforces agreement between human-annotated and strategy-induced checks. This
pipeline upgrades filtering into principled synthesis: it reliably assembles
coherent, verifiable training instances and generalizes without domain-specific
rules. Our experiments demonstrate the effectiveness of the proposed approach
under both RLVR and model distillation training paradigms. The results show
that training with our synthesized data yields significant improvements on both
the LiveCodeBench and AgentBench-OS tasks, highlighting the robust
generalization of our framework.

### 🎯 Relevance Analysis

**Reasoning:**

EvoSyn is highly relevant to the query as it directly addresses verifiable learning and reinforcement learning with reliable data synthesis. It introduces a framework for synthesizing problems, solutions, and verification artifacts, which aligns closely with the need for world models to verify and predict action outcomes. The evolutionary, task-agnostic approach to data synthesis and the consistency-based evaluator are particularly valuable for designing robust state-space reasoning and planning mechanisms in agentic systems.

**Key Connections to Your Query:**
- Evolutionary data synthesis for verifiable learning
- Consistency-based evaluator for reliable verification
- Applications in reinforcement learning with verifiable rewards

**Potential Value:**

The researcher can leverage the evolutionary synthesis framework and consistency-based evaluator to enhance world models for agentic systems, particularly in verifying outcomes and ensuring robust planning capabilities.

---

## Paper 101: GigaBrain-0: A World Model-Powered Vision-Language-Action Model

**Relevance Score:** 9/10

**Paper ID:** 2510.19430

**Authors:** GigaBrain Team, Angen Ye, Boyuan Wang, Chaojun Ni, Guan Huang (and 22 more)

**Institutions:** GigaAI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.19430)
- [arXiv](https://arxiv.org/abs/2510.19430)
- [GitHub](https://github.com/open-gigaai/giga-brain-0) (⭐ 1440 stars)

**Abstract:**

Training Vision-Language-Action (VLA) models for generalist robots typically
requires large-scale real-world robot data, which is expensive and
time-consuming to collect. The inefficiency of physical data collection
severely limits the scalability, and generalization capacity of current VLA
systems. To address this challenge, we introduce GigaBrain-0, a novel VLA
foundation model empowered by world model-generated data (e.g., video
generation, real2real transfer, human transfer, view transfer, sim2real
transfer data). By leveraging world models to generate diverse data at scale,
GigaBrain-0 significantly reduces reliance on real robot data while improving
cross-task generalization. Our approach further improves policy robustness
through RGBD input modeling and embodied Chain-of-Thought (CoT) supervision,
enabling the model to reason about spatial geometry, object states, and
long-horizon dependencies during task execution. This leads to substantial
gains in real-world performance on dexterous, long-horizon, and mobile
manipulation tasks. Extensive experiments demonstrate that GigaBrain-0 achieves
superior generalization across variations in appearances (e.g., textures,
colors), object placements, and camera viewpoints. Additionally, we present
GigaBrain-0-Small, an optimized lightweight variant designed to run efficiently
on devices such as the NVIDIA Jetson AGX Orin.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses world models and their application in Vision-Language-Action (VLA) systems. The use of world models to generate diverse data for training and improve policy robustness aligns closely with the query's focus on model-based reinforcement learning agents that use world models for action outcome verification and prediction. Additionally, the embodied Chain-of-Thought supervision and reasoning about spatial geometry and object states provide valuable insights for state space reasoning and planning.

**Key Connections to Your Query:**
- World models for data generation and policy robustness
- Embodied Chain-of-Thought supervision for spatial and object state reasoning
- Application of world models in action prediction and verification

**Potential Value:**

The researcher can gain critical insights into leveraging world models for scalable data generation, improving agent robustness, and enhancing reasoning capabilities in verifiable agentic systems.

---

## Paper 102: OmniNWM: Omniscient Driving Navigation World Models

**Relevance Score:** 9/10

**Paper ID:** 2510.18313

**Authors:** Bohan Li, Zhuang Ma, Dalong Du, Baorui Peng, Zhujin Liang (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.18313)
- [arXiv](https://arxiv.org/abs/2510.18313)
- [GitHub](https://github.com/Ma-Zhuang/OmniNWM) (⭐ 266 stars)

**Abstract:**

Autonomous driving world models are expected to work effectively across three
core dimensions: state, action, and reward. Existing models, however, are
typically restricted to limited state modalities, short video sequences,
imprecise action control, and a lack of reward awareness. In this paper, we
introduce OmniNWM, an omniscient panoramic navigation world model that
addresses all three dimensions within a unified framework. For state, OmniNWM
jointly generates panoramic videos of RGB, semantics, metric depth, and 3D
occupancy. A flexible forcing strategy enables high-quality long-horizon
auto-regressive generation. For action, we introduce a normalized panoramic
Plucker ray-map representation that encodes input trajectories into pixel-level
signals, enabling highly precise and generalizable control over panoramic video
generation. Regarding reward, we move beyond learning reward functions with
external image-based models: instead, we leverage the generated 3D occupancy to
directly define rule-based dense rewards for driving compliance and safety.
Extensive experiments demonstrate that OmniNWM achieves state-of-the-art
performance in video generation, control accuracy, and long-horizon stability,
while providing a reliable closed-loop evaluation framework through
occupancy-grounded rewards. Project page is available at
https://github.com/Arlo0o/OmniNWM.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the development of world models for autonomous driving, focusing on state, action, and reward dimensions within a unified framework. The OmniNWM model generates panoramic videos with multimodal state representations, precise action control, and rule-based dense rewards for compliance and safety. These aspects align closely with the query's focus on world models for verifiable agentic systems with state space reasoning and planning. The paper also introduces methods for long-horizon auto-regressive generation and occupancy-grounded rewards, which are highly relevant for designing model-based reinforcement learning agents that verify and predict action outcomes.

**Key Connections to Your Query:**
- Unified framework for state, action, and reward dimensions
- Long-horizon auto-regressive generation for planning
- Occupancy-grounded rewards for compliance and safety

**Potential Value:**

The researcher can gain critical insights into designing world models that integrate state space reasoning, precise action control, and reward verification. The methods for panoramic video generation and occupancy-grounded rewards could be adapted to other agentic systems.

---

## Paper 103: Search Self-play: Pushing the Frontier of Agent Capability without
  Supervision

**Relevance Score:** 9/10

**Paper ID:** 2510.18821

**Authors:** Hongliang Lu, Yuhang Wen, Pengyu Cheng, Ruijin Ding, Haotian Xu (and 5 more)

**Institutions:** Quark

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.18821)
- [arXiv](https://arxiv.org/abs/2510.18821)
- [GitHub](https://github.com/Qwen-Applications/SSP) (⭐ 0 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) has become the
mainstream technique for training LLM agents. However, RLVR highly depends on
well-crafted task queries and corresponding ground-truth answers to provide
accurate rewards, which requires massive human efforts and hinders the RL
scaling processes, especially under agentic scenarios. Although a few recent
works explore task synthesis methods, the difficulty of generated agentic tasks
can hardly be controlled to provide effective RL training advantages. To
achieve agentic RLVR with higher scalability, we explore self-play training for
deep search agents, in which the learning LLM utilizes multi-turn search engine
calling and acts simultaneously as both a task proposer and a problem solver.
The task proposer aims to generate deep search queries with well-defined
ground-truth answers and increasing task difficulty. The problem solver tries
to handle the generated search queries and output the correct answer
predictions. To ensure that each generated search query has accurate ground
truth, we collect all the searching results from the proposer's trajectory as
external knowledge, then conduct retrieval-augmentation generation (RAG) to
test whether the proposed query can be correctly answered with all necessary
search documents provided. In this search self-play (SSP) game, the proposer
and the solver co-evolve their agent capabilities through both competition and
cooperation. With substantial experimental results, we find that SSP can
significantly improve search agents' performance uniformly on various
benchmarks without any supervision under both from-scratch and continuous RL
training setups. The code is at https://github.com/Alibaba-Quark/SSP.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it explores self-play training for deep search agents, which aligns closely with the query's focus on agentic systems with state space reasoning and planning. The use of self-play, task synthesis, and retrieval-augmentation generation (RAG) provides a scalable approach to training agents capable of verifying and predicting outcomes. The co-evolution of proposer and solver agents through competition and cooperation is directly applicable to designing world models that reason and plan in dynamic environments.

**Key Connections to Your Query:**
- Self-play training for agentic systems
- Task synthesis and retrieval-augmentation generation (RAG)
- Co-evolution of agents through competition and cooperation

**Potential Value:**

The researcher can leverage self-play and RAG methodologies to enhance the scalability and robustness of world models, enabling them to verify and predict action outcomes in complex scenarios. The co-evolution framework could inspire new approaches to agent training and planning.

---

## Paper 104: From Masks to Worlds: A Hitchhiker's Guide to World Models

**Relevance Score:** 9/10

**Paper ID:** 2510.20668

**Authors:** Jinbin Bai, Yu Lei, Hecong Wu, Yuchen Zhu, Shufan Li (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.20668)
- [arXiv](https://arxiv.org/abs/2510.20668)
- [GitHub](https://github.com/M-E-AGI-Lab/Awesome-World-Models) (⭐ 67 stars)

**Abstract:**

This is not a typical survey of world models; it is a guide for those who
want to build worlds. We do not aim to catalog every paper that has ever
mentioned a ``world model". Instead, we follow one clear road: from early
masked models that unified representation learning across modalities, to
unified architectures that share a single paradigm, then to interactive
generative models that close the action-perception loop, and finally to
memory-augmented systems that sustain consistent worlds over time. We bypass
loosely related branches to focus on the core: the generative heart, the
interactive loop, and the memory system. We show that this is the most
promising path towards true world models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the development of world models, focusing on representation learning, interactive generative models, and memory-augmented systems. These aspects align closely with the query's focus on verifiable agentic systems with state space reasoning and planning. The paper provides a structured guide for building world models, emphasizing the generative heart, interactive loop, and memory system, which are critical components for model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Development of world models
- Interactive generative models for action-perception loops
- Memory-augmented systems for consistent state representation

**Potential Value:**

The researcher can gain a comprehensive understanding of the core components and methodologies for building effective world models, which can directly inform the design of verifiable agentic systems with predictive and planning capabilities.

---

## Paper 105: DeepAgent: A General Reasoning Agent with Scalable Toolsets

**Relevance Score:** 9/10

**Paper ID:** 2510.21618

**Authors:** Xiaoxi Li, Wenxiang Jiao, Jiarui Jin, Guanting Dong, Jiajie Jin (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.21618)
- [arXiv](https://arxiv.org/abs/2510.21618)
- [GitHub](https://github.com/RUC-NLPIR/DeepAgent) (⭐ 919 stars)

**Abstract:**

Large reasoning models have demonstrated strong problem-solving abilities,
yet real-world tasks often require external tools and long-horizon
interactions. Existing agent frameworks typically follow predefined workflows,
which limit autonomous and global task completion. In this paper, we introduce
DeepAgent, an end-to-end deep reasoning agent that performs autonomous
thinking, tool discovery, and action execution within a single, coherent
reasoning process. To address the challenges of long-horizon interactions,
particularly the context length explosion from multiple tool calls and the
accumulation of interaction history, we introduce an autonomous memory folding
mechanism that compresses past interactions into structured episodic, working,
and tool memories, reducing error accumulation while preserving critical
information. To teach general-purpose tool use efficiently and stably, we
develop an end-to-end reinforcement learning strategy, namely ToolPO, that
leverages LLM-simulated APIs and applies tool-call advantage attribution to
assign fine-grained credit to the tool invocation tokens. Extensive experiments
on eight benchmarks, including general tool-use tasks (ToolBench, API-Bank,
TMDB, Spotify, ToolHop) and downstream applications (ALFWorld, WebShop, GAIA,
HLE), demonstrate that DeepAgent consistently outperforms baselines across both
labeled-tool and open-set tool retrieval scenarios. This work takes a step
toward more general and capable agents for real-world applications. The code
and demo are available at https://github.com/RUC-NLPIR/DeepAgent.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces DeepAgent, a reasoning agent capable of autonomous thinking, tool discovery, and action execution, with mechanisms for handling long-horizon interactions and memory compression. It directly addresses key aspects of the query, such as reasoning, planning, and verification in agentic systems. The ToolPO reinforcement learning strategy and memory folding mechanism are particularly relevant for model-based reinforcement learning agents that use world models to predict and verify action outcomes.

**Key Connections to Your Query:**
- Autonomous reasoning and planning
- Memory compression for long-horizon tasks
- ToolPO reinforcement learning strategy

**Potential Value:**

The researcher could leverage the methodologies and frameworks presented in this paper to design scalable and verifiable agentic systems with enhanced reasoning and planning capabilities.

---

## Paper 106: AstaBench: Rigorous Benchmarking of AI Agents with a Scientific Research
  Suite

**Relevance Score:** 9/10

**Paper ID:** 2510.21652

**Authors:** Jonathan Bragg, Mike D'Arcy, Nishant Balepur, Dan Bareket, Bhavana Dalvi (and 34 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.21652)
- [arXiv](https://arxiv.org/abs/2510.21652)
- [GitHub](https://github.com/allenai/asta-bench) (⭐ 61 stars)

**Abstract:**

AI agents hold the potential to revolutionize scientific productivity by
automating literature reviews, replicating experiments, analyzing data, and
even proposing new directions of inquiry; indeed, there are now many such
agents, ranging from general-purpose "deep research" systems to specialized
science-specific agents, such as AI Scientist and AIGS. Rigorous evaluation of
these agents is critical for progress. Yet existing benchmarks fall short on
several fronts: they (1) fail to provide holistic, product-informed measures of
real-world use cases such as science research; (2) lack reproducible agent
tools necessary for a controlled comparison of core agentic capabilities; (3)
do not account for confounding variables such as model cost and tool access;
(4) do not provide standardized interfaces for quick agent prototyping and
evaluation; and (5) lack comprehensive baseline agents necessary to identify
true advances. In response, we define principles and tooling for more
rigorously benchmarking agents. Using these, we present AstaBench, a suite that
provides the first holistic measure of agentic ability to perform scientific
research, comprising 2400+ problems spanning the entire scientific discovery
process and multiple scientific domains, and including many problems inspired
by actual user requests to deployed Asta agents. Our suite comes with the first
scientific research environment with production-grade search tools that enable
controlled, reproducible evaluation, better accounting for confounders.
Alongside, we provide a comprehensive suite of nine science-optimized classes
of Asta agents and numerous baselines. Our extensive evaluation of 57 agents
across 22 agent classes reveals several interesting findings, most importantly
that despite meaningful progress on certain individual aspects, AI remains far
from solving the challenge of science research assistance.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the evaluation of agentic systems in scientific research contexts. The benchmarking suite, AstaBench, provides tools and principles for rigorously evaluating agentic capabilities, including reasoning, planning, and decision-making. While it does not focus specifically on world models or model-based reinforcement learning, the comprehensive evaluation framework and production-grade tools for controlled comparisons could be invaluable for verifying and predicting action outcomes in agentic systems. Additionally, the paper's emphasis on reproducibility and holistic measures aligns closely with the user's query on verifiable systems.

**Key Connections to Your Query:**
- Rigorous benchmarking of agentic capabilities
- Controlled evaluation environments for reproducibility
- Holistic measures of reasoning and planning

**Potential Value:**

The researcher could leverage the benchmarking principles and tools to evaluate and refine world models for agentic systems, ensuring their ability to verify and predict action outcomes effectively.

---

## Paper 107: PhysVLM-AVR: Active Visual Reasoning for Multimodal Large Language
  Models in Physical Environments

**Relevance Score:** 9/10

**Paper ID:** 2510.21111

**Authors:** Weijie Zhou, Xuantang Xiong, Yi Peng, Manli Tao, Chaoyang Zhao (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.21111)
- [arXiv](https://arxiv.org/abs/2510.21111)

**Abstract:**

Visual reasoning in multimodal large language models (MLLMs) has primarily
been studied in static, fully observable settings, limiting their effectiveness
in real-world environments where information is often incomplete due to
occlusion or limited field of view. Humans, in contrast, actively explore and
interact with their environment-moving, examining, and manipulating objects-to
gather information through a closed-loop process integrating perception,
reasoning, and action. Inspired by this human capability, we introduce the
Active Visual Reasoning (AVR) task, extending visual reasoning to partially
observable, interactive environments. AVR necessitates agents to: (1) actively
acquire information via sequential physical actions, (2) integrate observations
across multiple steps for coherent reasoning, and (3) dynamically adjust
decisions based on evolving visual feedback. To rigorously evaluate AVR, we
introduce CLEVR-AVR, a simulation benchmark featuring multi-round interactive
environments designed to assess both reasoning correctness and
information-gathering efficiency. We present AVR-152k, a large-scale dataset
that offers rich Chain-of-Thought (CoT) annotations detailing iterative
reasoning for uncertainty identification, action-conditioned information gain
prediction, and information-maximizing action selection, crucial for training
agents in a higher-order Markov Decision Process. Building on this, we develop
PhysVLM-AVR, an MLLM achieving state-of-the-art performance on CLEVR-AVR,
embodied reasoning (OpenEQA, RoboVQA), and passive visual reasoning (GeoMath,
Geometry30K). Our analysis also reveals that current embodied MLLMs, despite
detecting information incompleteness, struggle to actively acquire and
integrate new information through interaction, highlighting a fundamental gap
in active reasoning capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Active Visual Reasoning (AVR), which involves agents actively acquiring information, integrating observations, and dynamically adjusting decisions based on feedback. These capabilities align closely with the user's query on world models for verifiable agentic systems with state space reasoning and planning. The AVR task and CLEVR-AVR benchmark provide a framework for evaluating reasoning and planning in partially observable environments, which is critical for model-based RL agents. The iterative reasoning and action-conditioned information gain prediction are directly applicable to designing agents that verify and predict action outcomes.

**Key Connections to Your Query:**
- Active information acquisition and integration
- Reasoning and planning in partially observable environments
- Action-conditioned information gain prediction

**Potential Value:**

The researcher could leverage the AVR framework and CLEVR-AVR benchmark to develop and evaluate world models for agentic systems, particularly focusing on reasoning, planning, and verification in dynamic environments.

---

## Paper 108: ReCode: Unify Plan and Action for Universal Granularity Control

**Relevance Score:** 9/10

**Paper ID:** 2510.23564

**Authors:** Zhaoyang Yu, Jiayi Zhang, Huixue Su, Yufan Zhao, Yifan Wu (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.23564)
- [arXiv](https://arxiv.org/abs/2510.23564)
- [GitHub](https://github.com/FoundationAgents/ReCode) (⭐ 524 stars)

**Abstract:**

Real-world tasks require decisions at varying granularities, and humans excel
at this by leveraging a unified cognitive representation where planning is
fundamentally understood as a high-level form of action. However, current Large
Language Model (LLM)-based agents lack this crucial capability to operate
fluidly across decision granularities. This limitation stems from existing
paradigms that enforce a rigid separation between high-level planning and
low-level action, which impairs dynamic adaptability and limits generalization.
We propose ReCode (Recursive Code Generation), a novel paradigm that addresses
this limitation by unifying planning and action within a single code
representation. In this representation, ReCode treats high-level plans as
abstract placeholder functions, which the agent then recursively decomposes
into finer-grained sub-functions until reaching primitive actions. This
recursive approach dissolves the rigid boundary between plan and action,
enabling the agent to dynamically control its decision granularity.
Furthermore, the recursive structure inherently generates rich,
multi-granularity training data, enabling models to learn hierarchical
decision-making processes. Extensive experiments show ReCode significantly
surpasses advanced baselines in inference performance and demonstrates
exceptional data efficiency in training, validating our core insight that
unifying planning and action through recursive code generation is a powerful
and effective approach to achieving universal granularity control. The code is
available at https://github.com/FoundationAgents/ReCode.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses hierarchical decision-making and planning, which are core aspects of the query. ReCode unifies planning and action within a recursive code representation, enabling dynamic control over decision granularity. This approach aligns closely with the idea of using world models to verify and predict action outcomes, as it inherently supports hierarchical reasoning and recursive decomposition of tasks. The paper also provides a framework for generating multi-granularity training data, which could be adapted for model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Hierarchical decision-making
- Recursive decomposition for planning
- Unified representation of planning and action

**Potential Value:**

The researcher can leverage the recursive code generation paradigm to design agents capable of dynamic granularity control and hierarchical reasoning, directly advancing the development of verifiable agentic systems with state space reasoning and planning.

---

## Paper 109: Language Server CLI Empowers Language Agents with Process Rewards

**Relevance Score:** 9/10

**Paper ID:** 2510.22907

**Authors:** Yifan Zhang, Lanser Contributors

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.22907)
- [arXiv](https://arxiv.org/abs/2510.22907)
- [GitHub](https://github.com/yifanzhang-pro/lanser-cli) (⭐ 10 stars)

**Abstract:**

Large language models routinely hallucinate APIs and mislocalize edits, while
language servers compute verified, IDE-grade facts about real code. We present
Lanser-CLI, a CLI-first orchestration layer that pins and mediates a Language
Server Protocol (LSP) server for coding agents and CI, exposing deterministic,
replayable workflows. Our position is that language servers provide not only
structural information (definitions, references, types, diagnostics) but also
an actionable process reward: machine-checked, step-wise signals that align an
agent's planning loop with program reality. In this work, Lanser-CLI
contributes: (i) a robust addressing scheme beyond brittle "file:line:col" via
a Selector DSL (symbolic, AST-path, and content-anchored selectors) with a
principled relocation algorithm; (ii) deterministic Analysis Bundles that
normalize Language Server responses and capture environment/capability metadata
with stable content hashes; (iii) a safety envelope for mutating operations
(rename, code actions) with preview, workspace jails, and Git-aware,
transactional apply; and (iv) a process-reward functional derived from Language
Server facts (diagnostic deltas, disambiguation confidence, and safe-apply
checks) that is computable online and replayable offline. We formalize
determinism under frozen snapshots and establish a monotonicity property for
the process reward, making it suitable for process supervision and
counterfactual analysis. Project Page:
https://github.com/yifanzhang-pro/lanser-cli

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the use of deterministic, machine-checked workflows for aligning agent planning with verified facts, which is highly relevant to the query. The introduction of process rewards derived from deterministic analysis and the formalization of monotonicity properties for supervision closely align with the goals of verifiable agentic systems and model-based reinforcement learning. The techniques for ensuring determinism and safety in operations provide valuable insights for designing systems that predict and verify action outcomes.

**Key Connections to Your Query:**
- Deterministic workflows for agent planning
- Process rewards for supervision
- Safety envelope for mutating operations

**Potential Value:**

The researcher can leverage the deterministic analysis bundles and process reward framework to enhance verification and planning capabilities in agentic systems. The formalization of monotonicity properties could also inspire new approaches to ensuring reliable action outcomes.

---

## Paper 110: Tongyi DeepResearch Technical Report

**Relevance Score:** 9/10

**Paper ID:** 2510.24701

**Authors:** Tongyi DeepResearch Team, Baixuan Li, Bo Zhang, Dingchu Zhang, Fei Huang (and 51 more)

**Institutions:** TongyiLab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24701)
- [arXiv](https://arxiv.org/abs/2510.24701)
- [GitHub](https://github.com/Alibaba-NLP/DeepResearch/////) (⭐ 17880 stars)

**Abstract:**

We present Tongyi DeepResearch, an agentic large language model, which is
specifically designed for long-horizon, deep information-seeking research
tasks. To incentivize autonomous deep research agency, Tongyi DeepResearch is
developed through an end-to-end training framework that combines agentic
mid-training and agentic post-training, enabling scalable reasoning and
information seeking across complex tasks. We design a highly scalable data
synthesis pipeline that is fully automatic, without relying on costly human
annotation, and empowers all training stages. By constructing customized
environments for each stage, our system enables stable and consistent
interactions throughout. Tongyi DeepResearch, featuring 30.5 billion total
parameters, with only 3.3 billion activated per token, achieves
state-of-the-art performance across a range of agentic deep research
benchmarks, including Humanity's Last Exam, BrowseComp, BrowseComp-ZH,
WebWalkerQA, xbench-DeepSearch, FRAMES and xbench-DeepSearch-2510. We
open-source the model, framework, and complete solutions to empower the
community.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic systems designed for reasoning and long-horizon tasks, which aligns closely with the query. Tongyi DeepResearch introduces a framework for scalable reasoning and information-seeking tasks, which could be adapted to model-based reinforcement learning agents using world models for state space reasoning and planning. The emphasis on agentic mid-training and post-training, along with the scalable data synthesis pipeline, provides valuable insights into building systems capable of verifying and predicting action outcomes. Additionally, the benchmarks and open-source resources could serve as a foundation for further exploration in the domain.

**Key Connections to Your Query:**
- Agentic systems for reasoning and planning
- Scalable training frameworks
- Benchmarks for deep research tasks

**Potential Value:**

The researcher can leverage the framework, benchmarks, and insights from Tongyi DeepResearch to design and train model-based reinforcement learning agents that use world models for reasoning, planning, and verifying action outcomes.

---

## Paper 111: Reasoning-Aware GRPO using Process Mining

**Relevance Score:** 9/10

**Paper ID:** 2510.25065

**Authors:** Taekhyun Park, Yongjae Lee, Hyerim Bae

**Institutions:** BIGDATA ANALYTICS ENGINEERING LAB, Pusan National University, Busan, Korea

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.25065)
- [arXiv](https://arxiv.org/abs/2510.25065)
- [GitHub](https://github.com/Thrillcrazyer/THIP) (⭐ 6 stars)

**Abstract:**

Reinforcement learning (RL)-based post-training has been crucial for enabling
multi-step reasoning in large reasoning models (LRMs), yet current reward
schemes are typically outcome-centric. We propose PM4GRPO, a reasoning-aware
Group Relative Policy Optimization (GRPO) that augments standard answer/format
rewards with signals over the reasoning procedure. To this end, process mining
techniques are utilized to compute a scalar conformance reward that measures
how closely a policy model's reasoning aligns with the pretrained teacher
model. The empirical results on five benchmarks demonstrate that PM4GRPO
significantly outperforms existing methodologies for GRPO-based post-training.
These results highlight that leveraging process mining for reasoning-aware GRPO
effectively enhances the reasoning capabilities of policy models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning-aware reinforcement learning, which aligns closely with the query's focus on model-based RL agents using world models for reasoning and planning. The proposed PM4GRPO method leverages process mining to enhance reasoning capabilities, providing a novel approach to evaluating and improving reasoning procedures. The use of conformance rewards to measure alignment with a pretrained teacher model offers a concrete mechanism for verifying action outcomes, which is central to the query.

**Key Connections to Your Query:**
- Direct focus on reasoning-aware reinforcement learning aligns with the query.
- Process mining techniques for reasoning evaluation could be adapted for world models in agentic systems.

**Potential Value:**

The researcher could learn about process mining as a tool for reasoning evaluation, adapt the conformance reward mechanism for verifying action outcomes, and explore how reasoning-aware RL methods can enhance state space reasoning and planning in agentic systems.

---

## Paper 112: MASPRM: Multi-Agent System Process Reward Model

**Relevance Score:** 9/10

**Paper ID:** 2510.24803

**Authors:** Milad Yazdani, Mahdi Mostajabdaveh, Zirui Zhou, Ying Xiong

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24803)
- [arXiv](https://arxiv.org/abs/2510.24803)
- [GitHub](https://github.com/milad1378yz/MASPRM) (⭐ 3 stars)

**Abstract:**

Practical deployment of Multi-Agent Systems (MAS) demands strong test-time
performance, motivating methods that guide inference-time search and
selectively spend compute to improve quality. We present the Multi-Agent System
Process Reward Model (MASPRM). It assigns per-action, per-agent values to
partial inter-agent transcripts and acts as an inference-time controller.
MASPRM is trained from multi-agent Monte Carlo Tree Search (MCTS) rollouts
without requiring step-level human annotations, by propagating returns to local
targets. At inference, MASPRM guides step-level beam search and MCTS, focusing
computation on promising branches and pruning early. On GSM8K and MATH,
MASPRM-guided decoding with an outcome reward model (ORM) applied to the final
answer, improves exact match (EM) over a single straight-through MAS pass by
+30.7 and +22.9 points, respectively. A MASPRM trained on GSM8K transfers
zero-shot to MATH without retraining, adding 8.4 EM points at the same
budget. MASPRM is a plug-in value model that estimates per-agent progress and
complements verifier-style decoders, enabling more reliable, compute-aware
multi-agent reasoning. Code: https://github.com/milad1378yz/MASPRM

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces MASPRM, a model designed for multi-agent systems that guides inference-time reasoning and planning using Monte Carlo Tree Search (MCTS). The approach of assigning per-action, per-agent values and propagating returns aligns closely with the query's focus on model-based reinforcement learning agents that use world models for verification and prediction of action outcomes. MASPRM’s ability to guide reasoning and planning in multi-agent environments offers direct methodological insights and practical applications for the researcher's query.

**Key Connections to Your Query:**
- Monte Carlo Tree Search for reasoning and planning in multi-agent systems
- Per-action, per-agent value assignment for verifying and predicting outcomes
- Inference-time controllers for improving reasoning and planning

**Potential Value:**

The researcher can leverage MASPRM’s techniques to enhance the verification and prediction capabilities of world models in agentic systems, particularly in multi-agent contexts. The paper also provides transferable methods for reasoning and planning in complex environments.

---

## Paper 113: Emu3.5: Native Multimodal Models are World Learners

**Relevance Score:** 9/10

**Paper ID:** 2510.26583

**Authors:** Yufeng Cui, Honghao Chen, Haoge Deng, Xu Huang, Xinghang Li (and 18 more)

**Institutions:** Beijing Academy of Artificial Intelligence

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.26583)
- [arXiv](https://arxiv.org/abs/2510.26583)
- [GitHub](https://github.com/baaivision/Emu3.5) (⭐ 1394 stars)

**Abstract:**

We introduce Emu3.5, a large-scale multimodal world model that natively
predicts the next state across vision and language. Emu3.5 is pre-trained
end-to-end with a unified next-token prediction objective on a corpus of
vision-language interleaved data containing over 10 trillion tokens, primarily
derived from sequential frames and transcripts of internet videos. The model
naturally accepts interleaved vision-language inputs and generates interleaved
vision-language outputs. Emu3.5 is further post-trained with large-scale
reinforcement learning to enhance multimodal reasoning and generation. To
improve inference efficiency, we propose Discrete Diffusion Adaptation (DiDA),
which converts token-by-token decoding into bidirectional parallel prediction,
accelerating per-image inference by about 20x without sacrificing performance.
Emu3.5 exhibits strong native multimodal capabilities, including long-horizon
vision-language generation, any-to-image (X2I) generation, and complex
text-rich image generation. It also exhibits generalizable world-modeling
abilities, enabling spatiotemporally consistent world exploration and
open-world embodied manipulation across diverse scenarios and tasks. For
comparison, Emu3.5 achieves performance comparable to Gemini 2.5 Flash Image
(Nano Banana) on image generation and editing tasks and demonstrates superior
results on a suite of interleaved generation tasks. We open-source Emu3.5 at
https://github.com/baaivision/Emu3.5 to support community research.

### 🎯 Relevance Analysis

**Reasoning:**

Emu3.5 is highly relevant to the user's query as it introduces a multimodal world model capable of spatiotemporal reasoning and open-world embodied manipulation. The model's ability to predict the next state across vision and language aligns closely with the concept of world models for verifiable agentic systems. Additionally, its reinforcement learning post-training enhances multimodal reasoning and generation, which is directly applicable to model-based RL agents that use world models to verify and predict action outcomes. The Discrete Diffusion Adaptation (DiDA) method for efficient inference could also be valuable for improving computational efficiency in agentic systems.

**Key Connections to Your Query:**
- Multimodal world modeling for state prediction
- Reinforcement learning for enhancing reasoning and planning
- Spatiotemporal consistency in world exploration and manipulation

**Potential Value:**

The researcher can leverage Emu3.5's multimodal world modeling capabilities and RL post-training techniques to develop advanced agentic systems with robust state space reasoning and planning. Additionally, the DiDA method could inspire efficient inference strategies for such systems.

---

## Paper 114: EmbodiedOneVision: Interleaved Vision-Text-Action Pretraining for
  General Robot Control

**Relevance Score:** 9/10

**Paper ID:** 2508.21112

**Authors:** Delin Qu, Haoming Song, Qizhi Chen, Zhaoqing Chen, Xianqiang Gao (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.21112)
- [arXiv](https://arxiv.org/abs/2508.21112)
- [GitHub](https://github.com/EO-Robotics/EO1) (⭐ 279 stars)

**Abstract:**

The human ability to seamlessly perform multimodal reasoning and physical
interaction in the open world is a core goal for general-purpose embodied
intelligent systems. Recent vision-language-action (VLA) models, which are
co-trained on large-scale robot and visual-text data, have demonstrated notable
progress in general robot control. However, they still fail to achieve
human-level flexibility in interleaved reasoning and interaction. In this work,
introduce EO-Robotics, consists of EO-1 model and EO-Data1.5M dataset. EO-1 is
a unified embodied foundation model that achieves superior performance in
multimodal embodied reasoning and robot control through interleaved
vision-text-action pre-training. The development of EO-1 is based on two key
pillars: (i) a unified architecture that processes multimodal inputs
indiscriminately (image, text, video, and action), and (ii) a massive,
high-quality multimodal embodied reasoning dataset, EO-Data1.5M, which contains
over 1.5 million samples with emphasis on interleaved vision-text-action
comprehension. EO-1 is trained through synergies between auto-regressive
decoding and flow matching denoising on EO-Data1.5M, enabling seamless robot
action generation and multimodal embodied reasoning. Extensive experiments
demonstrate the effectiveness of interleaved vision-text-action learning for
open-world understanding and generalization, validated through a variety of
long-horizon, dexterous manipulation tasks across multiple embodiments. This
paper details the architecture of EO-1, the data construction strategy of
EO-Data1.5M, and the training methodology, offering valuable insights for
developing advanced embodied foundation models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it focuses on embodied intelligent systems and introduces EO-1, a unified model for multimodal embodied reasoning and robot control. The interleaved vision-text-action pretraining and the EO-Data1.5M dataset emphasize reasoning, planning, and action generation, which are central to the user's query. The paper directly addresses long-horizon planning and reasoning in embodied systems, making it a critical resource for understanding and designing world models for verifiable agentic systems.

**Key Connections to Your Query:**
- Interleaved vision-text-action pretraining for reasoning and planning
- Long-horizon planning and dexterous manipulation tasks
- Unified architecture for multimodal inputs

**Potential Value:**

The researcher can gain critical insights into multimodal embodied reasoning, long-horizon planning, and action generation, which are directly applicable to designing world models for agentic systems.

---

## Paper 115: From reactive to cognitive: brain-inspired spatial intelligence for
  embodied agents

**Relevance Score:** 9/10

**Paper ID:** 2508.17198

**Authors:** Shouwei Ruan, Liyuan Wang, Caixin Kang, Qihui Zhu, Songming Liu (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.17198)
- [arXiv](https://arxiv.org/abs/2508.17198)
- [GitHub](https://github.com/Heathcliff-saku/BSC-Nav) (⭐ 70 stars)

**Abstract:**

Spatial cognition enables adaptive goal-directed behavior by constructing
internal models of space. Robust biological systems consolidate spatial
knowledge into three interconnected forms: landmarks for salient cues,
route knowledge for movement trajectories, and survey
knowledge for map-like representations. While recent advances in multi-modal
large language models (MLLMs) have enabled visual-language reasoning in
embodied agents, these efforts lack structured spatial memory and instead
operate reactively, limiting their generalization and adaptability in complex
real-world environments. Here we present Brain-inspired Spatial Cognition for
Navigation (BSC-Nav), a unified framework for constructing and leveraging
structured spatial memory in embodied agents. BSC-Nav builds allocentric
cognitive maps from egocentric trajectories and contextual cues, and
dynamically retrieves spatial knowledge aligned with semantic goals. Integrated
with powerful MLLMs, BSC-Nav achieves state-of-the-art efficacy and efficiency
across diverse navigation tasks, demonstrates strong zero-shot generalization,
and supports versatile embodied behaviors in the real physical world, offering
a scalable and biologically grounded path toward general-purpose spatial
intelligence.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the construction and use of internal models for spatial reasoning and planning in embodied agents, which aligns closely with the user's query. The proposed BSC-Nav framework builds allocentric cognitive maps from egocentric trajectories and dynamically retrieves spatial knowledge for goal-directed behavior. These methods are highly relevant to world models, state-space reasoning, and planning. Additionally, the integration with multi-modal large language models (MLLMs) for navigation tasks provides insights into combining structured spatial memory with semantic goals, which could inspire approaches for verifying and predicting action outcomes in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Structured spatial memory for state-space reasoning
- Dynamic retrieval of spatial knowledge for planning
- Integration of cognitive maps with semantic goals

**Potential Value:**

The researcher can gain critical insights into biologically inspired frameworks for spatial cognition, methods for constructing and leveraging world models, and approaches for integrating semantic reasoning with planning tasks.

---

## Paper 116: The Landscape of Agentic Reinforcement Learning for LLMs: A Survey

**Relevance Score:** 9/10

**Paper ID:** 2509.02547

**Authors:** Guibin Zhang, Hejia Geng, Xiaohang Yu, Zhenfei Yin, Zaibin Zhang (and 20 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02547)
- [arXiv](https://arxiv.org/abs/2509.02547)
- [GitHub](https://github.com/xhyumiracle/Awesome-AgenticLLM-RL-Papers) (⭐ 1399 stars)

**Abstract:**

The emergence of agentic reinforcement learning (Agentic RL) marks a paradigm
shift from conventional reinforcement learning applied to large language models
(LLM RL), reframing LLMs from passive sequence generators into autonomous,
decision-making agents embedded in complex, dynamic worlds. This survey
formalizes this conceptual shift by contrasting the degenerate single-step
Markov Decision Processes (MDPs) of LLM-RL with the temporally extended,
partially observable Markov decision processes (POMDPs) that define Agentic RL.
Building on this foundation, we propose a comprehensive twofold taxonomy: one
organized around core agentic capabilities, including planning, tool use,
memory, reasoning, self-improvement, and perception, and the other around their
applications across diverse task domains. Central to our thesis is that
reinforcement learning serves as the critical mechanism for transforming these
capabilities from static, heuristic modules into adaptive, robust agentic
behavior. To support and accelerate future research, we consolidate the
landscape of open-source environments, benchmarks, and frameworks into a
practical compendium. By synthesizing over five hundred recent works, this
survey charts the contours of this rapidly evolving field and highlights the
opportunities and challenges that will shape the development of scalable,
general-purpose AI agents.

### 🎯 Relevance Analysis

**Reasoning:**

This survey directly addresses agentic reinforcement learning, which is highly relevant to the query. It discusses the transformation of LLMs into autonomous agents capable of planning, reasoning, and decision-making in dynamic environments, which aligns closely with the user's focus on world models for state space reasoning and planning. The taxonomy of agentic capabilities and the consolidation of benchmarks and frameworks provide valuable methodological and conceptual insights for developing model-based RL agents that use world models to verify and predict action outcomes.

**Key Connections to Your Query:**
- Agentic reinforcement learning
- Planning and reasoning in dynamic environments
- Benchmarks and frameworks for agentic systems

**Potential Value:**

The researcher can leverage the taxonomy and benchmarks to design and evaluate world models for agentic systems, while also gaining insights into the challenges and opportunities in this evolving field.

---

## Paper 117: VerlTool: Towards Holistic Agentic Reinforcement Learning with Tool Use

**Relevance Score:** 9/10

**Paper ID:** 2509.01055

**Authors:** Dongfu Jiang, Yi Lu, Zhuofeng Li, Zhiheng Lyu, Ping Nie (and 7 more)

**Institutions:** TIGER-Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.01055)
- [arXiv](https://arxiv.org/abs/2509.01055)
- [GitHub](https://github.com/TIGER-AI-Lab/verl-tool) (⭐ 803 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) has demonstrated
success in enhancing LLM reasoning capabilities, but remains limited to
single-turn interactions without tool integration. While recent Agentic
Reinforcement Learning with Tool use (ARLT) approaches have emerged to address
multi-turn tool interactions, existing works develop task-specific codebases
that suffer from fragmentation, synchronous execution bottlenecks, and limited
extensibility across domains. These inefficiencies hinder broader community
adoption and algorithmic innovation. We introduce VerlTool, a unified and
modular framework that addresses these limitations through systematic design
principles. VerlTool provides four key contributions: (1) upstream alignment
with VeRL ensuring compatibility and simplified maintenance, (2) unified tool
management via standardized APIs supporting diverse modalities including code
execution, search, SQL databases, and vision processing, (3) asynchronous
rollout execution achieving near 2times speedup by eliminating
synchronization bottlenecks, and (4) comprehensive evaluation demonstrating
competitive performance across 6 ARLT domains. Our framework formalizes ARLT as
multi-turn trajectories with multi-modal observation tokens (text/image/video),
extending beyond single-turn RLVR paradigms. We train and evaluate models on
mathematical reasoning, knowledge QA, SQL generation, visual reasoning, web
search, and software engineering tasks, achieving results comparable to
specialized systems while providing unified training infrastructure. The
modular plugin architecture enables rapid tool integration requiring only
lightweight Python definitions, significantly reducing development overhead and
providing a scalable foundation for tool-augmented RL research. Our code is
open-sourced at https://github.com/TIGER-AI-Lab/verl-tool.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic reinforcement learning with multi-turn tool use, extending RL paradigms to multi-modal observations and verifiable rewards. The framework provided (VerlTool) aligns closely with the query's focus on world models for verifiable agentic systems, offering modular design principles and evaluation across diverse domains. Its emphasis on asynchronous execution and standardized APIs could be instrumental for implementing state space reasoning and planning in model-based RL agents.

**Key Connections to Your Query:**
- Agentic reinforcement learning with tool use
- Verifiable rewards and multi-turn trajectories
- Modular framework for multi-modal observations

**Potential Value:**

The researcher could leverage VerlTool's modular framework and systematic design principles to develop world models for verifiable agentic systems, particularly in multi-modal and multi-turn reasoning contexts.

---

## Paper 118: Implicit Actor Critic Coupling via a Supervised Learning Framework for
  RLVR

**Relevance Score:** 9/10

**Paper ID:** 2509.02522

**Authors:** Jiaming Li, Longze Chen, Ze Gong, Yukun Chen, Lu Wang (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02522)
- [arXiv](https://arxiv.org/abs/2509.02522)
- [GitHub](https://github.com/ritzz-ai/PACS) (⭐ 31 stars)

**Abstract:**

Recent advances in Reinforcement Learning with Verifiable Rewards (RLVR) have
empowered large language models (LLMs) to tackle challenging reasoning tasks
such as mathematics and programming. RLVR leverages verifiable outcome rewards
to guide policy optimization, enabling LLMs to progressively improve output
quality in a grounded and reliable manner. Despite its promise, the RLVR
paradigm poses significant challenges, as existing methods often suffer from
sparse reward signals and unstable policy gradient updates, particularly in
RL-based approaches. To address the challenges, we propose PACS, a
novel RLVR framework that achieves imPlicit Actor
Critic coupling via a Supervised learning framework. By
treating the outcome reward as a predictable label, we reformulate the RLVR
problem into a supervised learning task over a score function parameterized by
the policy model and optimized using cross-entropy loss. A detailed gradient
analysis shows that this supervised formulation inherently recovers the
classical policy gradient update while implicitly coupling actor and critic
roles, yielding more stable and efficient training. Benchmarking on challenging
mathematical reasoning tasks, PACS outperforms strong RLVR baselines, such as
PPO and GRPO, achieving superior reasoning performance. For instance, PACS
achieves 59.78\% at pass@256 on AIME 2025, representing improvements of 13.32
and 14.36 points over PPO and GRPO. This simple yet powerful framework offers a
promising avenue for LLMs post-training with verifiable rewards. Our code and
data are available as open source at https://github.com/ritzz-ai/PACS.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning with verifiable rewards (RLVR), a concept closely aligned with the user's query on verifiable agentic systems. The PACS framework reformulates RLVR into a supervised learning task, which could be adapted for verifying and predicting action outcomes in model-based reinforcement learning agents. The gradient analysis and coupling of actor and critic roles provide valuable insights into stable and efficient training methods for systems requiring grounded reasoning and planning.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards (RLVR)
- Stable and efficient training methods
- Grounded reasoning and planning

**Potential Value:**

The researcher could leverage the PACS framework and its supervised learning approach to enhance verification and prediction capabilities in model-based reinforcement learning agents. The insights into stable training could be applied to improve agentic systems with state space reasoning.

---

## Paper 119: DCPO: Dynamic Clipping Policy Optimization

**Relevance Score:** 9/10

**Paper ID:** 2509.02333

**Authors:** Shihui Yang, Chengfeng Dou, Peidong Guo, Kai Lu, Qiang Ju (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02333)
- [arXiv](https://arxiv.org/abs/2509.02333)
- [GitHub](https://github.com/lime-RL/DCPO) (⭐ 45 stars)

**Abstract:**

Reinforcement Learning from Verifiable Rewards (RLVR) has emerged as a
promising framework for enhancing the reasoning capabilities of large language
models. However, existing approaches such as GRPO often suffer from zero
gradients. This problem arises primarily due to fixed clipping bounds for
token-level probability ratios and the standardization of identical rewards,
which can lead to ineffective gradient updates and underutilization of
generated responses. In this work, we propose Dynamic Clipping Policy
Optimization (DCPO), which introduces a dynamic clipping strategy that
adaptively adjusts the clipping bounds based on token-specific prior
probabilities to enhance token-level exploration, and a smooth advantage
standardization technique that standardizes rewards across cumulative training
steps to improve the response-level effective utilization of generated
responses. DCPO achieved state-of-the-art performance on four benchmarks based
on four different models. In particular, DCPO achieved an Avg@1 of 46.7 under
greedy decoding and an Avg@32 of 38.8 under 32 times sampling on the AIME24
benchmark, surpassing both DAPO (36.7/31.6) and GRPO (36.7/32.1) on the
Qwen2.5-Math-7B model. On the AIME25 benchmark based on Qwen2.5-14B, DCPO
achieves a performance of (23.3/19.0), surpassing GRPO (13.3/10.5) and DAPO
(20.0/15.3). Furthermore, DCPO achieved an average 28% improvement in the
nonzero advantage over GRPO in four models, doubled the training efficiency
over DAPO, and significantly reduced the token clipping ratio by an order of
magnitude compared to both GRPO and DAPO, while achieving superior performance.
These results highlight DCPO's effectiveness in leveraging generated data more
efficiently for reinforcement learning in large language models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning from verifiable rewards (RLVR), which aligns closely with the user's query on model-based reinforcement learning agents that use world models to verify and predict action outcomes. The proposed Dynamic Clipping Policy Optimization (DCPO) introduces techniques to enhance token-level exploration and response-level utilization, which are critical for reasoning and planning in agentic systems. The dynamic clipping strategy and smooth advantage standardization could be adapted to improve the verification and prediction capabilities of world models in state space reasoning.

**Key Connections to Your Query:**
- Reinforcement learning from verifiable rewards (RLVR)
- Dynamic clipping strategy for enhanced exploration
- Smooth advantage standardization for effective utilization of responses

**Potential Value:**

The researcher could directly apply DCPO's methods to improve the reasoning, planning, and verification capabilities of model-based RL agents in agentic systems.

---

## Paper 120: Universal Deep Research: Bring Your Own Model and Strategy

**Relevance Score:** 9/10

**Paper ID:** 2509.00244

**Authors:** Peter Belcak, Pavlo Molchanov

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.00244)
- [arXiv](https://arxiv.org/abs/2509.00244)
- [GitHub](https://github.com/NVlabs/UniversalDeepResearch) (⭐ 456 stars)

**Abstract:**

Deep research tools are among the most impactful and most commonly
encountered agentic systems today. We observe, however, that each deep research
agent introduced so far is hard-coded to carry out a particular research
strategy using a fixed choice of tools. We introduce Universal Deep Research
(UDR), a generalist agentic system that wraps around any language model and
enables the user to create, edit, and refine their own entirely custom deep
research strategies without any need for additional training or finetuning. To
showcase the generality of our system, we equip UDR with example minimal,
expansive, and intensive research strategies, and provide a user interface to
facilitate experimentation with the system.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Universal Deep Research (UDR), a generalist agentic system that allows users to create and refine custom research strategies using language models. It directly aligns with the user's query as it discusses agentic systems and provides a framework for integrating models into reasoning and planning tasks. The ability to customize strategies without additional training or fine-tuning is particularly relevant for designing verifiable agentic systems. The examples of minimal, expansive, and intensive research strategies could inspire approaches for state space reasoning and planning.

**Key Connections to Your Query:**
- Framework for agentic systems
- Customizable strategies for reasoning and planning
- Integration of models into agentic workflows

**Potential Value:**

The researcher can leverage the UDR framework to design and experiment with agentic systems that incorporate world models for state space reasoning and planning. The customizable strategies could be adapted for verifying and predicting action outcomes in model-based reinforcement learning.

---

## Paper 121: Robix: A Unified Model for Robot Interaction, Reasoning and Planning

**Relevance Score:** 9/10

**Paper ID:** 2509.01106

**Authors:** Huang Fang, Mengxi Zhang, Heng Dong, Wei Li, Zixuan Wang (and 4 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.01106)
- [arXiv](https://arxiv.org/abs/2509.01106)

**Abstract:**

We introduce Robix, a unified model that integrates robot reasoning, task
planning, and natural language interaction within a single vision-language
architecture. Acting as the high-level cognitive layer in a hierarchical robot
system, Robix dynamically generates atomic commands for the low-level
controller and verbal responses for human interaction, enabling robots to
follow complex instructions, plan long-horizon tasks, and interact naturally
with human within an end-to-end framework. Robix further introduces novel
capabilities such as proactive dialogue, real-time interruption handling, and
context-aware commonsense reasoning during task execution. At its core, Robix
leverages chain-of-thought reasoning and adopts a three-stage training
strategy: (1) continued pretraining to enhance foundational embodied reasoning
abilities including 3D spatial understanding, visual grounding, and
task-centric reasoning; (2) supervised finetuning to model human-robot
interaction and task planning as a unified reasoning-action sequence; and (3)
reinforcement learning to improve reasoning-action consistency and long-horizon
task coherence. Extensive experiments demonstrate that Robix outperforms both
open-source and commercial baselines (e.g., GPT-4o and Gemini 2.5 Pro) in
interactive task execution, demonstrating strong generalization across diverse
instruction types (e.g., open-ended, multi-stage, constrained, invalid, and
interrupted) and various user-involved tasks such as table bussing, grocery
shopping, and dietary filtering.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the integration of reasoning, planning, and interaction within a unified model for robotic systems. Robix employs chain-of-thought reasoning, task-centric reasoning, and reinforcement learning to achieve long-horizon task planning and reasoning-action consistency. These aspects align closely with the query's focus on world models for verifiable agentic systems and model-based reinforcement learning. The paper also introduces novel capabilities such as proactive dialogue and context-aware commonsense reasoning, which could enhance the design of predictive and verifiable world models.

**Key Connections to Your Query:**
- Unified reasoning and planning model
- Chain-of-thought reasoning for task planning
- Reinforcement learning for reasoning-action consistency

**Potential Value:**

The researcher can directly apply insights from Robix's architecture and training strategies to develop world models that verify and predict action outcomes while supporting state space reasoning and planning.

---

## Paper 122: Planning with Reasoning using Vision Language World Model

**Relevance Score:** 9/10

**Paper ID:** 2509.02722

**Authors:** Delong Chen, Theo Moutakanni, Willy Chung, Yejin Bang, Ziwei Ji (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02722)
- [arXiv](https://arxiv.org/abs/2509.02722)

**Abstract:**

Effective planning requires strong world models, but high-level world models
that can understand and reason about actions with semantic and temporal
abstraction remain largely underdeveloped. We introduce the Vision Language
World Model (VLWM), a foundation model trained for language-based world
modeling on natural videos. Given visual observations, the VLWM first infers
the overall goal achievements then predicts a trajectory composed of
interleaved actions and world state changes. Those targets are extracted by
iterative LLM Self-Refine conditioned on compressed future observations
represented by Tree of Captions. The VLWM learns both an action policy and a
dynamics model, which respectively facilitates reactive system-1 plan decoding
and reflective system-2 planning via cost minimization. The cost evaluates the
semantic distance between the hypothetical future states given by VLWM
roll-outs and the expected goal state, and is measured by a critic model that
we trained in a self-supervised manner. The VLWM achieves state-of-the-art
Visual Planning for Assistance (VPA) performance on both benchmark evaluations
and our proposed PlannerArena human evaluations, where system-2 improves the
Elo score by +27% upon system-1. The VLWM models also outperforms strong VLM
baselines on RoboVQA and WorldPrediction benchmark.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the development of world models for reasoning and planning, which aligns closely with the query. The Vision Language World Model (VLWM) integrates semantic and temporal abstraction for reasoning about actions and state changes, and employs both reactive and reflective planning mechanisms. The use of cost minimization to evaluate hypothetical future states and the self-supervised critic model are particularly pertinent to verifying and predicting action outcomes in agentic systems. The paper also demonstrates state-of-the-art performance in visual planning tasks, which could provide valuable benchmarks and methodologies for the researcher's work.

**Key Connections to Your Query:**
- Development of high-level world models for reasoning and planning
- Integration of reactive and reflective planning mechanisms
- Use of cost minimization for evaluating future states

**Potential Value:**

The researcher could adapt the VLWM framework and methodologies for designing verifiable agentic systems with state space reasoning and planning. The benchmarks and evaluation methods could also serve as valuable references.

---

## Paper 123: Manipulation as in Simulation: Enabling Accurate Geometry Perception in
  Robots

**Relevance Score:** 9/10

**Paper ID:** 2509.02530

**Authors:** Minghuan Liu, Zhengbang Zhu, Xiaoshen Han, Peng Hu, Haotong Lin (and 10 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02530)
- [arXiv](https://arxiv.org/abs/2509.02530)
- [GitHub](https://github.com/ByteDance-Seed/manip-as-in-sim-suite) (⭐ 135 stars)

**Abstract:**

Modern robotic manipulation primarily relies on visual observations in a 2D
color space for skill learning but suffers from poor generalization. In
contrast, humans, living in a 3D world, depend more on physical properties-such
as distance, size, and shape-than on texture when interacting with objects.
Since such 3D geometric information can be acquired from widely available depth
cameras, it appears feasible to endow robots with similar perceptual
capabilities. Our pilot study found that using depth cameras for manipulation
is challenging, primarily due to their limited accuracy and susceptibility to
various types of noise. In this work, we propose Camera Depth Models (CDMs) as
a simple plugin on daily-use depth cameras, which take RGB images and raw depth
signals as input and output denoised, accurate metric depth. To achieve this,
we develop a neural data engine that generates high-quality paired data from
simulation by modeling a depth camera's noise pattern. Our results show that
CDMs achieve nearly simulation-level accuracy in depth prediction, effectively
bridging the sim-to-real gap for manipulation tasks. Notably, our experiments
demonstrate, for the first time, that a policy trained on raw simulated depth,
without the need for adding noise or real-world fine-tuning, generalizes
seamlessly to real-world robots on two challenging long-horizon tasks involving
articulated, reflective, and slender objects, with little to no performance
degradation. We hope our findings will inspire future research in utilizing
simulation data and 3D information in general robot policies.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces methods for improving perception in robots using depth cameras, bridging the sim-to-real gap for manipulation tasks. Accurate geometry perception and the use of Camera Depth Models (CDMs) align closely with the user's query on verifiable agentic systems, as they enable prediction and verification of action outcomes. The focus on long-horizon tasks and generalization to real-world robots directly connects to planning and state space reasoning in model-based reinforcement learning.

**Key Connections to Your Query:**
- Sim-to-real transfer for manipulation tasks
- Accurate metric depth prediction for state space modeling

**Potential Value:**

The researcher can learn about methods for improving perception in agentic systems, particularly how CDMs enhance state space reasoning and planning. The paper provides actionable insights into bridging simulation and real-world applications, which is crucial for verifiable systems.

---

## Paper 124: Loong: Synthesize Long Chain-of-Thoughts at Scale through Verifiers

**Relevance Score:** 9/10

**Paper ID:** 2509.03059

**Authors:** Xingyue Huang, Rishabh, Gregor Franke, Ziyi Yang, Jiamu Bai (and 41 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.03059)
- [arXiv](https://arxiv.org/abs/2509.03059)
- [GitHub](https://github.com/camel-ai/loong) (⭐ 478 stars)

**Abstract:**

Recent advances in Large Language Models (LLMs) have shown that their
reasoning capabilities can be significantly improved through Reinforcement
Learning with Verifiable Reward (RLVR), particularly in domains like
mathematics and programming, where ground-truth correctness can be
automatically evaluated. However, extending this success to other
reasoning-intensive domains remains challenging due to the scarcity of
high-quality, verifiable datasets and the high cost of human supervision. In
this work, we introduce the Loong Project: an open-source framework for
scalable synthetic data generation and verification across a diverse range of
reasoning-intensive domains. The framework consists of two key components: (1)
LoongBench, a curated seed dataset containing 8,729 human-vetted examples
across 12 domains (e.g., Advanced Mathematics, Chemistry, Logic), each paired
with executable code and rich metadata; and (2) LoongEnv, a modular synthetic
data generation environment that supports multiple prompting strategies to
produce new question-answer-code triples. Together, these components form an
agent-environment loop that enables reinforcement learning, where an LLM-based
agent is rewarded for generating Chain-of-Thought (CoT) solutions that align
with code-executed answers. Empirically, we benchmark LoongBench on a broad
suite of both open-source and proprietary LLMs to evaluate domain coverage and
reveal performance bottlenecks. In addition, we conduct a comprehensive
analysis of synthetic data generated by LoongEnv, examining correctness,
difficulty, and diversity. Code and documentation are available at
https://github.com/camel-ai/loong.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning and planning in agentic systems through reinforcement learning with verifiable rewards (RLVR). The Loong framework introduces synthetic data generation and verification mechanisms, which are critical for developing world models that can predict and verify action outcomes. The use of Chain-of-Thought (CoT) solutions and executable code for reasoning-intensive domains aligns closely with the query's focus on state space reasoning and planning. Additionally, the agent-environment loop described in the paper provides a structured approach for reinforcement learning, which could be directly applicable to model-based RL agents using world models.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Synthetic data generation and verification
- Chain-of-Thought solutions for reasoning

**Potential Value:**

The researcher can gain insights into scalable synthetic data generation, verifiable reasoning frameworks, and agent-environment loops for reinforcement learning, all of which are critical for developing world models capable of state space reasoning and planning.

---

## Paper 125: LatticeWorld: A Multimodal Large Language Model-Empowered Framework for
  Interactive Complex World Generation

**Relevance Score:** 9/10

**Paper ID:** 2509.05263

**Authors:** Yinglin Duan, Zhengxia Zou, Tongwei Gu, Wei Jia, Zhan Zhao (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.05263)
- [arXiv](https://arxiv.org/abs/2509.05263)

**Abstract:**

Recent research has been increasingly focusing on developing 3D world models
that simulate complex real-world scenarios. World models have found broad
applications across various domains, including embodied AI, autonomous driving,
entertainment, etc. A more realistic simulation with accurate physics will
effectively narrow the sim-to-real gap and allow us to gather rich information
about the real world conveniently. While traditional manual modeling has
enabled the creation of virtual 3D scenes, modern approaches have leveraged
advanced machine learning algorithms for 3D world generation, with most recent
advances focusing on generative methods that can create virtual worlds based on
user instructions. This work explores such a research direction by proposing
LatticeWorld, a simple yet effective 3D world generation framework that
streamlines the industrial production pipeline of 3D environments. LatticeWorld
leverages lightweight LLMs (LLaMA-2-7B) alongside the industry-grade rendering
engine (e.g., Unreal Engine 5) to generate a dynamic environment. Our proposed
framework accepts textual descriptions and visual instructions as multimodal
inputs and creates large-scale 3D interactive worlds with dynamic agents,
featuring competitive multi-agent interaction, high-fidelity physics
simulation, and real-time rendering. We conduct comprehensive experiments to
evaluate LatticeWorld, showing that it achieves superior accuracy in scene
layout generation and visual fidelity. Moreover, LatticeWorld achieves over a
90times increase in industrial production efficiency while maintaining high
creative quality compared with traditional manual production methods. Our demo
video is available at https://youtu.be/8VWZXpERR18

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the generation of complex 3D world models with multimodal inputs and dynamic agents, which aligns closely with the user's query. The framework incorporates physics simulation, multi-agent interaction, and real-time rendering, making it highly relevant for developing verifiable agentic systems with state space reasoning and planning. The use of lightweight LLMs and integration with industry-grade rendering engines could inspire approaches for creating realistic world models for model-based reinforcement learning agents.

**Key Connections to Your Query:**
- 3D world generation for agentic systems
- Dynamic agent interaction and physics simulation
- Multimodal input processing

**Potential Value:**

The researcher can gain critical insights into creating realistic and interactive world models, leveraging multimodal inputs and physics simulations for verifying and predicting action outcomes in agentic systems.

---

## Paper 126: Reinforcement Learning Foundations for Deep Research Systems: A Survey

**Relevance Score:** 9/10

**Paper ID:** 2509.06733

**Authors:** Wenjun Li, Zhi Chen, Jingru Lin, Hannan Cao, Wei Han (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06733)
- [arXiv](https://arxiv.org/abs/2509.06733)
- [GitHub](https://github.com/wenjunli-0/deepresearch-survey) (⭐ 43 stars)

**Abstract:**

Deep research systems, agentic AI that solve complex, multi-step tasks by
coordinating reasoning, search across the open web and user files, and tool
use, are moving toward hierarchical deployments with a Planner, Coordinator,
and Executors. In practice, training entire stacks end-to-end remains
impractical, so most work trains a single planner connected to core tools such
as search, browsing, and code. While SFT imparts protocol fidelity, it suffers
from imitation and exposure biases and underuses environment feedback.
Preference alignment methods such as DPO are schema and proxy-dependent,
off-policy, and weak for long-horizon credit assignment and multi-objective
trade-offs. A further limitation of SFT and DPO is their reliance on human
defined decision points and subskills through schema design and labeled
comparisons. Reinforcement learning aligns with closed-loop, tool-interaction
research by optimizing trajectory-level policies, enabling exploration,
recovery behaviors, and principled credit assignment, and it reduces dependence
on such human priors and rater biases.
  This survey is, to our knowledge, the first dedicated to the RL foundations
of deep research systems. It systematizes work after DeepSeek-R1 along three
axes: (i) data synthesis and curation; (ii) RL methods for agentic research
covering stability, sample efficiency, long context handling, reward and credit
design, multi-objective optimization, and multimodal integration; and (iii)
agentic RL training systems and frameworks. We also cover agent architecture
and coordination, as well as evaluation and benchmarks, including recent QA,
VQA, long-form synthesis, and domain-grounded, tool-interaction tasks. We
distill recurring patterns, surface infrastructure bottlenecks, and offer
practical guidance for training robust, transparent deep research agents with
RL.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it surveys reinforcement learning foundations for deep research systems, which align closely with the user's query. It discusses hierarchical agentic systems with planners, coordinators, and executors, as well as RL methods for optimizing trajectory-level policies and handling long contexts. The focus on principled credit assignment, multi-objective optimization, and multimodal integration directly connects to world models for verifiable agentic systems. Additionally, the paper provides insights into data synthesis, reward design, and stability, which are critical for verifying and predicting action outcomes.

**Key Connections to Your Query:**
- Hierarchical agentic systems
- Reinforcement learning for trajectory-level policies
- Credit assignment and multi-objective optimization

**Potential Value:**

The researcher can gain foundational knowledge on RL methods for agentic systems, as well as practical insights into designing and training world models for state space reasoning and planning.

---

## Paper 127: Saturation-Driven Dataset Generation for LLM Mathematical Reasoning in
  the TPTP Ecosystem

**Relevance Score:** 9/10

**Paper ID:** 2509.06809

**Authors:** Valentin Quesnel, Damien Sileo

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06809)
- [arXiv](https://arxiv.org/abs/2509.06809)
- [GitHub](https://github.com/sileod/reasoning_core/) (⭐ 30 stars)

**Abstract:**

The scarcity of high-quality, logically sound data is a critical bottleneck
for advancing the mathematical reasoning of Large Language Models (LLMs). Our
work confronts this challenge by turning decades of automated theorem proving
research into a scalable data engine. Rather than relying on error-prone LLMs
or complex proof-assistant syntax like Lean and Isabelle, our framework
leverages E-prover's saturation capabilities on the vast TPTP axiom library to
derive a massive, guaranteed-valid corpus of theorems. Our pipeline is
principled and simple: saturate axioms, filter for "interesting" theorems, and
generate tasks. With no LLMs in the loop, we eliminate factual errors by
construction. This purely symbolic data is then transformed into three
difficulty-controlled challenges: entailment verification, premise selection,
and proof reconstruction. Our zero-shot experiments on frontier models reveal a
clear weakness: performance collapses on tasks requiring deep, structural
reasoning. Our framework provides both the diagnostic tool to measure this gap
and a scalable source of symbolic training data to address it. We make the code
and data publicly available.
  https://github.com/sileod/reasoning_core
https://hf.co/datasets/reasoning-core/rc1

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the generation of high-quality symbolic datasets for mathematical reasoning, leveraging automated theorem proving techniques. The focus on entailment verification, premise selection, and proof reconstruction tasks aligns closely with the user's interest in state space reasoning and planning. The saturation-driven dataset generation methodology provides a scalable and principled approach for creating data that could be used to train model-based reinforcement learning agents to verify and predict action outcomes. Additionally, the emphasis on structural reasoning and guaranteed-valid data aligns with the need for verifiable systems.

**Key Connections to Your Query:**
- Entailment verification and proof reconstruction
- Scalable symbolic dataset generation
- Focus on structural reasoning

**Potential Value:**

The researcher can use the dataset generation framework and tasks to train and evaluate world models for agentic systems, particularly in contexts requiring deep reasoning and verifiable predictions.

---

## Paper 128: Mechanistic interpretability for steering vision-language-action models

**Relevance Score:** 9/10

**Paper ID:** 2509.00328

**Authors:** Bear Häon, Kaylene Stocking, Ian Chuang, Claire Tomlin

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.00328)
- [arXiv](https://arxiv.org/abs/2509.00328)

**Abstract:**

Vision-Language-Action (VLA) models are a promising path to realizing
generalist embodied agents that can quickly adapt to new tasks, modalities, and
environments. However, methods for interpreting and steering VLAs fall far
short of classical robotics pipelines, which are grounded in explicit models of
kinematics, dynamics, and control. This lack of mechanistic insight is a
central challenge for deploying learned policies in real-world robotics, where
robustness and explainability are critical. Motivated by advances in
mechanistic interpretability for large language models, we introduce the first
framework for interpreting and steering VLAs via their internal
representations, enabling direct intervention in model behavior at inference
time. We project feedforward activations within transformer layers onto the
token embedding basis, identifying sparse semantic directions - such as speed
and direction - that are causally linked to action selection. Leveraging these
findings, we introduce a general-purpose activation steering method that
modulates behavior in real time, without fine-tuning, reward signals, or
environment interaction. We evaluate this method on two recent open-source
VLAs, Pi0 and OpenVLA, and demonstrate zero-shot behavioral control in
simulation (LIBERO) and on a physical robot (UR5). This work demonstrates that
interpretable components of embodied VLAs can be systematically harnessed for
control - establishing a new paradigm for transparent and steerable foundation
models in robotics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses mechanisms for interpreting and steering embodied agents using vision-language-action models. The focus on mechanistic interpretability and activation steering aligns closely with the query's emphasis on verifiable agentic systems and predictive reasoning. The framework for identifying sparse semantic directions causally linked to action selection provides a novel approach to verifying and predicting action outcomes, which is central to the query.

**Key Connections to Your Query:**
- Mechanistic interpretability of embodied agents
- Activation steering for real-time behavior modulation
- Causal links between internal representations and actions

**Potential Value:**

The researcher can gain critical insights into methods for verifying and steering agent behavior, leveraging internal representations for transparent and robust control. This paper offers a foundational framework for integrating interpretability into world models and planning systems.

---

## Paper 129: World Modeling with Probabilistic Structure Integration

**Relevance Score:** 9/10

**Paper ID:** 2509.09737

**Authors:** Klemen Kotar, Wanhee Lee, Rahul Venkatesh, Honglin Chen, Daniel Bear (and 11 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.09737)
- [arXiv](https://arxiv.org/abs/2509.09737)

**Abstract:**

We present Probabilistic Structure Integration (PSI), a system for learning
richly controllable and flexibly promptable world models from data. PSI
consists of a three-step cycle. The first step, Probabilistic prediction,
involves building a probabilistic graphical model Psi of the data, in the form
of a random-access autoregressive sequence model. Psi supports a complete set
of learned conditional distributions describing the dependence of any variables
in the data on any other set of variables. In step 2, Structure extraction, we
show how to extract underlying low-dimensional properties in the data,
corresponding to a diverse set of meaningful "intermediate structures", in a
zero-shot fashion via causal inference on Psi. Step 3, Integration, completes
the cycle by converting these structures into new token types that are then
continually mixed back into the training diet as conditioning signals and
prediction targets. Each such cycle augments the capabilities of Psi, both
allowing it to model the underlying data better, and creating new control
handles -- akin to an LLM-like universal prompting language. We train an
instance of Psi on 1.4 trillion tokens of internet video data; we use it to
perform a variety of useful video prediction and understanding inferences; we
extract state-of-the-art optical flow, self-supervised depth and object
segmentation; and we use these structures to support a full cycle of predictive
improvements.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the development of world models with probabilistic structure integration, which aligns closely with the query's focus on state space reasoning and planning. The PSI framework's use of probabilistic graphical models, causal inference, and integration of intermediate structures offers a comprehensive approach to building controllable and promptable world models. The ability to extract meaningful intermediate structures and use them for predictive improvements is particularly valuable for verifying and predicting action outcomes in agentic systems.

**Key Connections to Your Query:**
- Probabilistic graphical models for world modeling
- Causal inference for structure extraction
- Integration of intermediate structures for improved predictions

**Potential Value:**

The researcher can gain critical insights into probabilistic approaches for world modeling, causal inference techniques, and methods for improving control and prediction capabilities in agentic systems.

---

## Paper 130: OmniWorld: A Multi-Domain and Multi-Modal Dataset for 4D World Modeling

**Relevance Score:** 9/10

**Paper ID:** 2509.12201

**Authors:** Yang Zhou, Yifan Wang, Jianjun Zhou, Wenzheng Chang, Haoyu Guo (and 14 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.12201)
- [arXiv](https://arxiv.org/abs/2509.12201)
- [GitHub](https://github.com/yangzhou24/OmniWorld) (⭐ 409 stars)

**Abstract:**

The field of 4D world modeling - aiming to jointly capture spatial geometry
and temporal dynamics - has witnessed remarkable progress in recent years,
driven by advances in large-scale generative models and multimodal learning.
However, the development of truly general 4D world models remains fundamentally
constrained by the availability of high-quality data. Existing datasets and
benchmarks often lack the dynamic complexity, multi-domain diversity, and
spatial-temporal annotations required to support key tasks such as 4D geometric
reconstruction, future prediction, and camera-control video generation. To
address this gap, we introduce OmniWorld, a large-scale, multi-domain,
multi-modal dataset specifically designed for 4D world modeling. OmniWorld
consists of a newly collected OmniWorld-Game dataset and several curated public
datasets spanning diverse domains. Compared with existing synthetic datasets,
OmniWorld-Game provides richer modality coverage, larger scale, and more
realistic dynamic interactions. Based on this dataset, we establish a
challenging benchmark that exposes the limitations of current state-of-the-art
(SOTA) approaches in modeling complex 4D environments. Moreover, fine-tuning
existing SOTA methods on OmniWorld leads to significant performance gains
across 4D reconstruction and video generation tasks, strongly validating
OmniWorld as a powerful resource for training and evaluation. We envision
OmniWorld as a catalyst for accelerating the development of general-purpose 4D
world models, ultimately advancing machines' holistic understanding of the
physical world.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces OmniWorld, a multi-domain and multi-modal dataset designed for 4D world modeling, which aligns closely with the query's focus on world models for reasoning and planning. The dataset supports tasks such as future prediction and dynamic reconstruction, which are critical for model-based reinforcement learning and verifying action outcomes. The paper also highlights limitations of current state-of-the-art approaches and demonstrates how fine-tuning on OmniWorld improves performance, offering valuable insights for developing and refining world models in agentic systems.

**Key Connections to Your Query:**
- 4D world modeling
- Future prediction
- Dynamic reconstruction
- Benchmarking limitations of current models

**Potential Value:**

The researcher can leverage the OmniWorld dataset and benchmarks to develop and evaluate world models for reasoning and planning. The insights into improving state-of-the-art methods and addressing dynamic complexity are directly applicable to the query domain.

---

## Paper 131: Nav-R1: Reasoning and Navigation in Embodied Scenes

**Relevance Score:** 9/10

**Paper ID:** 2509.10884

**Authors:** Qingxiang Liu, Ting Huang, Zeyu Zhang, Hao Tang

**Institutions:** Peking University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.10884)
- [arXiv](https://arxiv.org/abs/2509.10884)
- [GitHub](https://github.com/AIGeeksGroup/Nav-R1) (⭐ 96 stars)

**Abstract:**

Embodied navigation requires agents to integrate perception, reasoning, and
action for robust interaction in complex 3D environments. Existing approaches
often suffer from incoherent and unstable reasoning traces that hinder
generalization across diverse environments, and difficulty balancing
long-horizon semantic reasoning with low-latency control for real-time
navigation. To address these challenges, we propose Nav-R1, an embodied
foundation model that unifies reasoning in embodied environments. We first
construct Nav-CoT-110K, a large-scale dataset of step-by-step Chains-of-Thought
(CoT) for embodied tasks, which enables cold-start initialization with
structured reasoning. Building on this foundation, we design a GRPO-based
reinforcement learning framework with three complementary rewards: format,
understanding, and navigation, to improve structural adherence, semantic
grounding, and path fidelity. Furthermore, we introduce a Fast-in-Slow
reasoning paradigm, decoupling deliberate semantic reasoning from low-latency
reactive control for efficient yet coherent navigation. Extensive evaluations
on embodied AI benchmarks demonstrate that Nav-R1 consistently outperforms
strong baselines, with over 8% average improvement in reasoning and navigation
performance. Real-world deployment on a mobile robot further validates its
robustness under limited onboard resources. Code:
https://github.com/AIGeeksGroup/Nav-R1. Website:
https://aigeeksgroup.github.io/Nav-R1.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning and navigation in embodied environments, which aligns closely with the query's focus on state space reasoning and planning. The introduction of Nav-R1, an embodied foundation model that integrates perception, reasoning, and action, is particularly valuable for developing verifiable agentic systems. The Fast-in-Slow reasoning paradigm, which decouples semantic reasoning from reactive control, offers a novel approach to balancing long-term planning with real-time execution. Additionally, the use of reinforcement learning with structured reasoning rewards provides methodological insights that could be adapted to world models for verifying and predicting action outcomes.

**Key Connections to Your Query:**
- Embodied navigation integrating perception, reasoning, and action
- Fast-in-Slow reasoning paradigm for efficient planning and control
- Reinforcement learning framework with structured reasoning rewards

**Potential Value:**

The researcher can learn how to design agentic systems that unify reasoning and navigation, leveraging structured reasoning and reinforcement learning techniques to enhance state space reasoning and planning capabilities.

---

## Paper 132: RecoWorld: Building Simulated Environments for Agentic Recommender
  Systems

**Relevance Score:** 9/10

**Paper ID:** 2509.10397

**Authors:** Fei Liu, Xinyu Lin, Hanchao Yu, Mingyuan Wu, Jianyu Wang (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.10397)
- [arXiv](https://arxiv.org/abs/2509.10397)

**Abstract:**

We present RecoWorld, a blueprint for building simulated environments
tailored to agentic recommender systems. Such environments give agents a proper
training space where they can learn from errors without impacting real users.
RecoWorld distinguishes itself with a dual-view architecture: a simulated user
and an agentic recommender engage in multi-turn interactions aimed at
maximizing user retention. The user simulator reviews recommended items,
updates its mindset, and when sensing potential user disengagement, generates
reflective instructions. The agentic recommender adapts its recommendations by
incorporating these user instructions and reasoning traces, creating a dynamic
feedback loop that actively engages users. This process leverages the
exceptional reasoning capabilities of modern LLMs. We explore diverse content
representations within the simulator, including text-based, multimodal, and
semantic ID modeling, and discuss how multi-turn RL enables the recommender to
refine its strategies through iterative interactions. RecoWorld also supports
multi-agent simulations, allowing creators to simulate the responses of
targeted user populations. It marks an important first step toward recommender
systems where users and agents collaboratively shape personalized information
streams. We envision new interaction paradigms where "user instructs,
recommender responds," jointly optimizing user retention and engagement.

### 🎯 Relevance Analysis

**Reasoning:**

RecoWorld directly addresses the creation of simulated environments for agentic systems, focusing on multi-turn interactions, reasoning, and reinforcement learning. It explores how agents can refine strategies through iterative interactions and incorporates reasoning traces to adapt recommendations. These aspects align closely with the query's focus on world models, state space reasoning, and planning, particularly in the context of model-based reinforcement learning agents verifying and predicting action outcomes.

**Key Connections to Your Query:**
- Simulated environments for agentic systems
- Multi-turn reinforcement learning for strategy refinement
- Dynamic feedback loops leveraging reasoning capabilities

**Potential Value:**

The researcher can gain critical insights into designing simulated environments, leveraging reasoning traces, and implementing multi-turn RL for verifiable agentic systems with predictive capabilities.

---

## Paper 133: LIMI: Less is More for Agency

**Relevance Score:** 9/10

**Paper ID:** 2509.17567

**Authors:** Yang Xiao, Mohan Jiang, Jie Sun, Keyu Li, Jifan Lin (and 16 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.17567)
- [arXiv](https://arxiv.org/abs/2509.17567)
- [GitHub](https://github.com/GAIR-NLP/LIMI) (⭐ 156 stars)

**Abstract:**

We define Agency as the emergent capacity of AI systems to function as
autonomous agents actively discovering problems, formulating hypotheses, and
executing solutions through self-directed engagement with environments and
tools. This fundamental capability marks the dawn of the Age of AI Agency,
driven by a critical industry shift: the urgent need for AI systems that don't
just think, but work. While current AI excels at reasoning and generating
responses, industries demand autonomous agents that can execute tasks, operate
tools, and drive real-world outcomes. As agentic intelligence becomes the
defining characteristic separating cognitive systems from productive workers,
efficiently cultivating machine autonomy becomes paramount. Current approaches
assume that more data yields better agency, following traditional scaling laws
from language modeling. We fundamentally challenge this paradigm. LIMI (Less Is
More for Intelligent Agency) demonstrates that agency follows radically
different development principles. Through strategic focus on collaborative
software development and scientific research workflows, we show that
sophisticated agentic intelligence can emerge from minimal but strategically
curated demonstrations of autonomous behavior. Using only 78 carefully designed
training samples, LIMI achieves 73.5% on comprehensive agency benchmarks,
dramatically outperforming state-of-the-art models: Kimi-K2-Instruct (24.1%),
DeepSeek-V3.1 (11.9%), Qwen3-235B-A22B-Instruct (27.5%), and GLM-4.5 (45.1%).
Most strikingly, LIMI demonstrates 53.7% improvement over models trained on
10,000 samples-achieving superior agentic intelligence with 128 times fewer
samples. Our findings establish the Agency Efficiency Principle: machine
autonomy emerges not from data abundance but from strategic curation of
high-quality agentic demonstrations.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the concept of agency in AI systems, emphasizing autonomous behavior, problem discovery, hypothesis formulation, and solution execution. It challenges traditional scaling laws and proposes a minimal-data approach to cultivate agentic intelligence. While it does not explicitly mention world models or model-based reinforcement learning, its focus on emergent agency and benchmarks for evaluating agentic systems aligns closely with the user's query. The strategic focus on collaborative workflows and minimal demonstrations could inspire methods for verifying and predicting action outcomes.

**Key Connections to Your Query:**
- Emergent agency in AI systems
- Minimal-data approach for intelligent agency
- Benchmarks for agentic intelligence

**Potential Value:**

The researcher can gain critical insights into cultivating agency in AI systems, including methods for evaluating agentic behavior and designing minimal yet effective training paradigms. This paper could inform approaches to developing and verifying agentic systems with world models.

---

## Paper 134: Mano Report

**Relevance Score:** 9/10

**Paper ID:** 2509.17336

**Authors:** Tianyu Fu, Anyang Su, Chenxu Zhao, Hanning Wang, Minghui Wu (and 18 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.17336)
- [arXiv](https://arxiv.org/abs/2509.17336)

**Abstract:**

Graphical user interfaces (GUIs) are the primary medium for human-computer
interaction, yet automating GUI interactions remains challenging due to the
complexity of visual elements, dynamic environments, and the need for
multi-step reasoning. Existing methods based on vision-language models (VLMs)
often suffer from limited resolution, domain mismatch, and insufficient
sequential decisionmaking capability. To address these issues, we propose Mano,
a robust GUI agent built upon a multi-modal foundation model pre-trained on
extensive web and computer system data. Our approach integrates a novel
simulated environment for high-fidelity data generation, a three-stage training
pipeline (supervised fine-tuning, offline reinforcement learning, and online
reinforcement learning), and a verification module for error recovery. Mano
demonstrates state-of-the-art performance on multiple GUI benchmarks, including
Mind2Web and OSWorld, achieving significant improvements in success rate and
operational accuracy. Our work provides new insights into the effective
integration of reinforcement learning with VLMs for practical GUI agent
deployment, highlighting the importance of domain-specific data, iterative
training, and holistic reward design.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning and verification in agentic systems. The proposed Mano framework integrates reinforcement learning with vision-language models (VLMs) and includes a verification module for error recovery, which aligns closely with the query's focus on verifiable agentic systems. The use of a simulated environment for high-fidelity data generation and iterative training pipelines provides valuable methodological insights for developing world models capable of state space reasoning and planning. Additionally, the emphasis on holistic reward design and domain-specific data could inspire new approaches to model-based reinforcement learning.

**Key Connections to Your Query:**
- Integration of reinforcement learning with verification modules
- Simulated environments for high-fidelity data generation
- Iterative training pipelines for agentic systems

**Potential Value:**

The researcher can gain critical insights into designing verifiable agentic systems, leveraging simulated environments for training, and integrating verification mechanisms to ensure reliable predictions and outcomes.

---

## Paper 135: Reasoning Core: A Scalable RL Environment for LLM Symbolic Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2509.18083

**Authors:** Valentin Lacombe, Valentin Quesnel, Damien Sileo

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.18083)
- [arXiv](https://arxiv.org/abs/2509.18083)
- [GitHub](https://github.com/sileod/reasoning_core) (⭐ 30 stars)

**Abstract:**

We introduce Reasoning Core, a new scalable environment for Reinforcement
Learning with Verifiable Rewards (RLVR), designed to advance foundational
symbolic reasoning in Large Language Models (LLMs). Unlike existing benchmarks
that focus on games or isolated puzzles, Reasoning Core procedurally generates
problems across core formal domains, including PDDL planning, first-order
logic, context-free grammar parsing, causal reasoning, and system equation
solving. The environment is built on key design principles of high-generality
problem distributions, verification via external tools, and continuous
difficulty control, which together provide a virtually infinite supply of novel
training instances. Initial zero-shot evaluations with frontier LLMs confirm
the difficulty of Reasoning Core's tasks, positioning it as a promising
resource to improve the reasoning capabilities of future models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Reasoning Core, a scalable RL environment designed for symbolic reasoning with verifiable rewards. It directly aligns with the query by addressing verifiable agentic systems, reasoning, and planning. The inclusion of procedurally generated problems across formal domains like PDDL planning and causal reasoning is highly relevant for state-space reasoning and model-based RL agents. The emphasis on verification via external tools and continuous difficulty control provides critical insights for designing systems that can predict and verify action outcomes.

**Key Connections to Your Query:**
- Procedural generation of reasoning tasks
- PDDL planning and causal reasoning
- Verification via external tools

**Potential Value:**

The researcher can leverage Reasoning Core as a benchmark or inspiration for developing agentic systems with verifiable reasoning and planning capabilities. Its design principles and task diversity could directly inform the creation of robust world models.

---

## Paper 136: SCAN: Self-Denoising Monte Carlo Annotation for Robust Process Reward
  Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.16548

**Authors:** Yuyang Ding, Xinyu Shi, Juntao Li, Xiaobo Liang, Zhaopeng Tu (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.16548)
- [arXiv](https://arxiv.org/abs/2509.16548)
- [GitHub](https://github.com/yyDing1/SCAN-PRM) (⭐ 2 stars)

**Abstract:**

Process reward models (PRMs) offer fine-grained, step-level evaluations that
facilitate deeper reasoning processes in large language models (LLMs), proving
effective in complex tasks like mathematical reasoning. However, developing
PRMs is challenging due to the high cost and limited scalability of
human-annotated data. Synthetic data from Monte Carlo (MC) estimation is a
promising alternative but suffers from a high noise ratio, which can cause
overfitting and hinder large-scale training. In this work, we conduct a
preliminary study on the noise distribution in synthetic data from MC
estimation, identifying that annotation models tend to both underestimate and
overestimate step correctness due to limitations in their annotation
capabilities. Building on these insights, we propose Self-Denoising Monte Carlo
Annotation (SCAN), an efficient data synthesis and noise-tolerant learning
framework. Our key findings indicate that: (1) Even lightweight models (e.g.,
1.5B parameters) can produce high-quality annotations through a self-denoising
strategy, enabling PRMs to achieve superior performance with only 6% the
inference cost required by vanilla MC estimation. (2) With our robust learning
strategy, PRMs can effectively learn from this weak supervision, achieving a
39.2 F1 score improvement (from 19.9 to 59.1) in ProcessBench. Despite using
only a compact synthetic dataset, our models surpass strong baselines,
including those trained on large-scale human-annotated datasets such as
PRM800K. Furthermore, performance continues to improve as we scale up the
synthetic data, highlighting the potential of SCAN for scalable,
cost-efficient, and robust PRM training.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it focuses on process reward models (PRMs) that facilitate deeper reasoning processes, which aligns closely with the user's query on verifiable agentic systems. The proposed Self-Denoising Monte Carlo Annotation (SCAN) framework addresses challenges in synthetic data noise and introduces robust learning strategies, which could be directly applied to model-based reinforcement learning agents. The insights into noise distribution and step-level evaluations are particularly valuable for designing systems that verify and predict action outcomes.

**Key Connections to Your Query:**
- Step-level evaluations for deeper reasoning processes
- Noise-tolerant learning strategies for synthetic data
- Monte Carlo estimation techniques for robust reward modeling

**Potential Value:**

The researcher can leverage the SCAN framework to improve the robustness and scalability of world models for agentic systems, particularly in handling noisy data and verifying action outcomes.

---

## Paper 137: Tree Search for LLM Agent Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.21240

**Authors:** Yuxiang Ji, Ziyu Ma, Yong Wang, Guanhua Chen, Xiangxiang Chu (and 1 more)

**Institutions:** AMAP-ML

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21240)
- [arXiv](https://arxiv.org/abs/2509.21240)
- [GitHub](https://github.com/AMAP-ML/Tree-GRPO) (⭐ 262 stars)

**Abstract:**

Recent advances in reinforcement learning (RL) have significantly enhanced
the agentic capabilities of large language models (LLMs). In long-term and
multi-turn agent tasks, existing approaches driven solely by outcome rewards
often suffer from the problem of sparse supervision. To address the challenge,
we propose Tree-based Group Relative Policy Optimization (Tree-GRPO), a grouped
agent RL method based on tree search, where each tree node represents the
complete agent interaction step. By sharing common prefixes, the tree search
sampling increases the number of rollouts achievable within a fixed budget of
tokens or tool calls. Moreover, we find that the tree-structured trajectory
naturally allows the construction of step-wise process supervised signals even
using only the outcome reward. Based on this, Tree-GRPO estimates the grouped
relative advantages both on intra-tree and inter-tree levels. Through
theoretical analysis, we demonstrate that the objective of intra-tree level
group relative policy optimization is equivalent to that of step-level direct
preference learning. Experiments across 11 datasets and 3 types of QA tasks
demonstrate the superiority of the proposed tree-based RL over the chain-based
RL method.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning for agentic systems, proposing a tree-based optimization method to improve multi-turn reasoning and planning. The use of tree search for trajectory sampling and step-wise process supervision aligns closely with the query's focus on state space reasoning and planning. Additionally, the theoretical analysis and experimental validation provide valuable insights into optimizing RL agents using structured reasoning frameworks.

**Key Connections to Your Query:**
- Tree search for trajectory sampling aligns with state space reasoning and planning.
- Step-wise process supervision enhances verifiability and prediction of action outcomes.

**Potential Value:**

The researcher could leverage the tree-based RL approach to design or refine world models for verifiable agentic systems, improving reasoning, planning, and outcome prediction capabilities.

---

## Paper 138: No Prompt Left Behind: Exploiting Zero-Variance Prompts in LLM
  Reinforcement Learning via Entropy-Guided Advantage Shaping

**Relevance Score:** 9/10

**Paper ID:** 2509.21880

**Authors:** Thanh-Long V. Le, Myeongho Jeon, Kim Vu, Viet Lai, Eunho Yang

**Institutions:** KAIST AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21880)
- [arXiv](https://arxiv.org/abs/2509.21880)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) is a powerful framework
for improving the reasoning abilities of Large Language Models (LLMs). However,
current methods such as GRPO rely only on problems where the model responses to
the same input differ in correctness, while ignoring those where all responses
receive the same reward - so-called zero-variance prompts. In this work, we
argue that such prompts are not useless but can, in fact, provide meaningful
feedback for policy optimization. To this end, we introduce RL with
Zero-Variance Prompts (RL-ZVP), a novel algorithm that extract learning signals
from zero-variance prompts. RL-ZVP directly rewards correctness and penalizes
errors even without contrasting responses, modulating feedback with token-level
characteristics to preserve informative, nuanced signals. Across six math
reasoning benchmarks, RL-ZVP achieves significant improvements of up to 8.61
points in accuracy and 7.77 points in pass rate over GRPO, while consistently
outperforming other baselines that filter out zero-variance prompts. These
results highlight the untapped potential of learning from zero-variance prompts
in RLVR.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces RL-ZVP, a novel reinforcement learning algorithm that leverages zero-variance prompts to improve reasoning abilities in large language models. The focus on reinforcement learning with verifiable rewards (RLVR) directly aligns with the query's emphasis on model-based RL agents that use world models to verify and predict action outcomes. The paper's approach to extracting nuanced feedback from zero-variance prompts and modulating token-level characteristics is highly relevant for designing agentic systems capable of state space reasoning and planning. Additionally, the demonstrated improvements in reasoning benchmarks highlight the practical value of the methods.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Improved reasoning through nuanced feedback mechanisms
- Token-level modulation for accurate predictions

**Potential Value:**

The researcher can learn about RL-ZVP's techniques for extracting learning signals, leveraging zero-variance prompts, and improving reasoning accuracy, which are directly applicable to designing verifiable agentic systems with world models.

---

## Paper 139: WoW: Towards a World omniscient World model Through Embodied Interaction

**Relevance Score:** 9/10

**Paper ID:** 2509.22642

**Authors:** Xiaowei Chi, Peidong Jia, Chun-Kai Fan, Xiaozhu Ju, Weishi Mi (and 31 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.22642)
- [arXiv](https://arxiv.org/abs/2509.22642)
- [GitHub](https://github.com/wow-world-model/wow-world-model) (⭐ 130 stars)

**Abstract:**

Humans develop an understanding of intuitive physics through active
interaction with the world. This approach is in stark contrast to current video
models, such as Sora, which rely on passive observation and therefore struggle
with grasping physical causality. This observation leads to our central
hypothesis: authentic physical intuition of the world model must be grounded in
extensive, causally rich interactions with the real world. To test this
hypothesis, we present WoW, a 14-billion-parameter generative world model
trained on 2 million robot interaction trajectories. Our findings reveal that
the model's understanding of physics is a probabilistic distribution of
plausible outcomes, leading to stochastic instabilities and physical
hallucinations. Furthermore, we demonstrate that this emergent capability can
be actively constrained toward physical realism by SOPHIA, where
vision-language model agents evaluate the DiT-generated output and guide its
refinement by iteratively evolving the language instructions. In addition, a
co-trained Inverse Dynamics Model translates these refined plans into
executable robotic actions, thus closing the imagination-to-action loop. We
establish WoWBench, a new benchmark focused on physical consistency and causal
reasoning in video, where WoW achieves state-of-the-art performance in both
human and autonomous evaluation, demonstrating strong ability in physical
causality, collision dynamics, and object permanence. Our work provides
systematic evidence that large-scale, real-world interaction is a cornerstone
for developing physical intuition in AI. Models, data, and benchmarks will be
open-sourced.

### 🎯 Relevance Analysis

**Reasoning:**

The WoW paper directly addresses the development of world models grounded in causally rich interactions with the real world, which is central to the user's query. It introduces a generative world model trained on robot interaction trajectories and explores physical causality, collision dynamics, and object permanence. The integration of SOPHIA for iterative refinement and the Inverse Dynamics Model for translating plans into actions aligns closely with state space reasoning and planning in agentic systems. The WoWBench benchmark further provides a framework for evaluating physical consistency and causal reasoning, which could be highly relevant for verifying action outcomes.

**Key Connections to Your Query:**
- World model grounded in real-world interactions
- Focus on physical causality and object permanence
- Iterative refinement using vision-language model agents
- Benchmark for evaluating physical consistency and causal reasoning

**Potential Value:**

The researcher can leverage the WoW model's approach to grounding physical intuition in real-world interactions and its iterative refinement process for improving state space reasoning and planning. The WoWBench benchmark could serve as a valuable tool for evaluating the effectiveness of verification mechanisms in agentic systems.

---

## Paper 140: D-Artemis: A Deliberative Cognitive Framework for Mobile GUI
  Multi-Agents

**Relevance Score:** 9/10

**Paper ID:** 2509.21799

**Authors:** Hongze Mi, Yibo Feng, Wenjie Lu, Yuqi Wang, Jinyuan Li (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21799)
- [arXiv](https://arxiv.org/abs/2509.21799)

**Abstract:**

Graphical User Interface (GUI) agents aim to automate a wide spectrum of
human tasks by emulating user interaction. Despite rapid advancements, current
approaches are hindered by several critical challenges: data bottleneck in
end-to-end training, high cost of delayed error detection, and risk of
contradictory guidance. Inspired by the human cognitive loop of Thinking,
Alignment, and Reflection, we present D-Artemis -- a novel deliberative
framework in this paper. D-Artemis leverages a fine-grained, app-specific tip
retrieval mechanism to inform its decision-making process. It also employs a
proactive Pre-execution Alignment stage, where Thought-Action Consistency (TAC)
Check module and Action Correction Agent (ACA) work in concert to mitigate the
risk of execution failures. A post-execution Status Reflection Agent (SRA)
completes the cognitive loop, enabling strategic learning from experience.
Crucially, D-Artemis enhances the capabilities of general-purpose Multimodal
large language models (MLLMs) for GUI tasks without the need for training on
complex trajectory datasets, demonstrating strong generalization. D-Artemis
establishes new state-of-the-art (SOTA) results across both major benchmarks,
achieving a 75.8% success rate on AndroidWorld and 96.8% on ScreenSpot-V2.
Extensive ablation studies further demonstrate the significant contribution of
each component to the framework.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces D-Artemis, a deliberative cognitive framework for GUI multi-agents, which aligns closely with the query's focus on verifiable agentic systems. The framework's cognitive loop of Thinking, Alignment, and Reflection, along with modules like Thought-Action Consistency Check and Action Correction Agent, directly addresses verification and prediction of action outcomes. The proactive alignment and post-execution reflection mechanisms are highly relevant for designing world models that enable state space reasoning and planning. Additionally, the framework's ability to generalize without extensive trajectory training aligns with the goals of scalable model-based reinforcement learning.

**Key Connections to Your Query:**
- Deliberative cognitive framework
- Verification and prediction mechanisms
- Generalization techniques for agentic systems

**Potential Value:**

The researcher can gain critical insights into designing verifiable agentic systems, leveraging cognitive loops for reasoning and planning, and enhancing generalization capabilities without extensive training.

---

## Paper 141: Local Success Does Not Compose: Benchmarking Large Language Models for
  Compositional Formal Verification

**Relevance Score:** 9/10

**Paper ID:** 2509.23061

**Authors:** Xu Xu, Xin Li, Xingwei Qu, Jie Fu, Binhang Yuan

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.23061)
- [arXiv](https://arxiv.org/abs/2509.23061)

**Abstract:**

We introduce DafnyCOMP, a benchmark for evaluating large language models
(LLMs) on compositional specification generation in Dafny. Unlike prior
benchmarks that focus on single-function tasks, DafnyCOMP targets programs
composed of multiple interacting functions with data dependencies, requiring
reasoning across component boundaries. The benchmark consists of 300
automatically synthesized multi-function programs. We evaluate several
state-of-the-art LLM families and find that, while they perform well on
single-function verification, their performance drops sharply on compositional
tasks. Analysis reveals systematic failures in cross-functional reasoning,
including fragile specifications, misalignment between implementations and
proofs, and unstable reasoning. DafnyCOMP thus provides a diagnostic tool for
measuring progress toward reliable, verifiable, and compositional code
generation with LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses compositional formal verification, which is highly relevant to the query's focus on verifiable agentic systems. DafnyCOMP evaluates LLMs on reasoning across component boundaries and generating reliable specifications, which aligns with the need for state space reasoning and planning in world models. The systematic failures identified in cross-functional reasoning could provide valuable insights for improving verification and prediction in model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Compositional formal verification
- Cross-functional reasoning
- Reliable specification generation

**Potential Value:**

The researcher could leverage the benchmark and insights from DafnyCOMP to enhance verification mechanisms in world models, particularly for multi-component agentic systems requiring robust state space reasoning and planning.

---

## Paper 142: Scalable Multi-Task Reinforcement Learning for Generalizable Spatial
  Intelligence in Visuomotor Agents

**Relevance Score:** 9/10

**Paper ID:** 2507.23698

**Authors:** Shaofei Cai, Zhancun Mu, Haiwen Xia, Bowei Zhang, Anji Liu (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2507.23698)
- [arXiv](https://arxiv.org/abs/2507.23698)
- [GitHub](https://github.com/CraftJarvis/ROCKET-3) (⭐ 13 stars)

**Abstract:**

While Reinforcement Learning (RL) has achieved remarkable success in language
modeling, its triumph hasn't yet fully translated to visuomotor agents. A
primary challenge in RL models is their tendency to overfit specific tasks or
environments, thereby hindering the acquisition of generalizable behaviors
across diverse settings. This paper provides a preliminary answer to this
challenge by demonstrating that RL-finetuned visuomotor agents in Minecraft can
achieve zero-shot generalization to unseen worlds. Specifically, we explore
RL's potential to enhance generalizable spatial reasoning and interaction
capabilities in 3D worlds. To address challenges in multi-task RL
representation, we analyze and establish cross-view goal specification as a
unified multi-task goal space for visuomotor policies. Furthermore, to overcome
the significant bottleneck of manual task design, we propose automated task
synthesis within the highly customizable Minecraft environment for large-scale
multi-task RL training, and we construct an efficient distributed RL framework
to support this. Experimental results show RL significantly boosts interaction
success rates by 4times and enables zero-shot generalization of spatial
reasoning across diverse environments, including real-world settings. Our
findings underscore the immense potential of RL training in 3D simulated
environments, especially those amenable to large-scale task generation, for
significantly advancing visuomotor agents' spatial reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses scalable multi-task reinforcement learning for generalizable spatial intelligence in visuomotor agents. It explores RL's potential for spatial reasoning and interaction capabilities, which aligns closely with the user's interest in model-based RL agents using world models for planning and verifying action outcomes. The use of automated task synthesis and distributed RL frameworks could be particularly valuable for developing robust and generalizable world models.

**Key Connections to Your Query:**
- Multi-task RL for spatial reasoning and planning
- Automated task synthesis for large-scale training
- Zero-shot generalization to unseen environments

**Potential Value:**

The researcher can learn how multi-task RL frameworks and automated task generation can enhance spatial reasoning and planning capabilities in agentic systems, as well as methods for achieving generalization across diverse environments.

---

## Paper 143: Flow Equivariant Recurrent Neural Networks

**Relevance Score:** 9/10

**Paper ID:** 2507.14793

**Authors:** T. Anderson Keller

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2507.14793)
- [arXiv](https://arxiv.org/abs/2507.14793)

**Abstract:**

Data arrives at our senses as a continuous stream, smoothly transforming from
one instant to the next. These smooth transformations can be viewed as
continuous symmetries of the environment that we inhabit, defining equivalence
relations between stimuli over time. In machine learning, neural network
architectures that respect symmetries of their data are called equivariant and
have provable benefits in terms of generalization ability and sample
efficiency. To date, however, equivariance has been considered only for static
transformations and feed-forward networks, limiting its applicability to
sequence models, such as recurrent neural networks (RNNs), and corresponding
time-parameterized sequence transformations. In this work, we extend
equivariant network theory to this regime of `flows' -- one-parameter Lie
subgroups capturing natural transformations over time, such as visual motion.
We begin by showing that standard RNNs are generally not flow equivariant:
their hidden states fail to transform in a geometrically structured manner for
moving stimuli. We then show how flow equivariance can be introduced, and
demonstrate that these models significantly outperform their non-equivariant
counterparts in terms of training speed, length generalization, and velocity
generalization, on both next step prediction and sequence classification. We
present this work as a first step towards building sequence models that respect
the time-parameterized symmetries which govern the world around us.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Flow Equivariant Recurrent Neural Networks (FERNNs), which extend equivariant network theory to time-parameterized sequence transformations. The focus on continuous symmetries and structured transformations over time aligns closely with the query's emphasis on world models for reasoning and planning in dynamic environments. The paper discusses how flow equivariance improves generalization and efficiency, which are critical for model-based reinforcement learning agents. The methodology of incorporating equivariance into sequence models could directly inform the development of verifiable agentic systems capable of predicting action outcomes.

**Key Connections to Your Query:**
- Equivariance in sequence models
- Continuous symmetries for dynamic reasoning
- Improved generalization and efficiency for time-based transformations

**Potential Value:**

The researcher can leverage the concepts and methods from this paper to design world models that respect time-parameterized symmetries, enhancing reasoning and planning capabilities in agentic systems.

---

## Paper 144: InstructVLA: Vision-Language-Action Instruction Tuning from
  Understanding to Manipulation

**Relevance Score:** 9/10

**Paper ID:** 2507.17520

**Authors:** Shuai Yang, Hao Li, Yilun Chen, Bin Wang, Yang Tian (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2507.17520)
- [arXiv](https://arxiv.org/abs/2507.17520)
- [GitHub](https://github.com/InternRobotics/InstructVLA) (⭐ 90 stars)

**Abstract:**

To operate effectively in the real world, robots must integrate multimodal
reasoning with precise action generation. However, existing
vision-language-action (VLA) models often sacrifice one for the other, narrow
their abilities to task-specific manipulation data, and suffer catastrophic
forgetting of pre-trained vision-language capabilities. To bridge this gap, we
introduce InstructVLA, an end-to-end VLA model that preserves the flexible
reasoning of large vision-language models (VLMs) while delivering leading
manipulation performance. InstructVLA introduces a novel training paradigm,
Vision-Language-Action Instruction Tuning (VLA-IT), which employs multimodal
training with mixture-of-experts adaptation to jointly optimize textual
reasoning and action generation on both standard VLM corpora and a curated
650K-sample VLA-IT dataset. On in-domain SimplerEnv tasks, InstructVLA achieves
30.5% improvement over SpatialVLA. To evaluate generalization, we introduce
SimplerEnv-Instruct, an 80-task benchmark requiring closed-loop control and
high-level instruction understanding, where it outperforms a fine-tuned OpenVLA
by 92% and an action expert aided by GPT-4o by 29%. Additionally, InstructVLA
surpasses baseline VLMs on multimodal tasks and exhibits inference-time scaling
by leveraging textual reasoning to boost manipulation performance in both
simulated and real-world settings. These results demonstrate InstructVLA's
potential for bridging intuitive and steerable human-robot interaction with
efficient policy learning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses multimodal reasoning and action generation, which aligns with the user's query on verifiable agentic systems with state space reasoning and planning. The proposed InstructVLA model integrates vision, language, and action capabilities, and its novel Vision-Language-Action Instruction Tuning (VLA-IT) paradigm could be adapted for model-based reinforcement learning agents. The focus on closed-loop control and high-level instruction understanding is particularly relevant for verifying and predicting action outcomes in agentic systems.

**Key Connections to Your Query:**
- Multimodal reasoning and action generation
- Closed-loop control and high-level instruction understanding
- Novel training paradigm for integrating reasoning and planning

**Potential Value:**

The researcher could leverage the VLA-IT paradigm and benchmarks for developing and evaluating world models in agentic systems. The paper provides direct insights into integrating reasoning, planning, and action generation.

---

## Paper 145: RoboMemory: A Brain-inspired Multi-memory Agentic Framework for Lifelong
  Learning in Physical Embodied Systems

**Relevance Score:** 9/10

**Paper ID:** 2508.01415

**Authors:** Mingcong Lei, Honghao Cai, Zezhou Cui, Liangchen Tan, Junkun Hong (and 9 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.01415)
- [arXiv](https://arxiv.org/abs/2508.01415)

**Abstract:**

We present RoboMemory, a brain-inspired multi-memory framework for lifelong
learning in physical embodied systems, addressing critical challenges in
real-world environments: continuous learning, multi-module memory latency, task
correlation capture, and infinite-loop mitigation in closed-loop planning.
Grounded in cognitive neuroscience, it integrates four core modules: the
Information Preprocessor (thalamus-like), the Lifelong Embodied Memory System
(hippocampus-like), the Closed-Loop Planning Module (prefrontal lobe-like), and
the Low-Level Executer (cerebellum-like) to enable long-term planning and
cumulative learning. The Lifelong Embodied Memory System, central to the
framework, alleviates inference speed issues in complex memory frameworks via
parallelized updates/retrieval across Spatial, Temporal, Episodic, and Semantic
submodules. It incorporates a dynamic Knowledge Graph (KG) and consistent
architectural design to enhance memory consistency and scalability. Evaluations
on EmbodiedBench show RoboMemory outperforms the open-source baseline
(Qwen2.5-VL-72B-Ins) by 25% in average success rate and surpasses the
closed-source State-of-the-Art (SOTA) (Claude3.5-Sonnet) by 5%, establishing
new SOTA. Ablation studies validate key components (critic, spatial memory,
long-term memory), while real-world deployment confirms its lifelong learning
capability with significantly improved success rates across repeated tasks.
RoboMemory alleviates high latency challenges with scalability, serving as a
foundational reference for integrating multi-modal memory systems in physical
robots.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic systems with lifelong learning capabilities, memory frameworks, and closed-loop planning. The multi-memory framework, inspired by cognitive neuroscience, aligns closely with the query's focus on world models for verifiable agentic systems. The integration of a dynamic Knowledge Graph and modules for spatial, temporal, episodic, and semantic memory provides robust mechanisms for state space reasoning and planning. Additionally, the framework's ability to mitigate infinite loops in planning and enhance memory scalability is directly applicable to verifying and predicting action outcomes in model-based reinforcement learning.

**Key Connections to Your Query:**
- Brain-inspired multi-memory framework
- Dynamic Knowledge Graph for state reasoning
- Closed-loop planning for action verification

**Potential Value:**

The researcher can gain insights into designing memory systems for agentic systems, leveraging dynamic knowledge graphs, and implementing mechanisms for scalable and verifiable planning.

---

## Paper 146: Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data
  Synthesis and Self-Correction

**Relevance Score:** 9/10

**Paper ID:** 2508.03613

**Authors:** Yong Lin, Shange Tang, Bohan Lyu, Ziran Yang, Jui-Hui Chung (and 15 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.03613)
- [arXiv](https://arxiv.org/abs/2508.03613)
- [GitHub](https://github.com/Goedel-LM/Goedel-Prover-V2) (⭐ 141 stars)

**Abstract:**

We introduce Goedel-Prover-V2, a series of open-source language models that
set a new state-of-the-art in automated theorem proving. Built on the standard
expert iteration and reinforcement learning pipeline, our approach incorporates
three key innovations: (1) Scaffolded data synthesis: We generate synthetic
tasks of increasing difficulty to train the model to master increasingly
complex theorems; (2) Verifier-guided self-correction: We enable the model to
iteratively revise its proofs by leveraging feedback from the Lean compiler;
(3) Model averaging: We merge model checkpoints to mitigate the decrease in
model output diversity in later stages of training. Our small model,
Goedel-Prover-V2-8B, reaches 84.6% pass@32 on MiniF2F and outperforms
DeepSeek-Prover-V2-671B under the same metric, despite being 80X smaller. Our
flagship model, Goedel-Prover-V2-32B, achieves 88.1% on MiniF2F at pass@32 in
standard mode and 90.4% in self-correction mode, outperforming prior SOTA by a
large margin. Additionally, our flagship model solves 86 problems on
PutnamBench at pass@184, securing the first place among open-source models on
the leaderboard, surpassing DeepSeek-Prover-V2-671B's record of solving 47
problems by pass@1024 with a significantly smaller model size and compute
budget. At the time of its release (July-August 2025), Goedel-Prover-V2
achieves the strongest overall performance among all open-source theorem
provers. It also ranks among the top-performing models--including closed-source
systems with publicly reported performance--under a constrained test-time
compute budget. Our models, code, and data are released at
https://github.com/Goedel-LM/Goedel-Prover-V2.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses formal reasoning and verification, which are critical components of verifiable agentic systems. The innovations in scaffolded data synthesis, verifier-guided self-correction, and model averaging could be adapted to enhance the verification and planning capabilities of world models. The focus on iterative revision and feedback mechanisms aligns closely with the query's emphasis on verifying and predicting action outcomes. Additionally, the use of reinforcement learning in theorem proving provides a strong methodological connection to model-based reinforcement learning agents.

**Key Connections to Your Query:**
- Verifier-guided self-correction for iterative refinement
- Scaffolded data synthesis for progressive learning
- Reinforcement learning for formal reasoning

**Potential Value:**

The researcher can leverage the techniques from this paper to design world models with robust verification and planning capabilities, incorporating iterative refinement and feedback mechanisms to enhance prediction accuracy.

---

## Paper 147: Agent Lightning: Train ANY AI Agents with Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2508.03680

**Authors:** Xufang Luo, Yuge Zhang, Zhiyuan He, Zilong Wang, Siyun Zhao (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.03680)
- [arXiv](https://arxiv.org/abs/2508.03680)
- [GitHub](https://github.com/microsoft/agent-lightning) (⭐ 10170 stars)

**Abstract:**

We present Agent Lightning, a flexible and extensible framework that enables
Reinforcement Learning (RL)-based training of Large Language Models (LLMs) for
any AI agent. Unlike existing methods that tightly couple RL training with
agent or rely on sequence concatenation with masking, Agent Lightning achieves
complete decoupling between agent execution and training, allowing seamless
integration with existing agents developed via diverse ways (e.g., using
frameworks like LangChain, OpenAI Agents SDK, AutoGen, and building from
scratch) with almost ZERO code modifications. By formulating agent execution as
Markov decision process, we define an unified data interface and propose a
hierarchical RL algorithm, LightningRL, which contains a credit assignment
module, allowing us to decompose trajectories generated by ANY agents into
training transition. This enables RL to handle complex interaction logic, such
as multi-agent scenarios and dynamic workflows. For the system design, we
introduce a Training-Agent Disaggregation architecture, and brings agent
observability frameworks into agent runtime, providing a standardized agent
finetuning interface. Experiments across text-to-SQL, retrieval-augmented
generation, and math tool-use tasks demonstrate stable, continuous
improvements, showcasing the framework's potential for real-world agent
training and deployment.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the training of AI agents using reinforcement learning, with a focus on decoupling agent execution from training and enabling hierarchical RL. The proposed framework, Agent Lightning, and the hierarchical RL algorithm, LightningRL, are highly relevant to the query, as they provide methods for training agents capable of reasoning and planning in complex environments. The paper's focus on Markov decision processes and credit assignment aligns closely with the use of world models for predicting and verifying action outcomes.

**Key Connections to Your Query:**
- Hierarchical RL for complex reasoning and planning
- Markov decision process formulation for agent execution
- Credit assignment module for trajectory decomposition

**Potential Value:**

The researcher could adapt the hierarchical RL methods and system design principles to develop verifiable agentic systems with state space reasoning and planning capabilities. The paper offers critical insights into training agents for complex tasks.

---

## Paper 148: SEAgent: Self-Evolving Computer Use Agent with Autonomous Learning from
  Experience

**Relevance Score:** 9/10

**Paper ID:** 2508.04700

**Authors:** Zeyi Sun, Ziyu Liu, Yuhang Zang, Yuhang Cao, Xiaoyi Dong (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.04700)
- [arXiv](https://arxiv.org/abs/2508.04700)
- [GitHub](https://github.com/SunzeY/SEAgent) (⭐ 216 stars)

**Abstract:**

Repurposing large vision-language models (LVLMs) as computer use agents
(CUAs) has led to substantial breakthroughs, primarily driven by human-labeled
data. However, these models often struggle with novel and specialized software,
particularly in scenarios lacking human annotations. To address this challenge,
we propose SEAgent, an agentic self-evolving framework enabling CUAs to
autonomously evolve through interactions with unfamiliar software.
Specifically, SEAgent empowers computer-use agents to autonomously master novel
software environments via experiential learning, where agents explore new
software, learn through iterative trial-and-error, and progressively tackle
auto-generated tasks organized from simple to complex. To achieve this goal, we
design a World State Model for step-wise trajectory assessment, along with a
Curriculum Generator that generates increasingly diverse and challenging tasks.
The agent's policy is updated through experiential learning, comprised of
adversarial imitation of failure actions and Group Relative Policy Optimization
(GRPO) on successful ones. Furthermore, we introduce a specialist-to-generalist
training strategy that integrates individual experiential insights from
specialist agents, facilitating the development of a stronger generalist CUA
capable of continuous autonomous evolution. This unified agent ultimately
achieves performance surpassing ensembles of individual specialist agents on
their specialized software. We validate the effectiveness of SEAgent across
five novel software environments within OS-World. Our approach achieves a
significant improvement of 23.2% in success rate, from 11.3% to 34.5%, over a
competitive open-source CUA, i.e., UI-TARS.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces SEAgent, a self-evolving framework that uses a World State Model for trajectory assessment and experiential learning to master novel environments. The explicit use of a World State Model and curriculum generation for progressively challenging tasks directly aligns with the query's focus on world models for state space reasoning and planning. The specialist-to-generalist training strategy and autonomous evolution mechanisms offer critical insights into designing verifiable and adaptive agentic systems capable of reasoning and planning in dynamic environments.

**Key Connections to Your Query:**
- World State Model for trajectory assessment
- Curriculum generation for progressive learning
- Experiential learning for autonomous evolution

**Potential Value:**

The researcher can gain valuable insights into designing adaptive world models, leveraging experiential learning, and implementing state space reasoning frameworks for verifiable agentic systems.

---

## Paper 149: IFDECORATOR: Wrapping Instruction Following Reinforcement Learning with
  Verifiable Rewards

**Relevance Score:** 9/10

**Paper ID:** 2508.04632

**Authors:** Xu Guo, Tianyi Liang, Tong Jian, Xiaogui Yang, Ling-I Wu (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.04632)
- [arXiv](https://arxiv.org/abs/2508.04632)
- [GitHub](https://github.com/guox18/IFDecorator) (⭐ 6 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) improves instruction
following capabilities of large language models (LLMs), but suffers from
training inefficiency due to inadequate difficulty assessment. Moreover, RLVR
is prone to over-optimization, where LLMs exploit verification shortcuts
without aligning to the actual intent of user instructions. We introduce
Instruction Following Decorator (IFDecorator}, a framework that wraps RLVR
training into a robust and sample-efficient pipeline. It consists of three
components: (1) a cooperative-adversarial data flywheel that co-evolves
instructions and hybrid verifications, generating progressively more
challenging instruction-verification pairs; (2) IntentCheck, a bypass module
enforcing intent alignment; and (3) trip wires, a diagnostic mechanism that
detects reward hacking via trap instructions, which trigger and capture
shortcut exploitation behaviors. Our Qwen2.5-32B-Instruct-IFDecorator achieves
87.43% accuracy on IFEval, outperforming larger proprietary models such as
GPT-4o. Additionally, we demonstrate substantial improvements on FollowBench
while preserving general capabilities. Our trip wires show significant
reductions in reward hacking rates. We will release models, code, and data for
future research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reinforcement learning with verifiable rewards (RLVR), which aligns closely with the query's focus on verifiable agentic systems and predictive modeling of action outcomes. The IFDecorator framework introduces methods for improving instruction-following capabilities, intent alignment, and detecting reward hacking, all of which are highly relevant to designing robust, verifiable agentic systems. The cooperative-adversarial data flywheel and diagnostic mechanisms for reward hacking provide novel approaches to enhance model-based reinforcement learning agents. The emphasis on intent alignment and verification is critical for ensuring reliable predictions and planning in agentic systems.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Intent alignment and verification
- Diagnostic mechanisms for reward hacking

**Potential Value:**

The researcher can gain critical insights into designing robust agentic systems, improving verification processes, and ensuring alignment between model predictions and user intent. The methods presented could directly inform the development of world models for predictive and verifiable reasoning.

---

## Paper 150: A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm
  Bridging Foundation Models and Lifelong Agentic Systems

**Relevance Score:** 9/10

**Paper ID:** 2508.07407

**Authors:** Jinyuan Fang, Yanwen Peng, Xi Zhang, Yingxu Wang, Xinhao Yi (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.07407)
- [arXiv](https://arxiv.org/abs/2508.07407)
- [GitHub](https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents) (⭐ 1631 stars)

**Abstract:**

Recent advances in large language models have sparked growing interest in AI
agents capable of solving complex, real-world tasks. However, most existing
agent systems rely on manually crafted configurations that remain static after
deployment, limiting their ability to adapt to dynamic and evolving
environments. To this end, recent research has explored agent evolution
techniques that aim to automatically enhance agent systems based on interaction
data and environmental feedback. This emerging direction lays the foundation
for self-evolving AI agents, which bridge the static capabilities of foundation
models with the continuous adaptability required by lifelong agentic systems.
In this survey, we provide a comprehensive review of existing techniques for
self-evolving agentic systems. Specifically, we first introduce a unified
conceptual framework that abstracts the feedback loop underlying the design of
self-evolving agentic systems. The framework highlights four key components:
System Inputs, Agent System, Environment, and Optimisers, serving as a
foundation for understanding and comparing different strategies. Based on this
framework, we systematically review a wide range of self-evolving techniques
that target different components of the agent system. We also investigate
domain-specific evolution strategies developed for specialised fields such as
biomedicine, programming, and finance, where optimisation objectives are
tightly coupled with domain constraints. In addition, we provide a dedicated
discussion on the evaluation, safety, and ethical considerations for
self-evolving agentic systems, which are critical to ensuring their
effectiveness and reliability. This survey aims to provide researchers and
practitioners with a systematic understanding of self-evolving AI agents,
laying the foundation for the development of more adaptive, autonomous, and
lifelong agentic systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it surveys techniques for self-evolving AI agents, which align closely with the query's focus on agentic systems capable of reasoning and planning in dynamic environments. The unified conceptual framework for self-evolving agents provides a structured approach to understanding feedback loops and optimization strategies, which are critical for designing world models that verify and predict action outcomes. Additionally, the review of domain-specific evolution strategies offers insights into adapting agentic systems for specialized tasks.

**Key Connections to Your Query:**
- Unified framework for self-evolving agentic systems
- Focus on dynamic adaptability and optimization strategies
- Domain-specific evolution strategies

**Potential Value:**

The researcher can gain a comprehensive understanding of self-evolving techniques, feedback loops, and optimization strategies, which are essential for developing verifiable agentic systems with world models. The paper's insights into domain-specific strategies could also inspire tailored approaches for specific applications.

---

## Paper 151: Seeing, Listening, Remembering, and Reasoning: A Multimodal Agent with
  Long-Term Memory

**Relevance Score:** 9/10

**Paper ID:** 2508.09736

**Authors:** Lin Long, Yichen He, Wentao Ye, Yiyuan Pan, Yuan Lin (and 3 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.09736)
- [arXiv](https://arxiv.org/abs/2508.09736)
- [GitHub](https://github.com/ByteDance-Seed/m3-agent) (⭐ 1191 stars)

**Abstract:**

We introduce M3-Agent, a novel multimodal agent framework equipped with
long-term memory. Like humans, M3-Agent can process real-time visual and
auditory inputs to build and update its long-term memory. Beyond episodic
memory, it also develops semantic memory, enabling it to accumulate world
knowledge over time. Its memory is organized in an entity-centric, multimodal
format, allowing deeper and more consistent understanding of the environment.
Given an instruction, M3-Agent autonomously performs multi-turn, iterative
reasoning and retrieves relevant information from memory to accomplish the
task. To evaluate memory effectiveness and memory-based reasoning in multimodal
agents, we develop M3-Bench, a new long-video question answering benchmark.
M3-Bench comprises 100 newly recorded real-world videos captured from a robot's
perspective (M3-Bench-robot) and 929 web-sourced videos across diverse
scenarios (M3-Bench-web). We annotate question-answer pairs designed to test
key capabilities essential for agent applications, such as human understanding,
general knowledge extraction, and cross-modal reasoning. Experimental results
show that M3-Agent, trained via reinforcement learning, outperforms the
strongest baseline, a prompting agent using Gemini-1.5-pro and GPT-4o,
achieving 6.7%, 7.7%, and 5.3% higher accuracy on M3-Bench-robot, M3-Bench-web
and VideoMME-long, respectively. Our work advances the multimodal agents toward
more human-like long-term memory and provides insights into their practical
design. Model, code and data are available at
https://github.com/bytedance-seed/m3-agent

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces M3-Agent, a multimodal agent framework equipped with long-term memory for reasoning and task execution. It directly addresses key aspects of the query, such as reasoning, planning, and predictive action outcomes in agentic systems. The framework's entity-centric memory organization and multimodal reasoning capabilities align closely with the concept of state space reasoning. Additionally, the use of reinforcement learning for training the agent is highly relevant to model-based reinforcement learning. The evaluation benchmark, M3-Bench, provides insights into assessing memory and reasoning capabilities, which could be critical for verifying agentic systems.

**Key Connections to Your Query:**
- Multimodal reasoning and long-term memory
- Entity-centric memory organization
- Reinforcement learning for agent training

**Potential Value:**

The researcher can gain insights into memory-based reasoning, multimodal integration, and evaluation methodologies for agentic systems, which are directly applicable to the query topic.

---

## Paper 152: AWorld: Dynamic Multi-Agent System with Stable Maneuvering for Robust
  GAIA Problem Solving

**Relevance Score:** 9/10

**Paper ID:** 2508.09889

**Authors:** Zhitian Xie, Qintong Wu, Chengyue Yu, Chenyi Zhuang, Jinjie Gu

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.09889)
- [arXiv](https://arxiv.org/abs/2508.09889)
- [GitHub](https://github.com/inclusionAI/AWorld) (⭐ 1091 stars)

**Abstract:**

The rapid advancement of large language models (LLMs) has empowered
intelligent agents to leverage diverse external tools for solving complex
real-world problems. However, as agents increasingly depend on multiple tools,
they encounter new challenges: extended contexts from disparate sources and
noisy or irrelevant tool outputs can undermine system reliability and accuracy.
These challenges underscore the necessity for enhanced stability in agent-based
systems. To address this, we introduce dynamic supervision and maneuvering
mechanisms, constructing a robust and dynamic Multi-Agent System (MAS)
architecture within the AWorld framework. In our approach, the Execution Agent
invokes the Guard Agent at critical steps to verify and correct the reasoning
process, effectively reducing errors arising from noise and bolstering
problem-solving robustness. Extensive experiments on the GAIA test dataset
reveal that our dynamic maneuvering mechanism significantly improves both the
effectiveness and stability of solutions, outperforming single-agent system
(SAS) and standard tool-augmented systems. As a result, our dynamic MAS system
achieved first place among open-source projects on the prestigious GAIA
leaderboard. These findings highlight the practical value of collaborative
agent roles in developing more reliable and trustworthy intelligent systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a dynamic multi-agent system (MAS) architecture that incorporates verification and correction mechanisms via a Guard Agent. The focus on enhancing stability and reliability in agent-based systems aligns closely with the query's emphasis on verifiable agentic systems. The dynamic supervision and maneuvering mechanisms directly address challenges in reasoning and planning, making this paper a valuable resource for understanding how collaborative agent roles can improve system robustness. The use of the GAIA test dataset and the paper's emphasis on tool-augmented systems provide practical insights into designing trustworthy intelligent systems.

**Key Connections to Your Query:**
- Dynamic multi-agent systems for reasoning and planning
- Verification mechanisms to enhance system reliability

**Potential Value:**

The researcher can gain critical insights into designing robust agentic systems with verification mechanisms, as well as practical strategies for improving reasoning and planning in multi-agent architectures.

---

## Paper 153: Pass@k Training for Adaptively Balancing Exploration and Exploitation of
  Large Reasoning Models

**Relevance Score:** 9/10

**Paper ID:** 2508.10751

**Authors:** Zhipeng Chen, Xiaobo Qin, Youbin Wu, Yue Ling, Qinghao Ye (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.10751)
- [arXiv](https://arxiv.org/abs/2508.10751)
- [GitHub](https://github.com/RUCAIBox/Passk_Training) (⭐ 110 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR), which typically adopts
Pass@1 as the reward, has faced the issues in balancing exploration and
exploitation, causing policies to prefer conservative actions, converging to a
local optimum. Identifying an appropriate reward metric is therefore crucial.
Regarding the prior work, although Pass@k has been used in evaluation, its
connection to LLM exploration ability in RLVR remains largely overlooked. To
investigate this, we first use Pass@k as the reward to train the policy model
(i.e., Pass@k Training), and observe the improvement on its
exploration ability. Next, we derive an analytical solution for the advantage
of Pass@k Training, leading to an efficient and effective process. Building on
this, our analysis reveals that exploration and exploitation are not inherently
conflicting objectives, while they can mutually enhance each other. Moreover,
Pass@k Training with analytical derivation essentially involves directly
designing the advantage function. Inspired by this, we preliminarily explore
the advantage design for RLVR, showing promising results and highlighting a
potential future direction.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reinforcement learning with verifiable rewards (RLVR) and explores balancing exploration and exploitation in reasoning models. The use of Pass@k as a reward metric and the analytical derivation of advantage functions align closely with the query's focus on verifying and predicting action outcomes in model-based reinforcement learning agents. Additionally, the insights into exploration and exploitation dynamics provide conceptual frameworks that could be adapted for designing verifiable agentic systems.

**Key Connections to Your Query:**
- Pass@k reward metric for RLVR
- Exploration vs. exploitation dynamics
- Advantage function design

**Potential Value:**

The researcher can gain critical insights into reward design, exploration-exploitation balance, and analytical methods for reasoning models, which are directly applicable to developing verifiable agentic systems using world models.

---

## Paper 154: SSRL: Self-Search Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2508.10874

**Authors:** Yuchen Fan, Kaiyan Zhang, Heng Zhou, Yuxin Zuo, Yanxu Chen (and 13 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.10874)
- [arXiv](https://arxiv.org/abs/2508.10874)
- [GitHub](https://github.com/TsinghuaC3I/SSRL) (⭐ 201 stars)

**Abstract:**

We investigate the potential of large language models (LLMs) to serve as
efficient simulators for agentic search tasks in reinforcement learning (RL),
thereby reducing dependence on costly interactions with external search
engines. To this end, we first quantify the intrinsic search capability of LLMs
via structured prompting and repeated sampling, which we term Self-Search. Our
results reveal that LLMs exhibit strong scaling behavior with respect to the
inference budget, achieving high pass@k on question-answering benchmarks,
including the challenging BrowseComp task. Building on these observations, we
introduce Self-Search RL (SSRL), which enhances LLMs' Self-Search capability
through format-based and rule-based rewards. SSRL enables models to iteratively
refine their knowledge utilization internally, without requiring access to
external tools. Empirical evaluations demonstrate that SSRL-trained policy
models provide a cost-effective and stable environment for search-driven RL
training, reducing reliance on external search engines and facilitating robust
sim-to-real transfer. We draw the following conclusions: 1) LLMs possess world
knowledge that can be effectively elicited to achieve high performance; 2) SSRL
demonstrates the potential of leveraging internal knowledge to reduce
hallucination; 3) SSRL-trained models integrate seamlessly with external search
engines without additional effort. Our findings highlight the potential of LLMs
to support more scalable RL agent training.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly investigates reinforcement learning agents leveraging internal world knowledge for search tasks. The concept of Self-Search RL aligns closely with the query's focus on model-based reinforcement learning agents using world models for reasoning and planning. The paper also explores how LLMs can refine their knowledge utilization internally, which is critical for verifying and predicting action outcomes in agentic systems. Additionally, the emphasis on reducing hallucination and facilitating sim-to-real transfer is directly applicable to building verifiable agentic systems.

**Key Connections to Your Query:**
- Model-based reinforcement learning
- Internal world knowledge for reasoning
- Verification and prediction of action outcomes

**Potential Value:**

The researcher can gain insights into leveraging internal world models for reasoning, planning, and verification, as well as methods to reduce hallucination and improve sim-to-real transfer in agentic systems.

---

## Paper 155: HeroBench: A Benchmark for Long-Horizon Planning and Structured
  Reasoning in Virtual Worlds

**Relevance Score:** 9/10

**Paper ID:** 2508.12782

**Authors:** Petr Anokhin, Roman Khalikov, Stefan Rebrikov, Viktor Volkov, Artyom Sorokin (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.12782)
- [arXiv](https://arxiv.org/abs/2508.12782)
- [GitHub](https://github.com/stefanrer/HeroBench) (⭐ 13 stars)

**Abstract:**

Large language models (LLMs) have shown remarkable capabilities in isolated
step-by-step reasoning tasks such as mathematics and programming, but their
proficiency in long-horizon planning, where solutions require extended,
structured sequences of interdependent actions, remains underexplored. Existing
benchmarks typically assess LLMs through abstract or low-dimensional
algorithmic tasks, failing to capture the complexity of realistic planning
environments. We introduce HeroBench, a novel benchmark designed specifically
to evaluate long-horizon planning and structured reasoning within complex
RPG-inspired virtual worlds. HeroBench provides a rigorously constructed
dataset of tasks covering a wide range of difficulties, a simulated environment
to execute and validate agent plans, and detailed analytical tools for
evaluating model performance. Tasks challenge models to formulate strategic
plans, efficiently gather resources, master necessary skills, craft equipment,
and defeat adversaries, reflecting practical scenarios' layered dependencies
and constraints. Our extensive evaluation of 25 state-of-the-art LLMs, spanning
both open-source and proprietary models, including the GPT-5 family, reveals
substantial performance disparities rarely observed in conventional reasoning
benchmarks. Detailed error analysis further uncovers specific weaknesses in
current models' abilities to generate robust high-level plans and reliably
execute structured actions. HeroBench thus not only significantly advances the
evaluation of LLM reasoning but also provides a flexible, scalable foundation
for future research into advanced, autonomous planning in virtual environments.

### 🎯 Relevance Analysis

**Reasoning:**

HeroBench focuses on long-horizon planning and structured reasoning within complex virtual worlds, which is highly relevant to the user's query. The benchmark evaluates agents' ability to plan and execute interdependent actions, directly addressing state space reasoning and planning in agentic systems. The detailed analysis of model performance and error patterns provides critical insights into challenges and opportunities for improving world models in reinforcement learning contexts.

**Key Connections to Your Query:**
- Focus on long-horizon planning directly aligns with the user's interest in state space reasoning.
- Evaluation of structured reasoning in virtual worlds provides a framework for assessing agentic systems.

**Potential Value:**

The researcher could leverage HeroBench's benchmarks and analytical tools to evaluate and improve world models for verifiable agentic systems, particularly in planning and reasoning tasks.

---

## Paper 156: Reinforcement Learning with Rubric Anchors

**Relevance Score:** 9/10

**Paper ID:** 2508.12790

**Authors:** Zenan Huang, Yihong Zhuang, Guoshan Lu, Zeyu Qin, Haokai Xu (and 16 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.12790)
- [arXiv](https://arxiv.org/abs/2508.12790)

**Abstract:**

Reinforcement Learning from Verifiable Rewards (RLVR) has emerged as a
powerful paradigm for enhancing Large Language Models (LLMs), exemplified by
the success of OpenAI's o-series. In RLVR, rewards are derived from verifiable
signals-such as passing unit tests in code generation or matching correct
answers in mathematical reasoning. While effective, this requirement largely
confines RLVR to domains with automatically checkable outcomes. To overcome
this, we extend the RLVR paradigm to open-ended tasks by integrating
rubric-based rewards, where carefully designed rubrics serve as structured,
model-interpretable criteria for automatic scoring of subjective outputs. We
construct, to our knowledge, the largest rubric reward system to date, with
over 10,000 rubrics from humans, LLMs, or a hybrid human-LLM collaboration.
Implementing rubric-based RL is challenging; we tackle these issues with a
clear framework and present an open-sourced Qwen-30B-A3B model with notable
gains: 1) With only 5K+ samples, our system improves by +5.2% on open-ended
benchmarks (especially humanities), outperforming a 671B DeepSeek-V3 model by
+2.4%, while preserving general and reasoning abilities. 2) Our method provides
fine-grained stylistic control, using rubrics as anchors to mitigate the
"AI-like" tone and produce more human-like, expressive responses. We share key
lessons in rubric construction, data selection, and training, and discuss
limitations and future releases.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it discusses reinforcement learning with rubric-based rewards, extending RLVR to open-ended tasks. It provides a framework for verifiable rewards, which aligns closely with the query's focus on model-based reinforcement learning agents that use world models to verify and predict action outcomes. The rubric-based approach offers structured criteria for evaluating subjective outputs, which could inspire methods for verifying agentic system actions and outcomes.

**Key Connections to Your Query:**
- Rubric-based rewards for verifiable outcomes
- Framework for reinforcement learning with structured criteria
- Insights into extending RLVR to open-ended tasks

**Potential Value:**

The researcher can leverage the rubric-based reward system to design verifiable world models for agentic systems, enabling structured evaluation and prediction of action outcomes. The paper also offers practical lessons in rubric construction and training methodologies.

---

## Paper 157: Embodied-R1: Reinforced Embodied Reasoning for General Robotic
  Manipulation

**Relevance Score:** 9/10

**Paper ID:** 2508.13998

**Authors:** Yifu Yuan, Haiqin Cui, Yaoting Huang, Yibin Chen, Fei Ni (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.13998)
- [arXiv](https://arxiv.org/abs/2508.13998)
- [GitHub](https://github.com/pickxiguapi/Embodied-R1) (⭐ 116 stars)

**Abstract:**

Generalization in embodied AI is hindered by the "seeing-to-doing gap," which
stems from data scarcity and embodiment heterogeneity. To address this, we
pioneer "pointing" as a unified, embodiment-agnostic intermediate
representation, defining four core embodied pointing abilities that bridge
high-level vision-language comprehension with low-level action primitives. We
introduce Embodied-R1, a 3B Vision-Language Model (VLM) specifically designed
for embodied reasoning and pointing. We use a wide range of embodied and
general visual reasoning datasets as sources to construct a large-scale
dataset, Embodied-Points-200K, which supports key embodied pointing
capabilities. We then train Embodied-R1 using a two-stage Reinforced
Fine-tuning (RFT) curriculum with a specialized multi-task reward design.
Embodied-R1 achieves state-of-the-art performance on 11 embodied spatial and
pointing benchmarks. Critically, it demonstrates robust zero-shot
generalization by achieving a 56.2% success rate in the SIMPLEREnv and 87.5%
across 8 real-world XArm tasks without any task-specific fine-tuning,
representing a 62% improvement over strong baselines. Furthermore, the model
exhibits high robustness against diverse visual disturbances. Our work shows
that a pointing-centric representation, combined with an RFT training paradigm,
offers an effective and generalizable pathway to closing the perception-action
gap in robotics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses embodied reasoning and generalization in agentic systems, focusing on bridging perception and action gaps. The introduction of a pointing-centric representation and reinforced fine-tuning (RFT) curriculum aligns closely with the query's focus on state space reasoning and planning. The model's ability to generalize across tasks and environments offers valuable insights for developing verifiable agentic systems with predictive capabilities.

**Key Connections to Your Query:**
- Embodied reasoning for agentic systems
- Reinforced fine-tuning for generalization
- Perception-action gap in robotics

**Potential Value:**

The researcher could adapt the pointing-centric representation and RFT curriculum to enhance state space reasoning and planning in world models, improving prediction and verification of action outcomes.

---

## Paper 158: From AI for Science to Agentic Science: A Survey on Autonomous
  Scientific Discovery

**Relevance Score:** 9/10

**Paper ID:** 2508.14111

**Authors:** Jiaqi Wei, Yuejin Yang, Xiang Zhang, Yuhan Chen, Xiang Zhuang (and 17 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.14111)
- [arXiv](https://arxiv.org/abs/2508.14111)
- [GitHub](https://github.com/AgenticScience/Awesome-Agent-Scientists) (⭐ 182 stars)

**Abstract:**

Artificial intelligence (AI) is reshaping scientific discovery, evolving from
specialized computational tools into autonomous research partners. We position
Agentic Science as a pivotal stage within the broader AI for Science paradigm,
where AI systems progress from partial assistance to full scientific agency.
Enabled by large language models (LLMs), multimodal systems, and integrated
research platforms, agentic AI shows capabilities in hypothesis generation,
experimental design, execution, analysis, and iterative refinement -- behaviors
once regarded as uniquely human. This survey provides a domain-oriented review
of autonomous scientific discovery across life sciences, chemistry, materials
science, and physics. We unify three previously fragmented perspectives --
process-oriented, autonomy-oriented, and mechanism-oriented -- through a
comprehensive framework that connects foundational capabilities, core
processes, and domain-specific realizations. Building on this framework, we (i)
trace the evolution of AI for Science, (ii) identify five core capabilities
underpinning scientific agency, (iii) model discovery as a dynamic four-stage
workflow, (iv) review applications across the above domains, and (v) synthesize
key challenges and future opportunities. This work establishes a
domain-oriented synthesis of autonomous scientific discovery and positions
Agentic Science as a structured paradigm for advancing AI-driven research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses agentic systems and autonomous scientific discovery, which aligns closely with the user's query. It provides a structured framework for understanding agentic AI, including capabilities like hypothesis generation, experimental design, and iterative refinement. These aspects are critical for verifiable agentic systems with state space reasoning and planning. The survey's focus on autonomy-oriented and mechanism-oriented perspectives offers conceptual insights that could inspire new approaches in the user's research domain.

**Key Connections to Your Query:**
- Agentic AI capabilities
- Structured framework for autonomous systems
- Mechanism-oriented perspective on scientific discovery

**Potential Value:**

The researcher can gain a comprehensive understanding of agentic systems, foundational capabilities, and structured workflows for autonomous reasoning and planning, directly applicable to the query domain.

---

## Paper 159: Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory
  and Test-Time Compute Scaling

**Relevance Score:** 9/10

**Paper ID:** 2508.16745

**Authors:** Ivan Rodkin, Daniil Orel, Konstantin Smirnov, Arman Bolatov, Bilal Elbouardi (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.16745)
- [arXiv](https://arxiv.org/abs/2508.16745)
- [GitHub](https://github.com/RodkinIvan/associative-recurrent-memory-transformer/tree/ACT) (⭐ 59 stars)

**Abstract:**

Reasoning is a core capability of large language models, yet understanding
how they learn and perform multi-step reasoning remains an open problem. In
this study, we explore how different architectures and training methods affect
model multi-step reasoning capabilities within a cellular automata framework.
By training on state sequences generated with random Boolean functions for
random initial conditions to exclude memorization, we demonstrate that most
neural architectures learn to abstract the underlying rules. While models
achieve high accuracy in next-state prediction, their performance declines
sharply if multi-step reasoning is required. We confirm that increasing model
depth plays a crucial role for sequential computations. We demonstrate that an
extension of the effective model depth with recurrence, memory, and test-time
compute scaling substantially enhances reasoning capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning depth and multi-step reasoning capabilities, which are critical for state space reasoning and planning in agentic systems. The exploration of architectures, recurrence, memory, and test-time compute scaling to enhance reasoning depth is highly relevant to the query. These methods could be directly applied to improve the reasoning and planning capabilities of world models in model-based reinforcement learning agents. The focus on avoiding memorization and abstracting underlying rules aligns closely with the need for verifiable and predictive systems.

**Key Connections to Your Query:**
- Enhancing multi-step reasoning with recurrence and memory
- Avoiding memorization and abstracting underlying rules

**Potential Value:**

The researcher could use the insights and methods from this paper to design world models that are capable of deeper reasoning and planning, while ensuring verifiability and prediction accuracy in agentic systems.

---

## Paper 160: Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement
  Learning for General LLM Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2508.16949

**Authors:** Yang Zhou, Sunzhu Li, Shunyu Liu, Wenkai Fang, Jiale Zhao (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.16949)
- [arXiv](https://arxiv.org/abs/2508.16949)
- [GitHub](https://github.com/IANNXANG/RuscaRL) (⭐ 21 stars)

**Abstract:**

Recent advances in Large Language Models (LLMs) have underscored the
potential of Reinforcement Learning (RL) to facilitate the emergence of
reasoning capabilities. Despite the encouraging results, a fundamental dilemma
persists as RL improvement relies on learning from high-quality samples, yet
the exploration for such samples remains bounded by the inherent limitations of
LLMs. This, in effect, creates an undesirable cycle in which what cannot be
explored cannot be learned. In this work, we propose Rubric-Scaffolded
Reinforcement Learning (RuscaRL), a novel instructional scaffolding framework
designed to break the exploration bottleneck for general LLM reasoning.
Specifically, RuscaRL introduces checklist-style rubrics as (1) explicit
scaffolding for exploration during rollout generation, where different rubrics
are provided as external guidance within task instructions to steer diverse
high-quality responses. This guidance is gradually decayed over time,
encouraging the model to internalize the underlying reasoning patterns; (2)
verifiable rewards for exploitation during model training, where we can obtain
robust LLM-as-a-Judge scores using rubrics as references, enabling effective RL
on general reasoning tasks. Extensive experiments demonstrate the superiority
of the proposed RuscaRL across various benchmarks, effectively expanding
reasoning boundaries under the best-of-N evaluation. Notably, RuscaRL
significantly boosts Qwen-2.5-7B-Instruct from 23.6 to 50.3 on HealthBench-500,
surpassing GPT-4.1. Furthermore, our fine-tuned variant on
Qwen3-30B-A3B-Instruct achieves 61.1 on HealthBench-500, outperforming leading
LLMs including OpenAI-o3.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Rubric-Scaffolded Reinforcement Learning (RuscaRL), which directly addresses reasoning and planning in reinforcement learning contexts. The use of rubrics for scaffolding exploration and providing verifiable rewards aligns closely with the query's focus on verifiable agentic systems and model-based reinforcement learning. The instructional scaffolding framework and verifiable rewards provide actionable insights for designing world models that can predict and verify action outcomes.

**Key Connections to Your Query:**
- Reinforcement learning with reasoning capabilities
- Verifiable rewards for agentic systems
- Instructional scaffolding for exploration

**Potential Value:**

The researcher can leverage the rubric-based scaffolding framework and verifiable rewards to enhance reasoning and planning in model-based reinforcement learning agents, particularly for verifying action outcomes in world models.

---

## Paper 161: StepWiser: Stepwise Generative Judges for Wiser Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2508.19229

**Authors:** Wei Xiong, Wenting Zhao, Weizhe Yuan, Olga Golovneva, Tong Zhang (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.19229)
- [arXiv](https://arxiv.org/abs/2508.19229)

**Abstract:**

As models increasingly leverage multi-step reasoning strategies to solve
complex problems, supervising the logical validity of these intermediate steps
has become a critical research challenge. Process reward models address this by
providing step-by-step feedback, but current approaches have two major
drawbacks: they typically function as classifiers without providing
explanations, and their reliance on supervised fine-tuning with static datasets
limits generalization. Inspired by recent advances, we reframe stepwise reward
modeling from a classification task to a reasoning task itself. We thus propose
a generative judge that reasons about the policy model's reasoning steps (i.e.,
meta-reasons), outputting thinking tokens before delivering a final verdict.
Our model, StepWiser, is trained by reinforcement learning using relative
outcomes of rollouts. We show it provides (i) better judgment accuracy on
intermediate steps than existing methods; (ii) can be used to improve the
policy model at training time; and (iii) improves inference-time search.

### 🎯 Relevance Analysis

**Reasoning:**

StepWiser directly addresses reasoning and planning in multi-step processes, which is highly relevant to the query. The paper proposes a generative judge that evaluates intermediate reasoning steps and outputs meta-reasons, aligning closely with the need for verifiable agentic systems. The use of reinforcement learning to improve reasoning accuracy and inference-time search is particularly valuable for model-based reinforcement learning agents. Additionally, the focus on reasoning about intermediate steps and providing explanations could inspire new approaches for verifying and predicting action outcomes in world models.

**Key Connections to Your Query:**
- Stepwise reasoning evaluation
- Generative judge for meta-reasoning
- Reinforcement learning for improving reasoning accuracy

**Potential Value:**

The researcher can leverage the generative judge framework and reinforcement learning techniques to develop verifiable reasoning mechanisms for agentic systems. This paper offers critical insights into reasoning and planning in multi-step processes.

---

## Paper 162: rStar2-Agent: Agentic Reasoning Technical Report

**Relevance Score:** 9/10

**Paper ID:** 2508.20722

**Authors:** Ning Shang, Yifei Liu, Yi Zhu, Li Lyna Zhang, Weijiang Xu (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.20722)
- [arXiv](https://arxiv.org/abs/2508.20722)
- [GitHub](https://github.com/microsoft/rStar) (⭐ 1377 stars)

**Abstract:**

We introduce rStar2-Agent, a 14B math reasoning model trained with agentic
reinforcement learning to achieve frontier-level performance. Beyond current
long CoT, the model demonstrates advanced cognitive behaviors, such as thinking
carefully before using Python coding tools and reflecting on code execution
feedback to autonomously explore, verify, and refine intermediate steps in
complex problem-solving. This capability is enabled through three key
innovations that makes agentic RL effective at scale: (i) an efficient RL
infrastructure with a reliable Python code environment that supports
high-throughput execution and mitigates the high rollout costs, enabling
training on limited GPU resources (64 MI300X GPUs); (ii) GRPO-RoC, an agentic
RL algorithm with a Resample-on-Correct rollout strategy that addresses the
inherent environment noises from coding tools, allowing the model to reason
more effectively in a code environment; (iii) An efficient agent training
recipe that starts with non-reasoning SFT and progresses through multi-RL
stages, yielding advanced cognitive abilities with minimal compute cost. To
this end, rStar2-Agent boosts a pre-trained 14B model to state of the art in
only 510 RL steps within one week, achieving average pass@1 scores of 80.6% on
AIME24 and 69.8% on AIME25, surpassing DeepSeek-R1 (671B) with significantly
shorter responses. Beyond mathematics, rStar2-Agent-14B also demonstrates
strong generalization to alignment, scientific reasoning, and agentic tool-use
tasks. Code and training recipes are available at
https://github.com/microsoft/rStar.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces rStar2-Agent, a model trained with agentic reinforcement learning to achieve advanced reasoning capabilities. The focus on agentic reasoning, verification, and refinement of intermediate steps aligns closely with the user's query about world models for verifiable agentic systems. The paper discusses innovations in reinforcement learning infrastructure and algorithms, which could directly inform the development of model-based RL agents that verify and predict action outcomes.

**Key Connections to Your Query:**
- Agentic reinforcement learning
- Verification and refinement of reasoning steps
- Efficient RL infrastructure

**Potential Value:**

The researcher can gain critical insights into agentic reasoning, scalable RL methods, and techniques for verification and refinement in complex problem-solving scenarios.

---

## Paper 163: AWorld: Orchestrating the Training Recipe for Agentic AI

**Relevance Score:** 9/10

**Paper ID:** 2508.20404

**Authors:** Chengyue Yu, Siyuan Lu, Chenyi Zhuang, Dong Wang, Qintong Wu (and 12 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.20404)
- [arXiv](https://arxiv.org/abs/2508.20404)
- [GitHub](https://github.com/inclusionAI/AWorld/tree/main) (⭐ 1091 stars)

**Abstract:**

The learning from practice paradigm is crucial for developing capable Agentic
AI systems, yet it is severely hampered by inefficient experience generation, a
bottleneck especially pronounced in complex benchmarks like GAIA. To address
this, we introduce AWorld, an open-source system engineered for large-scale
agent-environment interaction. By distributing tasks across a cluster, AWorld
accelerates experience collection by 14.6x compared to standard single-node,
sequential execution. This critical speedup makes extensive reinforcement
learning practical and scalable. Leveraging this capability, we trained a
Qwen3-32B-based agent that significantly outperforms its base model, increasing
its overall GAIA accuracy from 21.59% to 32.23%. On the benchmark's most
challenging levels, our agent achieves a score of 16.33%, surpassing the
performance of leading proprietary models. Our open-source system and resulting
agent provide a practical blueprint for a complete agentic AI training
pipeline, from efficient interaction to demonstrable model improvement.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces AWorld, a system for large-scale agent-environment interaction and efficient experience generation, which directly aligns with the query's focus on model-based reinforcement learning agents and world models. The emphasis on scalable reinforcement learning and improved agent performance through efficient interaction provides critical insights into training pipelines for agentic systems. The paper also discusses orchestrating tasks and improving model accuracy, which are essential for verifying and predicting action outcomes in complex environments.

**Key Connections to Your Query:**
- Efficient experience generation for reinforcement learning
- Scalable agent-environment interaction
- Improved training pipelines for agentic systems

**Potential Value:**

The researcher can leverage the system design and training methodologies to enhance the scalability and effectiveness of world models in agentic systems. The paper provides a blueprint for optimizing interaction and improving model performance, which is directly relevant to the query.

---

