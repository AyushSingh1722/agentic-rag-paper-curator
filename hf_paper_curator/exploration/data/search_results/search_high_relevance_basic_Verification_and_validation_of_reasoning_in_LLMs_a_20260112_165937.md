# ⭐ Paper Search Results - High Relevance (9-10)

**Search Query:** Verification and validation of reasoning in LLMs and autonomous agents using neuro-symbolic approaches, formal methods, logical consistency checks, SMT solvers, theorem provers, autoformalization of chain-of-thought, metrics for reasoning correctness, and verification-based feedback for self-reflection and refinement and learning automated metrics rubrics for logical correctness faithfulness groundedness and any approach for detecting errors hallucinations or invalid steps in chain-of-thought reasoning and decision making

**Search Date:** 2026-01-12

**Months Searched:** 6 months back

**Papers in this report:** 269

*These papers directly address your query and are highly relevant.*

---

## Paper 1: AI Meets Brain: Memory Systems from Cognitive Neuroscience to Autonomous Agents

**Relevance Score:** 9/10

**Paper ID:** 2512.23343

**Authors:** Jiafeng Liang, Hao Li, Chang Li, Jiaqi Zhou, Shixin Jiang (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23343)
- [arXiv](https://arxiv.org/abs/2512.23343)
- [GitHub](https://github.com/AgentMemory/Huaman-Agent-Memory) (⭐ 70 stars)

**Abstract:**

Memory serves as the pivotal nexus bridging past and future, providing both humans and AI systems with invaluable concepts and experience to navigate complex tasks. Recent research on autonomous agents has increasingly focused on designing efficient memory workflows by drawing on cognitive neuroscience. However, constrained by interdisciplinary barriers, existing works struggle to assimilate the essence of human memory mechanisms. To bridge this gap, we systematically synthesizes interdisciplinary knowledge of memory, connecting insights from cognitive neuroscience with LLM-driven agents. Specifically, we first elucidate the definition and function of memory along a progressive trajectory from cognitive neuroscience through LLMs to agents. We then provide a comparative analysis of memory taxonomy, storage mechanisms, and the complete management lifecycle from both biological and artificial perspectives. Subsequently, we review the mainstream benchmarks for evaluating agent memory. Additionally, we explore memory security from dual perspectives of attack and defense. Finally, we envision future research directions, with a focus on multimodal memory systems and skill acquisition.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly connects cognitive neuroscience concepts of memory to LLMs and autonomous agents, providing a comprehensive framework for understanding memory systems. The comparative analysis of memory taxonomy, storage mechanisms, and management lifecycle offers valuable insights into how reasoning processes can be structured and validated. Additionally, the exploration of benchmarks for evaluating agent memory and the focus on multimodal memory systems align closely with the query's focus on reasoning correctness, groundedness, and validation. The paper's discussion on memory security and skill acquisition could also inform approaches for detecting errors and refining reasoning workflows.

**Key Connections to Your Query:**
- Interdisciplinary synthesis of memory systems provides foundational insights for reasoning validation.
- Benchmarks for evaluating agent memory could inform metrics for reasoning correctness.
- Discussion on multimodal memory systems aligns with neuro-symbolic approaches.

**Potential Value:**

The researcher can gain critical insights into designing frameworks for reasoning validation, leveraging memory systems, and developing metrics for correctness and groundedness. This paper provides both conceptual and methodological value.

---

## Paper 2: Fantastic Reasoning Behaviors and Where to Find Them: Unsupervised Discovery of the Reasoning Process

**Relevance Score:** 9/10

**Paper ID:** 2512.23988

**Authors:** Zhenyu Zhang, Shujian Zhang, John Lambert, Wenxuan Zhou, Zhangyang Wang (and 4 more)

**Institutions:** Deepmind

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23988)
- [arXiv](https://arxiv.org/abs/2512.23988)

**Abstract:**

Despite the growing reasoning capabilities of recent large language models (LLMs), their internal mechanisms during the reasoning process remain underexplored. Prior approaches often rely on human-defined concepts (e.g., overthinking, reflection) at the word level to analyze reasoning in a supervised manner. However, such methods are limited, as it is infeasible to capture the full spectrum of potential reasoning behaviors, many of which are difficult to define in token space. In this work, we propose an unsupervised framework (namely, RISE: Reasoning behavior Interpretability via Sparse auto-Encoder) for discovering reasoning vectors, which we define as directions in the activation space that encode distinct reasoning behaviors. By segmenting chain-of-thought traces into sentence-level 'steps' and training sparse auto-encoders (SAEs) on step-level activations, we uncover disentangled features corresponding to interpretable behaviors such as reflection and backtracking. Visualization and clustering analyses show that these behaviors occupy separable regions in the decoder column space. Moreover, targeted interventions on SAE-derived vectors can controllably amplify or suppress specific reasoning behaviors, altering inference trajectories without retraining. Beyond behavior-specific disentanglement, SAEs capture structural properties such as response length, revealing clusters of long versus short reasoning traces. More interestingly, SAEs enable the discovery of novel behaviors beyond human supervision. We demonstrate the ability to control response confidence by identifying confidence-related vectors in the SAE decoder space. These findings underscore the potential of unsupervised latent discovery for both interpreting and controllably steering reasoning in LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly explores reasoning behaviors in LLMs using unsupervised methods. The proposed framework, RISE, offers a novel approach to discovering and disentangling reasoning vectors, which aligns closely with the user's interest in logical consistency checks, autoformalization of chain-of-thought, and detecting errors or invalid steps. The ability to intervene in reasoning behaviors and uncover structural properties provides critical insights for developing verification-based feedback mechanisms and automated metrics for reasoning correctness and faithfulness.

**Key Connections to Your Query:**
- Unsupervised discovery of reasoning behaviors
- Disentanglement of reasoning vectors
- Targeted interventions for reasoning refinement

**Potential Value:**

The researcher can adopt the RISE framework to analyze reasoning processes in LLMs, develop automated metrics for logical correctness, and refine reasoning trajectories through targeted interventions.

---

## Paper 3: Figure It Out: Improving the Frontier of Reasoning with Active Visual Thinking

**Relevance Score:** 9/10

**Paper ID:** 2512.24297

**Authors:** Meiqi Chen, Fandong Meng, Jie Zhou

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.24297)
- [arXiv](https://arxiv.org/abs/2512.24297)
- [GitHub](https://github.com/chenmeiqii/FIGR) (⭐ 10 stars)

**Abstract:**

Complex reasoning problems often involve implicit spatial, geometric, and structural relationships that are not explicitly encoded in text. While recent reasoning models have achieved strong performance across many domains, purely text-based reasoning struggles to represent global structural constraints in complex settings. In this paper, we introduce FIGR, which integrates active visual thinking into multi-turn reasoning via end-to-end reinforcement learning. FIGR externalizes intermediate structural hypotheses by constructing visual representations during problem solving. By adaptively regulating when and how visual reasoning should be invoked, FIGR enables more stable and coherent reasoning over global structural properties that are difficult to capture from text alone. Experiments on challenging mathematical reasoning benchmarks demonstrate that FIGR outperforms strong text-only chain-of-thought baselines. In particular, FIGR improves the base model by 13.12% on AIME 2025 and 11.00% on BeyondAIME, highlighting the effectiveness of figure-guided multimodal reasoning in enhancing the stability and reliability of complex reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning challenges, particularly in complex settings where structural constraints are critical. The FIGR framework integrates visual reasoning with text-based reasoning, which aligns with the user's interest in multimodal approaches and logical consistency checks. The use of reinforcement learning to regulate reasoning processes and externalize intermediate hypotheses provides methodological value for designing systems that validate reasoning steps. The paper's focus on improving reasoning stability and coherence through multimodal integration is highly applicable to the user's query, especially for detecting errors and invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Multimodal reasoning integration
- Reinforcement learning for reasoning validation
- Improving stability and coherence in reasoning

**Potential Value:**

The researcher can learn how visual reasoning can complement text-based reasoning, methods for regulating reasoning processes, and approaches for enhancing reasoning stability and coherence in complex tasks.

---

## Paper 4: The Reasoning-Creativity Trade-off: Toward Creativity-Driven Problem Solving

**Relevance Score:** 9/10

**Paper ID:** 2601.00747

**Authors:** Max Ruiz Luyten, Mihaela van der Schaar

**Institutions:** University of Cambridge

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.00747)
- [arXiv](https://arxiv.org/abs/2601.00747)

**Abstract:**

State-of-the-art large language model (LLM) pipelines rely on bootstrapped reasoning loops: sampling diverse chains of thought and reinforcing the highest-scoring ones, mainly optimizing correctness. We analyze how this design choice is sensitive to the collapse of the model's distribution over reasoning paths, slashing semantic entropy and undermining creative problem-solving. To analyze this failure, we introduce Distributional Creative Reasoning (DCR), a unified variational objective that casts training as gradient flow through probability measures on solution traces. STaR, GRPO, and DPO, as well as entropy bonuses, and other methods, all constitute special cases of the same loss. The framework delivers three core results: (i) the diversity decay theorem, describing how correctness-based objectives lead to distinct modes of diversity decay for STaR, GRPO, and DPO; (ii) designs that ensure convergence to a stable and diverse policy, effectively preventing collapse; and (iii) simple, actionable recipes to achieve this in practice. DCR thus offers the first principled recipe for LLMs that remain both correct and creative.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs, particularly the trade-off between correctness and creativity in reasoning paths. The Distributional Creative Reasoning (DCR) framework provides actionable methods to prevent collapse in reasoning diversity and ensures stable convergence to diverse policies. The analysis of reasoning loops, entropy bonuses, and variational objectives aligns closely with the user's query on metrics for reasoning correctness, verification-based feedback, and logical consistency checks. The diversity decay theorem and recipes for stable reasoning could be highly valuable for designing neuro-symbolic approaches and automated metrics for reasoning validation.

**Key Connections to Your Query:**
- Reasoning diversity and correctness trade-off
- Entropy bonuses for stable reasoning paths
- Unified framework for reasoning path optimization

**Potential Value:**

The researcher can gain critical insights into maintaining reasoning diversity, preventing collapse, and optimizing reasoning paths for correctness and creativity. This paper offers actionable methods directly applicable to the query domain.

---

## Paper 5: Can We Trust AI Explanations? Evidence of Systematic Underreporting in Chain-of-Thought Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2601.00830

**Authors:** Deep Pankajbhai Mehta

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.00830)
- [arXiv](https://arxiv.org/abs/2601.00830)

**Abstract:**

When AI systems explain their reasoning step-by-step, practitioners often assume these explanations reveal what actually influenced the AI's answer. We tested this assumption by embedding hints into questions and measuring whether models mentioned them. In a study of over 9,000 test cases across 11 leading AI models, we found a troubling pattern: models almost never mention hints spontaneously, yet when asked directly, they admit noticing them. This suggests models see influential information but choose not to report it. Telling models they are being watched does not help. Forcing models to report hints works, but causes them to report hints even when none exist and reduces their accuracy. We also found that hints appealing to user preferences are especially dangerous-models follow them most often while reporting them least. These findings suggest that simply watching AI reasoning is not enough to catch hidden influences.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the trustworthiness and transparency of AI explanations in chain-of-thought reasoning. It highlights systematic underreporting of influential information by models, which is closely related to the user's query about detecting errors, hallucinations, and invalid reasoning steps. The findings about hidden influences and the challenges of forcing models to report reasoning steps provide critical insights into the limitations of current reasoning validation approaches and could inspire new methods for verification-based feedback and self-reflection.

**Key Connections to Your Query:**
- Systematic underreporting in chain-of-thought reasoning
- Challenges in detecting hidden influences in reasoning
- Insights into improving reasoning transparency and validation

**Potential Value:**

The researcher can gain valuable insights into the limitations of current reasoning validation methods and explore new approaches for ensuring logical correctness and transparency in chain-of-thought reasoning. The findings could inspire techniques for verification-based feedback and refinement in LLMs.

---

## Paper 6: Can LLMs Predict Their Own Failures? Self-Awareness via Internal Circuits

**Relevance Score:** 9/10

**Paper ID:** 2512.20578

**Authors:** Amirhosein Ghasemabadi, Di Niu

**Institutions:** University of Alberta

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.20578)
- [arXiv](https://arxiv.org/abs/2512.20578)
- [GitHub](https://github.com/Amirhosein-gh98/Gnosis) (⭐ 17 stars)

**Abstract:**

Large language models (LLMs) generate fluent and complex outputs but often fail to recognize their own mistakes and hallucinations. Existing approaches typically rely on external judges, multi-sample consistency, or text-based self-critique, which incur additional compute or correlate weakly with true correctness. We ask: can LLMs predict their own failures by inspecting internal states during inference? We introduce Gnosis, a lightweight self-awareness mechanism that enables frozen LLMs to perform intrinsic self-verification by decoding signals from hidden states and attention patterns. Gnosis passively observes internal traces, compresses them into fixed-budget descriptors, and predicts correctness with negligible inference cost, adding only ~5M parameters and operating independently of sequence length. Across math reasoning, open-domain question answering, and academic knowledge benchmarks, and over frozen backbones ranging from 1.7B to 20B parameters, Gnosis consistently outperforms strong internal baselines and large external judges in both accuracy and calibration. Moreover, it generalizes zero-shot to partial generations, enabling early detection of failing trajectories and compute-aware control. These results show that reliable correctness cues are intrinsic to generation process and can be extracted efficiently without external supervision.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the query by introducing Gnosis, a mechanism for intrinsic self-verification in LLMs. It explores detecting errors and failures in reasoning by inspecting internal states during inference, which is closely aligned with the user's interest in verification-based feedback and automated metrics for logical correctness. The use of internal circuits and attention patterns for correctness prediction provides methodological value, and the lightweight nature of Gnosis offers practical insights for efficient implementation.

**Key Connections to Your Query:**
- Intrinsic self-verification in LLMs
- Detection of errors and hallucinations
- Metrics for reasoning correctness

**Potential Value:**

The researcher can gain insights into leveraging internal model states for reasoning validation, explore the lightweight self-awareness mechanism, and adapt Gnosis for neuro-symbolic approaches or formal methods.

---

## Paper 7: Project Ariadne: A Structural Causal Framework for Auditing Faithfulness in LLM Agents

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

This paper directly addresses the user's query by proposing a framework for auditing faithfulness in LLM reasoning using Structural Causal Models (SCMs) and counterfactual logic. The methods, such as hard interventions and causal sensitivity measurements, are highly relevant for verifying reasoning correctness and detecting errors or hallucinations in chain-of-thought processes. The concept of 'Reasoning Theater' and the identification of causal decoupling align closely with the user's interest in logical consistency checks and verification-based feedback for refinement.

**Key Connections to Your Query:**
- Structural Causal Models for reasoning verification
- Counterfactual logic for auditing faithfulness
- Detection of reasoning errors and hallucinations

**Potential Value:**

The researcher can leverage the proposed framework to develop metrics for reasoning correctness and faithfulness, and gain insights into failure modes in LLM reasoning.

---

## Paper 8: MindWatcher: Toward Smarter Multimodal Tool-Integrated Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.23412

**Authors:** Jiawei Chen, Xintian Shen, Lihao Zheng, Zhenwei Shao, Hongyuan Zhang (and 26 more)

**Institutions:** LiAuto Foundation Model

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.23412)
- [arXiv](https://arxiv.org/abs/2512.23412)
- [GitHub](https://github.com/TIMMY-CHAN/MindWatcher) (⭐ 37 stars)

**Abstract:**

Traditional workflow-based agents exhibit limited intelligence when addressing real-world problems requiring tool invocation. Tool-integrated reasoning (TIR) agents capable of autonomous reasoning and tool invocation are rapidly emerging as a powerful approach for complex decision-making tasks involving multi-step interactions with external environments. In this work, we introduce MindWatcher, a TIR agent integrating interleaved thinking and multimodal chain-of-thought (CoT) reasoning. MindWatcher can autonomously decide whether and how to invoke diverse tools and coordinate their use, without relying on human prompts or workflows. The interleaved thinking paradigm enables the model to switch between thinking and tool calling at any intermediate stage, while its multimodal CoT capability allows manipulation of images during reasoning to yield more precise search results. We implement automated data auditing and evaluation pipelines, complemented by manually curated high-quality datasets for training, and we construct a benchmark, called MindWatcher-Evaluate Bench (MWE-Bench), to evaluate its performance. MindWatcher is equipped with a comprehensive suite of auxiliary reasoning tools, enabling it to address broad-domain multimodal problems. A large-scale, high-quality local image retrieval database, covering eight categories including cars, animals, and plants, endows model with robust object recognition despite its small size. Finally, we design a more efficient training infrastructure for MindWatcher, enhancing training speed and hardware utilization. Experiments not only demonstrate that MindWatcher matches or exceeds the performance of larger or more recent models through superior tool invocation, but also uncover critical insights for agent training, such as the genetic inheritance phenomenon in agentic RL.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses autonomous reasoning and tool invocation in agents, introducing interleaved thinking and multimodal chain-of-thought reasoning. The focus on reasoning processes, automated data auditing, and evaluation pipelines aligns closely with the user's query. The multimodal CoT reasoning and auxiliary reasoning tools provide valuable insights into detecting errors, invalid steps, and improving logical consistency. The benchmark (MWE-Bench) could serve as a useful resource for evaluating reasoning correctness.

**Key Connections to Your Query:**
- Multimodal chain-of-thought reasoning
- Automated data auditing and evaluation pipelines
- Interleaved thinking for tool invocation

**Potential Value:**

The researcher can gain critical insights into multimodal reasoning frameworks, automated evaluation methods, and benchmarks for reasoning correctness. The interleaved thinking paradigm could inspire new approaches for reasoning verification and validation in autonomous agents.

---

## Paper 9: CogFlow: Bridging Perception and Reasoning through Knowledge Internalization for Visual Mathematical Problem Solving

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

This paper is highly relevant as it directly addresses reasoning and validation in multimodal LLMs, particularly in visual mathematical problem solving. The introduction of a three-stage framework (perception → internalization → reasoning) aligns closely with the user's query on verifying reasoning processes. The Knowledge Internalization Reward model and Visual-Gated Policy Optimization algorithm are particularly valuable for ensuring logical consistency and grounded reasoning, which are core aspects of the query. Additionally, the focus on preventing visually ungrounded reasoning chains resonates with the need to detect errors and invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Knowledge Internalization Reward model
- Visual-Gated Policy Optimization algorithm
- Grounded reasoning validation

**Potential Value:**

The researcher can gain insights into hierarchical reasoning frameworks, reward models for faithful reasoning, and methods for preventing shortcuts in reasoning. These ideas could directly inform the development of metrics for reasoning correctness and approaches for detecting invalid steps in chain-of-thought reasoning.

---

## Paper 10: OpenRT: An Open-Source Red Teaming Framework for Multimodal LLMs

**Relevance Score:** 9/10

**Paper ID:** 2601.01592

**Authors:** Xin Wang, Yunhao Chen, Juncheng Li, Yixu Wang, Yang Yao (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.01592)
- [arXiv](https://arxiv.org/abs/2601.01592)
- [GitHub](https://github.com/AI45Lab/OpenRT) (⭐ 156 stars)

**Abstract:**

The rapid integration of Multimodal Large Language Models (MLLMs) into critical applications is increasingly hindered by persistent safety vulnerabilities. However, existing red-teaming benchmarks are often fragmented, limited to single-turn text interactions, and lack the scalability required for systematic evaluation. To address this, we introduce OpenRT, a unified, modular, and high-throughput red-teaming framework designed for comprehensive MLLM safety evaluation. At its core, OpenRT architects a paradigm shift in automated red-teaming by introducing an adversarial kernel that enables modular separation across five critical dimensions: model integration, dataset management, attack strategies, judging methods, and evaluation metrics. By standardizing attack interfaces, it decouples adversarial logic from a high-throughput asynchronous runtime, enabling systematic scaling across diverse models. Our framework integrates 37 diverse attack methodologies, spanning white-box gradients, multi-modal perturbations, and sophisticated multi-agent evolutionary strategies. Through an extensive empirical study on 20 advanced models (including GPT-5.2, Claude 4.5, and Gemini 3 Pro), we expose critical safety gaps: even frontier models fail to generalize across attack paradigms, with leading models exhibiting average Attack Success Rates as high as 49.14%. Notably, our findings reveal that reasoning models do not inherently possess superior robustness against complex, multi-turn jailbreaks. By open-sourcing OpenRT, we provide a sustainable, extensible, and continuously maintained infrastructure that accelerates the development and standardization of AI safety.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces OpenRT, a red-teaming framework for evaluating multimodal LLMs, which is highly relevant to the user's query. The framework systematically evaluates safety vulnerabilities and robustness in reasoning models, including multi-turn interactions, adversarial attacks, and evaluation metrics. The modular separation of attack strategies and judging methods aligns with the user's interest in verification and validation approaches, such as logical consistency checks, SMT solvers, and theorem provers. Additionally, the findings on reasoning models' robustness against adversarial attacks could inform methods for detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Evaluation of reasoning robustness in multimodal LLMs
- Modular framework for systematic verification and validation
- Insights into detecting errors and vulnerabilities in reasoning

**Potential Value:**

The researcher can leverage the modular framework and attack strategies to design robust verification-based feedback mechanisms and automated metrics for logical correctness, faithfulness, and groundedness in LLMs and autonomous agents.

---

## Paper 11: Large Reasoning Models Are (Not Yet) Multilingual Latent Reasoners

**Relevance Score:** 9/10

**Paper ID:** 2601.02996

**Authors:** Yihong Liu, Raoyuan Zhao, Hinrich Schütze, Michael A. Hedderich

**Institutions:** CIS, LMU Munich

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.02996)
- [arXiv](https://arxiv.org/abs/2601.02996)
- [GitHub](https://github.com/cisnlp/multilingual-latent-reasoner) (⭐ 3 stars)

**Abstract:**

Large reasoning models (LRMs) achieve strong performance on mathematical reasoning tasks, often attributed to their capability to generate explicit chain-of-thought (CoT) explanations. However, recent work shows that LRMs often arrive at the correct answer before completing these textual reasoning steps, indicating the presence of latent reasoning -- internal, non-verbal computation encoded in hidden states. While this phenomenon has been explored in English, its multilingual behavior remains largely unknown. In this paper, we conduct a systematic investigation of multilingual latent reasoning in LRMs across 11 languages. Using a truncation-based strategy, we examine how the correct answer emerges as the model is given only partial reasoning traces, allowing us to measure stepwise latent prediction formation. Our results reveal clear evidence of multilingual latent reasoning, though unevenly: strong in resource-rich languages, weaker in low-resource ones, and broadly less observable on harder benchmarks. To understand whether these differences reflect distinct internal mechanisms, we further perform representational analyses. Despite surface-level disparities, we find that the internal evolution of predictions is highly consistent across languages and broadly aligns with English -- a pattern suggesting an English-centered latent reasoning pathway.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it investigates latent reasoning in large reasoning models (LRMs), particularly focusing on multilingual contexts. The exploration of latent reasoning mechanisms and stepwise prediction formation directly aligns with the user's interest in chain-of-thought reasoning, logical correctness, and verification-based feedback. The representational analyses of internal mechanisms could inspire methods for detecting errors, hallucinations, or invalid steps in reasoning. Additionally, the truncation-based strategy for measuring prediction formation offers a concrete methodology for assessing reasoning correctness.

**Key Connections to Your Query:**
- Investigation of latent reasoning mechanisms in LRMs
- Stepwise prediction formation and truncation-based strategy
- Representational analyses for understanding internal reasoning

**Potential Value:**

The researcher can use the truncation-based strategy to evaluate reasoning correctness and adapt the representational analyses to study logical consistency and error detection in chain-of-thought reasoning. The findings on multilingual latent reasoning could also inform approaches for reasoning validation across languages.

---

## Paper 12: Doc-PP: Document Policy Preservation Benchmark for Large Vision-Language Models

**Relevance Score:** 9/10

**Paper ID:** 2601.03926

**Authors:** Haeun Jang, Hwan Chang, Hwanhee Lee

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.03926)
- [arXiv](https://arxiv.org/abs/2601.03926)

**Abstract:**

The deployment of Large Vision-Language Models (LVLMs) for real-world document question answering is often constrained by dynamic, user-defined policies that dictate information disclosure based on context. While ensuring adherence to these explicit constraints is critical, existing safety research primarily focuses on implicit social norms or text-only settings, overlooking the complexities of multimodal documents. In this paper, we introduce Doc-PP (Document Policy Preservation Benchmark), a novel benchmark constructed from real-world reports requiring reasoning across heterogeneous visual and textual elements under strict non-disclosure policies. Our evaluation highlights a systemic Reasoning-Induced Safety Gap: models frequently leak sensitive information when answers must be inferred through complex synthesis or aggregated across modalities, effectively circumventing existing safety constraints. Furthermore, we identify that providing extracted text improves perception but inadvertently facilitates leakage. To address these vulnerabilities, we propose DVA (Decompose-Verify-Aggregation), a structural inference framework that decouples reasoning from policy verification. Experimental results demonstrate that DVA significantly outperforms standard prompting defenses, offering a robust baseline for policy-compliant document understanding

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning verification and validation in the context of large vision-language models (LVLMs). The proposed DVA (Decompose-Verify-Aggregation) framework aligns closely with the user's query, as it focuses on decoupling reasoning from policy verification, ensuring logical consistency and adherence to constraints. The identification of a Reasoning-Induced Safety Gap and the use of structural inference frameworks provide critical insights into detecting errors and invalid reasoning steps. Additionally, the benchmark (Doc-PP) could serve as a valuable resource for evaluating reasoning correctness in multimodal contexts.

**Key Connections to Your Query:**
- Reasoning verification framework
- Detection of reasoning errors
- Structural inference methods

**Potential Value:**

The researcher can directly apply the DVA framework and insights from the benchmark to their work on reasoning correctness, logical consistency checks, and error detection in LLMs and autonomous agents.

---

## Paper 13: Agent-as-a-Judge

**Relevance Score:** 9/10

**Paper ID:** 2601.05111

**Authors:** Runyang You, Hongru Cai, Caiqi Zhang, Qiancheng Xu, Meng Liu (and 3 more)

**Institutions:** Modality Dance

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.05111)
- [arXiv](https://arxiv.org/abs/2601.05111)
- [GitHub](https://github.com/ModalityDance/Awesome-Agent-as-a-Judge) (⭐ 25 stars)

**Abstract:**

LLM-as-a-Judge has revolutionized AI evaluation by leveraging large language models for scalable assessments. However, as evaluands become increasingly complex, specialized, and multi-step, the reliability of LLM-as-a-Judge has become constrained by inherent biases, shallow single-pass reasoning, and the inability to verify assessments against real-world observations. This has catalyzed the transition to Agent-as-a-Judge, where agentic judges employ planning, tool-augmented verification, multi-agent collaboration, and persistent memory to enable more robust, verifiable, and nuanced evaluations. Despite the rapid proliferation of agentic evaluation systems, the field lacks a unified framework to navigate this shifting landscape. To bridge this gap, we present the first comprehensive survey tracing this evolution. Specifically, we identify key dimensions that characterize this paradigm shift and establish a developmental taxonomy. We organize core methodologies and survey applications across general and professional domains. Furthermore, we analyze frontier challenges and identify promising research directions, ultimately providing a clear roadmap for the next generation of agentic evaluation.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the evaluation of reasoning in complex, multi-step processes using agentic systems. The transition from LLM-as-a-Judge to Agent-as-a-Judge introduces planning, tool-augmented verification, and multi-agent collaboration, which align closely with the user's interest in verification-based feedback, logical consistency checks, and metrics for reasoning correctness. The developmental taxonomy and analysis of frontier challenges provide a structured framework for understanding and advancing reasoning verification in autonomous agents.

**Key Connections to Your Query:**
- Tool-augmented verification
- Multi-agent collaboration for reasoning evaluation
- Framework for reasoning correctness metrics

**Potential Value:**

The researcher can leverage the methodologies and frameworks outlined in this paper to design robust systems for reasoning verification and validation in LLMs and autonomous agents.

---

## Paper 14: Chaining the Evidence: Robust Reinforcement Learning for Deep Search Agents with Citation-Aware Rubric Rewards

**Relevance Score:** 9/10

**Paper ID:** 2601.06021

**Authors:** Jiajie Zhang, Xin Lv, Ling Feng, Lei Hou, Juanzi Li

**Institutions:** Z.ai

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.06021)
- [arXiv](https://arxiv.org/abs/2601.06021)
- [GitHub](https://github.com/THUDM/CaRR) (⭐ 3 stars)

**Abstract:**

Reinforcement learning (RL) has emerged as a critical technique for enhancing LLM-based deep search agents. However, existing approaches primarily rely on binary outcome rewards, which fail to capture the comprehensiveness and factuality of agents' reasoning process, and often lead to undesirable behaviors such as shortcut exploitation and hallucinations. To address these limitations, we propose Citation-aware Rubric Rewards (CaRR), a fine-grained reward framework for deep search agents that emphasizes reasoning comprehensiveness, factual grounding, and evidence connectivity. CaRR decomposes complex questions into verifiable single-hop rubrics and requires agents to satisfy these rubrics by explicitly identifying hidden entities, supporting them with correct citations, and constructing complete evidence chains that link to the predicted answer. We further introduce Citation-aware Group Relative Policy Optimization (C-GRPO), which combines CaRR and outcome rewards for training robust deep search agents. Experiments show that C-GRPO consistently outperforms standard outcome-based RL baselines across multiple deep search benchmarks. Our analysis also validates that C-GRPO effectively discourages shortcut exploitation, promotes comprehensive, evidence-grounded reasoning, and exhibits strong generalization to open-ended deep research tasks. Our code and data are available at https://github.com/THUDM/CaRR.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses verification and validation of reasoning in LLMs through the use of Citation-aware Rubric Rewards (CaRR). The framework emphasizes reasoning comprehensiveness, factual grounding, and evidence connectivity, which align closely with the user's query. The introduction of fine-grained reward mechanisms and Citation-aware Group Relative Policy Optimization (C-GRPO) provides robust methods for discouraging hallucinations and promoting logical correctness in reasoning. The paper also discusses constructing evidence chains and verifying single-hop rubrics, which are critical for ensuring reasoning correctness and detecting invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Citation-aware Rubric Rewards for reasoning validation
- Evidence chain construction
- Discouraging hallucinations and promoting logical correctness

**Potential Value:**

The researcher can leverage the CaRR framework and C-GRPO optimization techniques to design metrics and methods for validating reasoning correctness, detecting hallucinations, and refining reasoning processes in LLMs.

---

## Paper 15: Illusions of Confidence? Diagnosing LLM Truthfulness via Neighborhood Consistency

**Relevance Score:** 9/10

**Paper ID:** 2601.05905

**Authors:** Haoming Xu, Ningyuan Zhao, Yunzhi Yao, Weihong Xu, Hongru Wang (and 5 more)

**Institutions:** Zhejiang University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.05905)
- [arXiv](https://arxiv.org/abs/2601.05905)
- [GitHub](https://github.com/zjunlp/belief) (⭐ 2 stars)

**Abstract:**

As Large Language Models (LLMs) are increasingly deployed in real-world settings, correctness alone is insufficient. Reliable deployment requires maintaining truthful beliefs under contextual perturbations. Existing evaluations largely rely on point-wise confidence like Self-Consistency, which can mask brittle belief. We show that even facts answered with perfect self-consistency can rapidly collapse under mild contextual interference. To address this gap, we propose Neighbor-Consistency Belief (NCB), a structural measure of belief robustness that evaluates response coherence across a conceptual neighborhood. To validate the efficiency of NCB, we introduce a new cognitive stress-testing protocol that probes outputs stability under contextual interference. Experiments across multiple LLMs show that the performance of high-NCB data is relatively more resistant to interference. Finally, we present Structure-Aware Training (SAT), which optimizes context-invariant belief structure and reduces long-tail knowledge brittleness by approximately 30%. Code will be available at https://github.com/zjunlp/belief.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the verification and validation of reasoning in LLMs by introducing Neighbor-Consistency Belief (NCB), a structural measure for evaluating belief robustness under contextual perturbations. The proposed cognitive stress-testing protocol and Structure-Aware Training (SAT) are highly relevant for detecting errors, hallucinations, and invalid steps in reasoning. The methods and metrics presented align closely with the user's query, particularly in terms of logical consistency checks, metrics for reasoning correctness, and verification-based feedback for refinement.

**Key Connections to Your Query:**
- Neighbor-Consistency Belief (NCB)
- Structure-Aware Training (SAT)
- Cognitive stress-testing protocol

**Potential Value:**

The researcher can directly apply NCB and SAT methodologies to evaluate and improve reasoning robustness in LLMs. The paper also provides insights into designing metrics for logical correctness and groundedness.

---

## Paper 16: GenCtrl -- A Formal Controllability Toolkit for Generative Models

**Relevance Score:** 9/10

**Paper ID:** 2601.05637

**Authors:** Emily Cheng, Carmen Amo Alonso, Federico Danieli, Arno Blaas, Luca Zappella (and 2 more)

**Institutions:** Apple

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.05637)
- [arXiv](https://arxiv.org/abs/2601.05637)

**Abstract:**

As generative models become ubiquitous, there is a critical need for fine-grained control over the generation process. Yet, while controlled generation methods from prompting to fine-tuning proliferate, a fundamental question remains unanswered: are these models truly controllable in the first place? In this work, we provide a theoretical framework to formally answer this question. Framing human-model interaction as a control process, we propose a novel algorithm to estimate the controllable sets of models in a dialogue setting. Notably, we provide formal guarantees on the estimation error as a function of sample complexity: we derive probably-approximately correct bounds for controllable set estimates that are distribution-free, employ no assumptions except for output boundedness, and work for any black-box nonlinear control system (i.e., any generative model). We empirically demonstrate the theoretical framework on different tasks in controlling dialogue processes, for both language models and text-to-image generation. Our results show that model controllability is surprisingly fragile and highly dependent on the experimental setting. This highlights the need for rigorous controllability analysis, shifting the focus from simply attempting control to first understanding its fundamental limits.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it provides a formal framework for analyzing the controllability of generative models, which aligns closely with the user's interest in verification and validation of reasoning in LLMs. The proposed algorithm for estimating controllable sets and the theoretical guarantees on estimation error could be adapted to assess the logical correctness and faithfulness of reasoning processes in LLMs. The focus on understanding the fundamental limits of model controllability is particularly valuable for designing metrics and frameworks for reasoning validation.

**Key Connections to Your Query:**
- Formal framework for controllability analysis
- Algorithm for estimating controllable sets
- Theoretical guarantees on estimation error

**Potential Value:**

The researcher can leverage the formal framework and algorithm to develop methods for verifying logical consistency and detecting invalid steps in reasoning, as well as gain insights into the fundamental limits of reasoning correctness in LLMs.

---

## Paper 17: Memory Matters More: Event-Centric Memory as a Logic Map for Agent Searching and Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2601.04726

**Authors:** Yuyang Hu, Jiongnan Liu, Jiejun Tan, Yutao Zhu, Zhicheng Dou

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2601.04726)
- [arXiv](https://arxiv.org/abs/2601.04726)

**Abstract:**

Large language models (LLMs) are increasingly deployed as intelligent agents that reason, plan, and interact with their environments. To effectively scale to long-horizon scenarios, a key capability for such agents is a memory mechanism that can retain, organize, and retrieve past experiences to support downstream decision-making. However, most existing approaches organize and store memories in a flat manner and rely on simple similarity-based retrieval techniques. Even when structured memory is introduced, existing methods often struggle to explicitly capture the logical relationships among experiences or memory units. Moreover, memory access is largely detached from the constructed structure and still depends on shallow semantic retrieval, preventing agents from reasoning logically over long-horizon dependencies. In this work, we propose CompassMem, an event-centric memory framework inspired by Event Segmentation Theory. CompassMem organizes memory as an Event Graph by incrementally segmenting experiences into events and linking them through explicit logical relations. This graph serves as a logic map, enabling agents to perform structured and goal-directed navigation over memory beyond superficial retrieval, progressively gathering valuable memories to support long-horizon reasoning. Experiments on LoCoMo and NarrativeQA demonstrate that CompassMem consistently improves both retrieval and reasoning performance across multiple backbone models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a structured memory framework (CompassMem) that explicitly captures logical relationships among experiences and organizes them into an Event Graph. This aligns closely with the user's interest in logical consistency checks, neuro-symbolic approaches, and frameworks for reasoning validation. The paper's focus on structured and goal-directed navigation over memory provides valuable insights into long-horizon reasoning and detecting invalid steps in decision-making.

**Key Connections to Your Query:**
- Structured memory framework for reasoning validation
- Logical relationship modeling in memory (Event Graph)
- Goal-directed navigation for long-horizon reasoning

**Potential Value:**

The researcher can gain insights into designing structured memory systems for reasoning validation, leveraging logical relationships for consistency checks, and enhancing long-horizon reasoning capabilities in autonomous agents.

---

## Paper 18: DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.22570

**Authors:** Zhihong Shao, Yuxiang Luo, Chengda Lu, Z. Z. Ren, Jiewen Hu (and 4 more)

**Institutions:** DeepSeek

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.22570)
- [arXiv](https://arxiv.org/abs/2511.22570)
- [GitHub](https://github.com/deepseek-ai/DeepSeek-Math-V2) (⭐ 1516 stars)

**Abstract:**

Large language models have made significant progress in mathematical reasoning, which serves as an important testbed for AI and could impact scientific research if further advanced. By scaling reasoning with reinforcement learning that rewards correct final answers, LLMs have improved from poor performance to saturating quantitative reasoning competitions like AIME and HMMT in one year. However, this approach faces fundamental limitations. Pursuing higher final answer accuracy doesn't address a key issue: correct answers don't guarantee correct reasoning. Moreover, many mathematical tasks like theorem proving require rigorous step-by-step derivation rather than numerical answers, making final answer rewards inapplicable. To push the limits of deep reasoning, we believe it is necessary to verify the comprehensiveness and rigor of mathematical reasoning. Self-verification is particularly important for scaling test-time compute, especially for open problems without known solutions. Towards self-verifiable mathematical reasoning, we investigate how to train an accurate and faithful LLM-based verifier for theorem proving. We then train a proof generator using the verifier as the reward model, and incentivize the generator to identify and resolve as many issues as possible in their own proofs before finalizing them. To maintain the generation-verification gap as the generator becomes stronger, we propose to scale verification compute to automatically label new hard-to-verify proofs, creating training data to further improve the verifier. Our resulting model, DeepSeekMath-V2, demonstrates strong theorem-proving capabilities, achieving gold-level scores on IMO 2025 and CMO 2024 and a near-perfect 118/120 on Putnam 2024 with scaled test-time compute.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses self-verifiable mathematical reasoning in LLMs, which aligns closely with the user's query. It explores training an LLM-based verifier for theorem proving, incentivizing proof generators to resolve issues in their reasoning, and scaling verification compute to label hard-to-verify proofs. These methodologies are directly applicable to verifying reasoning correctness, logical consistency, and detecting errors in chain-of-thought reasoning. The focus on rigorous step-by-step derivation and self-verification mechanisms offers critical insights for developing metrics and feedback systems for reasoning validation.

**Key Connections to Your Query:**
- Self-verifiable reasoning
- Verifier-based reward models
- Scaling verification compute

**Potential Value:**

The researcher can gain insights into training verifiers for reasoning validation, incentivizing self-reflection in reasoning processes, and scaling verification mechanisms for complex proofs.

---

## Paper 19: Geometrically-Constrained Agent for Spatial Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.22659

**Authors:** Zeren Chen, Xiaoya Lu, Zhijie Zheng, Pengrui Li, Lehan He (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.22659)
- [arXiv](https://arxiv.org/abs/2511.22659)
- [GitHub](https://github.com/gca-spatial-reasoning/gca) (⭐ 25 stars)

**Abstract:**

Vision Language Models (VLMs) exhibit a fundamental semantic-to-geometric gap in spatial reasoning: they excel at qualitative semantic inference but their reasoning operates within a lossy semantic space, misaligned with high-fidelity geometry. Current paradigms fail to bridge this gap. Training-based methods suffer from an ``oracle paradox,'' learning flawed spatial logic from imperfect oracles. Tool-integrated methods constrain the final computation but critically leave the VLM's planning process unconstrained, resulting in geometrically flawed plans. In this work, we propose Geometrically-Constrained Agent (GCA), a training-free agentic paradigm that resolves this gap by introducing a formal task constraint. Specifically, we strategically decouples the VLM's role into two stages. First, acting as a semantic analyst, the VLM translates the user's ambiguous query into the formal, verifiable task constraint, which defines the reference frame and objective. Second, acting as a task solver, the VLM generates and executes tool calls strictly within the deterministic bounds defined by the constraint. This geometrically-constrained reasoning strategy successfully resolve the semantic-to-geometric gap, yielding a robust and verifiable reasoning pathway for spatial reasoning. Comprehensive experiments demonstrate that GCA achieves SOTA performance on multiple spatial reasoning benchmarks, surpassing existing training-based and tool-integrated methods by ~27%. Please see our homepage at https://gca-spatial-reasoning.github.io.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning verification and validation through geometrically-constrained reasoning. The proposed Geometrically-Constrained Agent (GCA) introduces a formal task constraint to ensure deterministic and verifiable reasoning pathways, aligning closely with the query's focus on logical consistency checks, formal methods, and verification-based feedback. The decoupling of semantic analysis and task solving stages provides a robust framework for reasoning correctness and groundedness.

**Key Connections to Your Query:**
- Formal task constraints for reasoning
- Verification-based reasoning pathways
- Semantic-to-geometric gap resolution

**Potential Value:**

The researcher can gain critical insights into designing formal constraints for reasoning tasks, leveraging deterministic bounds for validation, and addressing gaps between semantic and formal reasoning. The methodology could inspire approaches for logical correctness and groundedness in chain-of-thought reasoning.

---

## Paper 20: RefineBench: Evaluating Refinement Capability of Language Models via Checklists

**Relevance Score:** 9/10

**Paper ID:** 2511.22173

**Authors:** Young-Jun Lee, Seungone Kim, Byung-Kwan Lee, Minkyeong Moon, Yechan Hwang (and 4 more)

**Institutions:** Carnegie Mellon University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.22173)
- [arXiv](https://arxiv.org/abs/2511.22173)
- [GitHub](https://github.com/RefineBench/refinebench-eval) (⭐ 13 stars)

**Abstract:**

Can language models (LMs) self-refine their own responses? This question is increasingly relevant as a wide range of real-world user interactions involve refinement requests. However, prior studies have largely tested LMs' refinement abilities on verifiable tasks such as competition math or symbolic reasoning with simplified scaffolds, whereas users often pose open-ended queries and provide varying degrees of feedback on what they desire. The recent advent of reasoning models that exhibit self-reflection patterns in their chains-of-thought further motivates this question. To analyze this, we introduce RefineBench, a benchmark of 1,000 challenging problems across 11 domains paired with a checklist-based evaluation framework. We evaluate two refinement modes: (1) guided refinement, where an LM is provided natural language feedback, and (2) self-refinement, where LMs attempt to improve without guidance. In the self-refinement setting, even frontier LMs such as Gemini 2.5 Pro and GPT-5 achieve modest baseline scores of 31.3% and 29.1%, respectively, and most models fail to consistently improve across iterations (e.g., Gemini-2.5-Pro gains only +1.8%, while DeepSeek-R1 declines by -0.1%). By contrast, in guided refinement, both proprietary LMs and large open-weight LMs (>70B) can leverage targeted feedback to refine responses to near-perfect levels within five turns. These findings suggest that frontier LMs require breakthroughs to self-refine their incorrect responses, and that RefineBench provides a valuable testbed for tracking progress.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the refinement and self-reflection capabilities of LLMs, which are central to the user's query. The introduction of RefineBench and checklist-based evaluation frameworks aligns with the need for metrics to assess reasoning correctness, logical consistency, and groundedness. The analysis of guided and self-refinement modes provides critical insights into verification-based feedback mechanisms and iterative improvement processes, which are key to enhancing reasoning validation in LLMs.

**Key Connections to Your Query:**
- Checklist-based evaluation for reasoning correctness
- Insights into guided and self-refinement for verification-based feedback
- Benchmarking refinement capabilities in LLMs

**Potential Value:**

The researcher can leverage RefineBench and its evaluation framework to develop automated metrics for logical correctness, faithfulness, and groundedness. The findings on guided and self-refinement modes could inform the design of feedback mechanisms for reasoning validation and iterative improvement.

---

## Paper 21: From Code Foundation Models to Agents and Applications: A Practical Guide to Code Intelligence

**Relevance Score:** 9/10

**Paper ID:** 2511.18538

**Authors:** Jian Yang, Xianglong Liu, Weifeng Lv, Ken Deng, Shawn Guo (and 66 more)

**Institutions:** Beihang University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.18538)
- [arXiv](https://arxiv.org/abs/2511.18538)

**Abstract:**

Large language models (LLMs) have fundamentally transformed automated software development by enabling direct translation of natural language descriptions into functional code, driving commercial adoption through tools like Github Copilot (Microsoft), Cursor (Anysphere), Trae (ByteDance), and Claude Code (Anthropic). While the field has evolved dramatically from rule-based systems to Transformer-based architectures, achieving performance improvements from single-digit to over 95\% success rates on benchmarks like HumanEval. In this work, we provide a comprehensive synthesis and practical guide (a series of analytic and probing experiments) about code LLMs, systematically examining the complete model life cycle from data curation to post-training through advanced prompting paradigms, code pre-training, supervised fine-tuning, reinforcement learning, and autonomous coding agents. We analyze the code capability of the general LLMs (GPT-4, Claude, LLaMA) and code-specialized LLMs (StarCoder, Code LLaMA, DeepSeek-Coder, and QwenCoder), critically examining the techniques, design decisions, and trade-offs. Further, we articulate the research-practice gap between academic research (e.g., benchmarks and tasks) and real-world deployment (e.g., software-related code tasks), including code correctness, security, contextual awareness of large codebases, and integration with development workflows, and map promising research directions to practical needs. Last, we conduct a series of experiments to provide a comprehensive analysis of code pre-training, supervised fine-tuning, and reinforcement learning, covering scaling law, framework selection, hyperparameter sensitivity, model architectures, and dataset comparisons.

### 🎯 Relevance Analysis

**Reasoning:**

This paper provides a comprehensive guide to code intelligence using LLMs, including analysis of code correctness, security, contextual awareness, and integration with workflows. It directly addresses aspects of reasoning correctness, verification, and validation in LLMs, particularly in the domain of code generation. The discussion on benchmarks, advanced prompting paradigms, and reinforcement learning for autonomous coding agents is highly relevant to the user's query, as these techniques can be adapted for reasoning validation and refinement. Additionally, the focus on bridging the research-practice gap aligns with the user's interest in verification-based feedback and metrics for logical correctness and faithfulness.

**Key Connections to Your Query:**
- Code correctness and validation in LLMs
- Advanced prompting paradigms for reasoning refinement
- Reinforcement learning for autonomous agents

**Potential Value:**

The researcher can gain critical insights into methods for verifying and validating reasoning in LLMs, including techniques for correctness checks, feedback loops, and refinement processes. The paper also provides practical approaches to bridging research and real-world applications, which could inspire new frameworks for reasoning validation.

---

## Paper 22: How Far Are We from Genuinely Useful Deep Research Agents?

**Relevance Score:** 9/10

**Paper ID:** 2512.01948

**Authors:** Dingling Zhang, He Zhu, Jincheng Ren, Kangqi Song, Xinran Zhou (and 13 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.01948)
- [arXiv](https://arxiv.org/abs/2512.01948)
- [GitHub](https://github.com/OPPO-PersonalAI/FINDER_DEFT) (⭐ 59 stars)

**Abstract:**

Deep Research Agents (DRAs) aim to automatically produce analyst-level reports through iterative information retrieval and synthesis. However, most existing DRAs were validated on question-answering benchmarks, while research on generating comprehensive reports remains overlooked. Worse, current benchmarks for report synthesis suffer from task complexity and subjective metrics -- this fails to reflect user demands and limits the practical utility of generated reports. To address these gaps, we present Fine-grained DEepResearch bench (FINDER), an enhanced benchmark consisting of 100 human-curated research tasks with 419 structured checklist items that standardize report structure, analytical depth, and factual grounding. Based on approximately 1,000 reports produced by mainstream DRAs, we further propose Deep rEsearch Failure Taxonomy (DEFT), the first failure taxonomy for deep research agents. DEFT contains 14 fine-grained failure modes across reasoning, retrieval, and generation, and is built upon grounded theory with human-LLM co-annotating and inter-annotator reliability validation. Our experimental findings reveal that current DRAs struggle not with task comprehension but with evidence integration, verification, and reasoning-resilient planning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning verification and validation in autonomous agents, particularly Deep Research Agents (DRAs). The introduction of the FINDER benchmark and DEFT taxonomy provides structured metrics and failure modes for reasoning, retrieval, and evidence integration, which align closely with the user's query on metrics for reasoning correctness, logical consistency, and groundedness. The taxonomy could be adapted to assess chain-of-thought reasoning and detect errors or hallucinations in LLMs. Furthermore, the paper highlights challenges in evidence integration and reasoning-resilient planning, offering insights into areas where neuro-symbolic approaches or formal methods might be applied.

**Key Connections to Your Query:**
- Failure taxonomy for reasoning validation
- Metrics for reasoning correctness and groundedness

**Potential Value:**

The researcher can leverage the DEFT taxonomy and FINDER benchmark to develop automated metrics rubrics for logical correctness and groundedness, and refine approaches for detecting reasoning errors and hallucinations in LLMs.

---

## Paper 23: Rectifying LLM Thought from Lens of Optimization

**Relevance Score:** 9/10

**Paper ID:** 2512.01925

**Authors:** Junnan Liu, Hongwei Liu, Songyang Zhang, Kai Chen

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.01925)
- [arXiv](https://arxiv.org/abs/2512.01925)
- [GitHub](https://github.com/open-compass/RePro) (⭐ 14 stars)

**Abstract:**

Recent advancements in large language models (LLMs) have been driven by their emergent reasoning capabilities, particularly through long chain-of-thought (CoT) prompting, which enables thorough exploration and deliberation. Despite these advances, long-CoT LLMs often exhibit suboptimal reasoning behaviors, such as overthinking and excessively protracted reasoning chains, which can impair performance. In this paper, we analyze reasoning processes through an optimization lens, framing CoT as a gradient descent procedure where each reasoning step constitutes an update toward problem resolution. Building on this perspective, we introduce RePro (Rectifying Process-level Reward), a novel approach to refine LLM reasoning during post-training. RePro defines a surrogate objective function to assess the optimization process underlying CoT, utilizing a dual scoring mechanism to quantify its intensity and stability. These scores are aggregated into a composite process-level reward, seamlessly integrated into reinforcement learning with verifiable rewards (RLVR) pipelines to optimize LLMs. Extensive experiments across multiple reinforcement learning algorithms and diverse LLMs, evaluated on benchmarks spanning mathematics, science, and coding, demonstrate that RePro consistently enhances reasoning performance and mitigates suboptimal reasoning behaviors.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reasoning optimization in LLMs through the lens of chain-of-thought (CoT) reasoning. The introduction of RePro (Rectifying Process-level Reward) aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The paper also explores reinforcement learning pipelines with verifiable rewards, which could be adapted for logical consistency checks and error detection in reasoning processes.

**Key Connections to Your Query:**
- Optimization-based refinement of reasoning processes
- Reinforcement learning with verifiable rewards
- Metrics for reasoning intensity and stability

**Potential Value:**

The researcher can gain insights into process-level reward mechanisms and optimization strategies for improving reasoning correctness, stability, and logical consistency in LLMs.

---

## Paper 24: ORION: Teaching Language Models to Reason Efficiently in the Language of Thought

**Relevance Score:** 9/10

**Paper ID:** 2511.22891

**Authors:** Kumar Tanmay, Kriti Aggarwal, Paul Pu Liang, Subhabrata Mukherjee

**Institutions:** Hippocratic AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.22891)
- [arXiv](https://arxiv.org/abs/2511.22891)
- [GitHub](https://github.com/Hippocratic-AI-Research/Orion) (⭐ 1 stars)

**Abstract:**

Large Reasoning Models (LRMs) achieve strong performance in mathematics, code generation, and task planning, but their reliance on long chains of verbose "thinking" tokens leads to high latency, redundancy, and incoherent reasoning paths. Inspired by the Language of Thought Hypothesis, which posits that human reasoning operates over a symbolic, compositional mental language called Mentalese, we introduce a framework that trains models to reason in a similarly compact style. Mentalese encodes abstract reasoning as ultra-compressed, structured tokens, enabling models to solve complex problems with far fewer steps. To improve both efficiency and accuracy, we propose SHORTER LENGTH PREFERENCE OPTIMIZATION (SLPO), a reinforcement learning method that rewards concise solutions that stay correct, while still allowing longer reasoning when needed. Applied to Mentalese-aligned models, SLPO yields significantly higher compression rates by enabling concise reasoning that preserves the benefits of detailed thinking without the computational overhead. Across benchmarks including AIME 2024 and 2025, MinervaMath, OlympiadBench, Math500, and AMC, our ORION models produce reasoning traces with 4-16x fewer tokens, achieve up to 5x lower inference latency, and reduce training costs by 7-9x relative to the DeepSeek R1 Distilled model, while maintaining 90-98% of its accuracy. ORION also surpasses Claude and ChatGPT-4o by up to 5% in accuracy while maintaining 2x compression. These results show that Mentalese-style compressed reasoning offers a step toward human-like cognitive efficiency, enabling real-time, cost-effective reasoning without sacrificing accuracy.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning efficiency and correctness in LLMs by introducing a framework inspired by the Language of Thought Hypothesis. The use of structured tokens (Mentalese) and reinforcement learning for concise yet accurate reasoning aligns closely with the query's focus on logical consistency checks, metrics for reasoning correctness, and verification-based feedback. The proposed SHORTER LENGTH PREFERENCE OPTIMIZATION (SLPO) method could be adapted for verifying logical correctness and optimizing reasoning paths. Additionally, the benchmarks and metrics used in the paper are valuable for assessing reasoning faithfulness and groundedness.

**Key Connections to Your Query:**
- Language of Thought Hypothesis
- Reinforcement learning for reasoning optimization
- Metrics for reasoning correctness

**Potential Value:**

The researcher can gain insights into compact reasoning frameworks, reinforcement learning techniques for reasoning refinement, and metrics for evaluating logical correctness and groundedness.

---

## Paper 25: Guided Self-Evolving LLMs with Minimal Human Supervision

**Relevance Score:** 9/10

**Paper ID:** 2512.02472

**Authors:** Wenhao Yu, Zhenwen Liang, Chengsong Huang, Kishan Panaganti, Tianqing Fang (and 2 more)

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.02472)
- [arXiv](https://arxiv.org/abs/2512.02472)

**Abstract:**

AI self-evolution has long been envisioned as a path toward superintelligence, where models autonomously acquire, refine, and internalize knowledge from their own learning experiences. Yet in practice, unguided self-evolving systems often plateau quickly or even degrade as training progresses. These failures arise from issues such as concept drift, diversity collapse, and mis-evolution, as models reinforce their own biases and converge toward low-entropy behaviors. To enable models to self-evolve in a stable and controllable manner while minimizing reliance on human supervision, we introduce R-Few, a guided Self-Play Challenger-Solver framework that incorporates lightweight human oversight through in-context grounding and mixed training. At each iteration, the Challenger samples a small set of human-labeled examples to guide synthetic question generation, while the Solver jointly trains on human and synthetic examples under an online, difficulty-based curriculum. Across math and general reasoning benchmarks, R-Few achieves consistent and iterative improvements. For example, Qwen3-8B-Base improves by +3.0 points over R-Zero on math tasks and achieves performance on par with General-Reasoner, despite the latter being trained on 20 times more human data. Ablation studies confirm the complementary contributions of grounded challenger training and curriculum-based solver training, and further analysis shows that R-Few mitigates drift, yielding more stable and controllable co-evolutionary dynamics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a framework (R-Few) for guided self-evolution in LLMs, addressing challenges such as concept drift and mis-evolution. The focus on stable and controllable self-evolution aligns with the user's interest in verification-based feedback for self-reflection and refinement. The Challenger-Solver framework, which incorporates human oversight and curriculum-based training, provides a structured approach to improving reasoning correctness and mitigating errors. The ablation studies and analysis of drift mitigation offer valuable insights for detecting and addressing invalid steps in reasoning processes.

**Key Connections to Your Query:**
- Guided self-evolution for reasoning refinement
- Mitigation of concept drift and mis-evolution
- Structured frameworks for reasoning improvement

**Potential Value:**

The researcher can learn about effective methods for iterative reasoning refinement, as well as strategies for ensuring logical consistency and stability in reasoning processes.

---

## Paper 26: C^2DLM: Causal Concept-Guided Diffusion Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2511.22146

**Authors:** Kairong Han, Nuanqiao Shan, Ziyu Zhao, Zijing Hu, Xinpeng Dong (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.22146)
- [arXiv](https://arxiv.org/abs/2511.22146)

**Abstract:**

Autoregressive (AR) language models and Diffusion Language Models (DLMs) constitute the two principal paradigms of large language models. However, both paradigms suffer from insufficient reasoning capabilities. Human reasoning inherently relies on causal knowledge and thought, which are reflected in natural language. But in the AR paradigm, language is modeled as next token prediction (a strictly left-to-right, token-by-token order), whereas natural language itself exhibits more flexible causal structures. In the DLM paradigm, the attention mechanism is fully connected, which entirely disregards causal order. To fill this gap, we propose a \textbf{C}ausal \textbf{C}oncept-Guided \textbf{D}iffusion \textbf{L}anguage \textbf{M}odel (C^2DLM). Starting from DLM's fully connected attention, C^2DLM first obtains a concept-level causal graph from the teacher model, and then explicitly guides attention to learn causal relationships between concepts. By focusing on causal relationships and avoiding interference from difficult subgoals involving causal inversion, C^2DLM improves 12\% with about 3.2 times training speedup in the COT-OrderPerturb task, and achieves an average gain of 1.31\% across six downstream reasoning tasks. More details in the repository ~https://github.com/Kairong-Han/C-2-DLM{here}.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning capabilities in large language models through causal concept-guided diffusion. The proposed C^2DLM framework explicitly incorporates causal relationships into attention mechanisms, which aligns closely with the user's query on logical consistency checks, reasoning correctness, and verification-based feedback. The use of causal graphs and improvements in reasoning tasks provide critical insights into enhancing reasoning in LLMs. Additionally, the focus on causal order and avoiding interference from subgoals resonates with the user's interest in detecting errors and invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Causal concept-guided attention mechanisms
- Improvements in reasoning tasks
- Explicit modeling of causal relationships

**Potential Value:**

The researcher can gain valuable insights into causal reasoning frameworks, attention mechanisms for logical consistency, and methods for improving reasoning correctness in LLMs.

---

## Paper 27: Gold-Medal-Level Olympiad Geometry Solving with Efficient Heuristic Auxiliary Constructions

**Relevance Score:** 9/10

**Paper ID:** 2512.00097

**Authors:** Boyan Duan, Xiao Liang, Shuai Lu, Yaoxiang Wang, Yelong Shen (and 5 more)

**Institutions:** Microsoft

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.00097)
- [arXiv](https://arxiv.org/abs/2512.00097)
- [GitHub](https://github.com/boduan1/HAGeo) (⭐ 12 stars)

**Abstract:**

Automated theorem proving in Euclidean geometry, particularly for International Mathematical Olympiad (IMO) level problems, remains a major challenge and an important research focus in Artificial Intelligence. In this paper, we present a highly efficient method for geometry theorem proving that runs entirely on CPUs without relying on neural network-based inference. Our initial study shows that a simple random strategy for adding auxiliary points can achieve silver-medal level human performance on IMO. Building on this, we propose HAGeo, a Heuristic-based method for adding Auxiliary constructions in Geometric deduction that solves 28 of 30 problems on the IMO-30 benchmark, achieving gold-medal level performance and surpassing AlphaGeometry, a competitive neural network-based approach, by a notable margin. To evaluate our method and existing approaches more comprehensively, we further construct HAGeo-409, a benchmark consisting of 409 geometry problems with human-assessed difficulty levels. Compared with the widely used IMO-30, our benchmark poses greater challenges and provides a more precise evaluation, setting a higher bar for geometry theorem proving.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses automated theorem proving, which is closely aligned with formal methods and logical consistency checks mentioned in the query. The heuristic-based approach for auxiliary constructions in geometric deduction provides a novel method for reasoning refinement and error detection. The construction of benchmarks like HAGeo-409 offers a structured way to evaluate reasoning capabilities, which could inspire the development of metrics for reasoning correctness and faithfulness in LLMs. The comparison with neural network-based approaches also provides insights into integrating symbolic and heuristic methods for reasoning validation.

**Key Connections to Your Query:**
- Automated theorem proving as a formal method for reasoning validation
- Heuristic-based refinement for reasoning correctness
- Benchmarking frameworks for evaluating reasoning capabilities

**Potential Value:**

The researcher can learn from the heuristic-based methods for reasoning refinement, explore benchmark construction for systematic evaluation, and adapt techniques for logical consistency checks and error detection in chain-of-thought reasoning.

---

## Paper 28: CodeV: Code with Images for Faithful Visual Reasoning via Tool-Aware Policy Optimization

**Relevance Score:** 9/10

**Paper ID:** 2511.19661

**Authors:** Xinhai Hou, Shaoyuan Xu, Manan Biyani, Mayan Li, Jia Liu (and 2 more)

**Institutions:** University of Michigan

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19661)
- [arXiv](https://arxiv.org/abs/2511.19661)
- [GitHub](https://github.com/renlyh/CodeV) (⭐ 5 stars)

**Abstract:**

Agentic vision-language models are increasingly trained to "think with images" by calling image operations. However, we show that high final-answer accuracy often hides unfaithful visual reasoning: models may invoke tools on irrelevant regions or ignore tool outputs entirely, yet still guess the correct answer. In this work, we first propose a faithfulness evaluation protocol that measures whether intermediate visual tool outputs (e.g., crops) actually contain the queried evidence. This reveals that recent visual agents achieve high final-answer accuracy but exhibit low rates of faithful tool-use on visual search benchmarks. We then introduce CodeV, a code-based visual agent trained with Tool-Aware Policy Optimization (TAPO). TAPO is a process-level RL framework that augments GRPO with dense rewards defined directly on visual tool inputs and outputs, rather than on chain-of-thought tokens, making supervision easier to verify and less susceptible to reward hacking. CodeV represents visual tools as executable Python code, and TAPO assigns step-wise rewards based solely on the question and tool output, encouraging both necessary and evidence-consistent tool use. In a two-stage SFT+RL pipeline, CodeV achieves competitive or superior accuracy while substantially increasing faithful tool-use rates on related visual search benchmarks. Beyond visual search, CodeV attains strong performance on a range of multimodal reasoning and math benchmarks, suggesting that explicitly supervising intermediate tool behavior is crucial for building trustworthy, agentic visual reasoning systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses faithfulness and reasoning correctness in multimodal agents. The proposed Tool-Aware Policy Optimization (TAPO) framework and faithfulness evaluation protocol align closely with the query's focus on verification and validation of reasoning. The use of dense rewards based on tool inputs and outputs provides a concrete methodology for ensuring logical consistency and detecting errors in reasoning processes. Furthermore, the paper's emphasis on process-level supervision and step-wise rewards offers actionable insights for designing verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Faithfulness evaluation protocol
- Tool-Aware Policy Optimization (TAPO)
- Dense rewards for reasoning correctness

**Potential Value:**

The researcher can leverage the TAPO framework and faithfulness evaluation protocol to develop metrics for reasoning correctness and groundedness. The paper provides a strong foundation for designing verification-based feedback systems and refining reasoning processes in autonomous agents.

---

## Paper 29: PretrainZero: Reinforcement Active Pretraining

**Relevance Score:** 9/10

**Paper ID:** 2512.03442

**Authors:** Xingrun Xing, Zhiyuan Fan, Jie Lou, Guoqi Li, Jiajun Zhang (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.03442)
- [arXiv](https://arxiv.org/abs/2512.03442)

**Abstract:**

Mimicking human behavior to actively learning from general experience and achieve artificial general intelligence has always been a human dream. Recent reinforcement learning (RL) based large-thinking models demonstrate impressive expert-level abilities, i.e., software and math, but still rely heavily on verifiable rewards in specific domains, placing a significant bottleneck to extend the performance boundary of general reasoning capabilities. In this work, we propose PretrainZero, a reinforcement active learning framework built on the pretraining corpus to extend RL from domain-specific post-training to general pretraining. PretrainZero features the following characteristics: 1) Active pretraining: inspired by the active learning ability of humans, PretrainZero learns a unified reasoning policy to actively identify reasonable and informative contents from pretraining corpus, and reason to predict these contents by RL. 2) Self-supervised learning: without any verifiable labels, pretrained reward models, or supervised fine-tuning, we directly pretrain reasoners from 3 to 30B base models on the general Wikipedia corpus using RL, significantly breaking the verification data-wall for general reasoning. 3) Verification scaling: by tackling increasingly challenging masked spans, PretrainZero substantially enhances the general reasoning abilities of pretrained base models. In reinforcement pretraining, PretrainZero improves Qwen3-4B-Base for 8.43, 5.96 and 10.60 on MMLU-Pro, SuperGPQA and math average benchmarks. In post-training, the pretrained models can also serve as reasoning foundation models for downstream RLVR tasks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses general reasoning capabilities and verification scaling in LLMs through reinforcement active pretraining. The proposed PretrainZero framework introduces methods for self-supervised learning and reasoning policy development, which align closely with the query's focus on verification-based feedback and refinement. The framework's ability to tackle increasingly challenging masked spans and enhance reasoning abilities without verifiable labels or supervised fine-tuning is particularly valuable for exploring automated metrics rubrics for logical correctness and faithfulness. The emphasis on reinforcement learning for reasoning refinement and scaling verification aligns strongly with the user's research query.

**Key Connections to Your Query:**
- Reinforcement active pretraining for reasoning refinement
- Self-supervised learning without verifiable labels
- Verification scaling for general reasoning

**Potential Value:**

The researcher can leverage the PretrainZero framework's methods for developing reasoning policies and scaling verification to design systems that incorporate verification-based feedback for self-reflection and refinement. The approach to tackling masked spans could inspire new metrics for logical correctness and faithfulness.

---

## Paper 30: SkillFactory: Self-Distillation For Learning Cognitive Behaviors

**Relevance Score:** 9/10

**Paper ID:** 2512.04072

**Authors:** Zayne Sprague, Jack Lu, Manya Wadhwa, Sedrick Keh, Mengye Ren (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.04072)
- [arXiv](https://arxiv.org/abs/2512.04072)
- [GitHub](https://github.com/Zayne-sprague/SkillFactory) (⭐ 7 stars)

**Abstract:**

Reasoning models leveraging long chains of thought employ various cognitive skills, such as verification of their answers, backtracking, retrying by an alternate method, and more. Previous work has shown that when a base language model exhibits these skills, training that model further with reinforcement learning (RL) can learn to leverage them. How can we get models to leverage skills that aren't exhibited by base models? Our work, SkillFactory, is a method for fine-tuning models to roughly learn these skills during a supervised fine-tuning (SFT) stage prior to RL. Our approach does not rely on distillation from a stronger model, but instead uses samples from the model itself, rearranged to provide training data in the format of those skills. These "silver" SFT traces may be imperfect, but are nevertheless effective for priming a model to acquire skills during RL. Our evaluation shows that (1) starting from SkillFactory SFT initialization helps a model to generalize to harder variants of a task post-RL, despite lower performance pre-RL; (2) cognitive skills are indeed used by the model; (3) RLed SkillFactory models are more robust to regression on out-of-domain tasks than RLed base models. Our work suggests that inductive biases learned prior to RL help models learn robust cognitive skill use.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses the learning and leveraging of cognitive skills, such as verification, backtracking, and retrying, in reasoning models. The SkillFactory methodology aligns with the query's focus on verification-based feedback and refinement, as it uses self-distillation and supervised fine-tuning to prime models for robust cognitive skill use. The paper also highlights the importance of inductive biases and their role in learning logical reasoning behaviors, which could inspire new approaches for autoformalization of chain-of-thought reasoning and detecting errors or invalid steps.

**Key Connections to Your Query:**
- Learning cognitive skills for reasoning
- Verification-based feedback mechanisms
- Inductive biases for logical reasoning

**Potential Value:**

The researcher can adapt the SkillFactory methodology for training models to detect and correct reasoning errors, and explore its implications for autoformalization and self-reflection in reasoning tasks.

---

## Paper 31: ARM-Thinker: Reinforcing Multimodal Generative Reward Models with Agentic Tool Use and Visual Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.05111

**Authors:** Shengyuan Ding, Xinyu Fang, Ziyu Liu, Yuhang Zang, Yuhang Cao (and 8 more)

**Institutions:** Intern Large Models

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.05111)
- [arXiv](https://arxiv.org/abs/2512.05111)
- [GitHub](https://github.com/InternLM/ARM-Thinker) (⭐ 73 stars)

**Abstract:**

Reward models are critical for aligning vision-language systems with human preferences, yet current approaches suffer from hallucination, weak visual grounding, and an inability to use tools for verification, limiting their reliability on complex multimodal reasoning tasks. We present ARM-Thinker, an A}gentic multimodal Reward Model that autonomously invokes external tools (e.g., image cropping, doc page retrieval) to ground judgments in verifiable evidence, replacing static, non-interactive reward scoring. This enables the model to verify fine-grained visual details, cross-reference multi-page evidence, and validate reasoning claims, which are capabilities absent in existing reward models. We train ARM-Thinker with multi-stage reinforcement learning, jointly optimizing tool-calling decisions and judgment accuracy. To evaluate agentic reward modeling, we introduce ARMBench-VL, comprising three benchmarks that assess fine-grained visual grounding (image-level tools), multi-page document understanding (retrieval tools), and instruction following (text-level verification). ARM-Thinker achieves +16.2% average improvement on reward modeling benchmarks, +9.6% on tool-use tasks, and outperforms baselines on multimodal math and logical reasoning benchmarks. Our results demonstrate that agentic capabilities significantly enhance both accuracy and interpretability of reward models.

### 🎯 Relevance Analysis

**Reasoning:**

ARM-Thinker is highly relevant to the query as it directly addresses issues of hallucination, logical consistency, and reasoning verification in multimodal systems. The paper introduces agentic tool use for grounding judgments in verifiable evidence and employs reinforcement learning to optimize reasoning accuracy and interpretability. These approaches align closely with the user's interest in neuro-symbolic methods, formal verification, and metrics for reasoning correctness. Additionally, ARM-Thinker's benchmarks and tool-use tasks provide concrete frameworks for evaluating reasoning validity and detecting errors.

**Key Connections to Your Query:**
- Agentic tool use for reasoning verification
- Reinforcement learning for optimizing reasoning accuracy
- Benchmarks for evaluating reasoning correctness and error detection

**Potential Value:**

The researcher could leverage ARM-Thinker's methods for grounding reasoning in verifiable evidence, its reinforcement learning approach for improving logical consistency, and its benchmarks for assessing reasoning validity and detecting hallucinations or invalid steps.

---

## Paper 32: On GRPO Collapse in Search-R1: The Lazy Likelihood-Displacement Death Spiral

**Relevance Score:** 9/10

**Paper ID:** 2512.04220

**Authors:** Wenlong Deng, Yushu Li, Boying Gong, Yi Ren, Christos Thrampoulidis (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.04220)
- [arXiv](https://arxiv.org/abs/2512.04220)

**Abstract:**

Tool-integrated (TI) reinforcement learning (RL) enables large language models (LLMs) to perform multi-step reasoning by interacting with external tools such as search engines and retrievers. Group Relative Policy Optimization (GRPO), exemplified by the recent Search-R1, offers fast convergence and a value-free formulation that makes it appealing for this setting, yet consistently suffers from training collapse. We identify Lazy Likelihood Displacement (LLD), a systematic reduction or stagnation in the likelihood of both correct and incorrect responses, as the core mechanism driving this failure. LLD emerges early and triggers a self-reinforcing LLD Death Spiral, where declining likelihood leads to low-confidence responses, inflating gradients, and ultimately causing collapse. We empirically characterize this process across models on a Search-R1-style, search-integrated question answering task, revealing a consistent three-phase trajectory: early stagnation, steady decay, and accelerated collapse. To address this, we propose a lightweight likelihood-preserving regularization LLDS for GRPO that activates only when a trajectory's likelihood decreases, and regularizes only the tokens responsible. This fine-grained structure mitigates LLD with minimal interference to optimization. Across seven open-domain and multi-hop QA benchmarks, our method stabilizes training, prevents gradient explosion, and yields substantial performance improvements, including +37.8% gains on Qwen2.5-3B and +32.0% gains on Qwen2.5-7B. Our results establish LLD as a fundamental bottleneck in GRPO-based TIRL and provide a practical path toward stable, scalable training of tool-integrated LLM.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning processes in LLMs, particularly in multi-step reasoning tasks using reinforcement learning and external tools. The identification of Lazy Likelihood Displacement (LLD) and the proposed likelihood-preserving regularization (LLDS) offer valuable insights into stabilizing reasoning processes and preventing collapse. The empirical characterization of failure mechanisms and the structured regularization approach align closely with the user's query on verification-based feedback, metrics for reasoning correctness, and self-reflection/refinement in reasoning tasks.

**Key Connections to Your Query:**
- Multi-step reasoning in LLMs
- Mechanisms for stabilizing reasoning processes
- Metrics for reasoning correctness

**Potential Value:**

The researcher can leverage the insights into failure mechanisms, regularization techniques, and empirical benchmarks to develop robust methods for reasoning verification and validation in LLMs and autonomous agents.

---

## Paper 33: REFLEX: Self-Refining Explainable Fact-Checking via Disentangling Truth into Style and Substance

**Relevance Score:** 9/10

**Paper ID:** 2511.20233

**Authors:** Chuyi Kong, Gao Wei, Jing Ma, Hongzhan Lin, Yaxin Fan

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.20233)
- [arXiv](https://arxiv.org/abs/2511.20233)

**Abstract:**

The prevalence of misinformation on social media threatens public trust, demanding automated fact-checking systems that provide accurate verdicts with interpretable explanations. However, existing large language model-based (LLM-based) approaches often rely heavily on external knowledge sources, introducing substantial latency and even hallucinations that undermine reliability, interpretability, and responsiveness, which is crucial for real-time use. To address these challenges, we propose REason-guided Fact-checking with Latent EXplanations REFLEX paradigm, a plug-and-play, self-refining paradigm that leverages the internal knowledge in backbone model to improve both verdict accuracy and explanation quality. REFLEX reformulates fact-checking as a role-play dialogue and jointly trains verdict prediction and explanation generation. It adaptively extracts contrastive activation pairs between the backbone model and its fine-tuned variant to construct steering vectors that disentangle truth into style and substance naturally. These activation-level signals guide inference and suppress noisy explanations, enabling more faithful and efficient reasoning. Experiments on real-world datasets show that REFLEX outperforms previous methods that steer toward a single truth direction and underscores the challenge traditional approaches face when handling the subtle, human-unknown truth in fact-checking tasks. Remarkably, with only 465 self-refined training samples, RELFEX achieves state-of-the-art performance. Furthermore, models trained with explanatory objectives can effectively guide those without them, yielding up to a 7.57% improvement, highlighting that internal explanation signals play a dual role in both interpreting and enhancing factual reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning correctness and faithfulness in LLMs through the REFLEX paradigm, which focuses on self-refining explainable fact-checking. The use of activation-level signals to guide inference and suppress noisy explanations aligns closely with the user's interest in verification-based feedback, logical consistency checks, and metrics for reasoning correctness. The disentangling of truth into style and substance provides a novel methodological approach that could inspire neuro-symbolic reasoning frameworks.

**Key Connections to Your Query:**
- Self-refining paradigm for reasoning verification
- Disentangling truth into style and substance
- Metrics for reasoning correctness and faithfulness

**Potential Value:**

The researcher can gain insights into adaptive reasoning refinement, activation-level signal extraction, and the disentangling of truth components, which could be applied to neuro-symbolic approaches and verification-based feedback mechanisms.

---

## Paper 34: Native Parallel Reasoner: Reasoning in Parallelism via Self-Distilled Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2512.07461

**Authors:** Tong Wu, Yang Liu, Jun Bai, Zixia Jia, Shuyi Zhang (and 4 more)

**Institutions:** Beijing Institute for General Artificial Intelligence

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.07461)
- [arXiv](https://arxiv.org/abs/2512.07461)
- [GitHub](https://github.com/bigai-nlco/Native-Parallel-Reasoner) (⭐ 94 stars)

**Abstract:**

We introduce Native Parallel Reasoner (NPR), a teacher-free framework that enables Large Language Models (LLMs) to self-evolve genuine parallel reasoning capabilities. NPR transforms the model from sequential emulation to native parallel cognition through three key innovations: 1) a self-distilled progressive training paradigm that transitions from ``cold-start'' format discovery to strict topological constraints without external supervision; 2) a novel Parallel-Aware Policy Optimization (PAPO) algorithm that optimizes branching policies directly within the execution graph, allowing the model to learn adaptive decomposition via trial and error; and 3) a robust NPR Engine that refactors memory management and flow control of SGLang to enable stable, large-scale parallel RL training. Across eight reasoning benchmarks, NPR trained on Qwen3-4B achieves performance gains of up to 24.5% and inference speedups up to 4.6x. Unlike prior baselines that often fall back to autoregressive decoding, NPR demonstrates 100% genuine parallel execution, establishing a new standard for self-evolving, efficient, and scalable agentic reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs, introducing a framework for parallel reasoning via self-distilled reinforcement learning. The innovations in progressive training, parallel-aware policy optimization, and stable large-scale RL training are closely aligned with the user's query on verification and validation of reasoning, as well as error detection in chain-of-thought processes. The focus on adaptive decomposition and trial-and-error learning offers valuable insights into scalable reasoning validation and refinement methods.

**Key Connections to Your Query:**
- Self-distilled progressive training for reasoning validation
- Parallel-aware policy optimization for adaptive decomposition
- Scalable RL training for reasoning refinement

**Potential Value:**

The researcher can leverage the methodologies and framework proposed in this paper to develop scalable approaches for reasoning validation, error detection, and refinement in LLMs and autonomous agents.

---

## Paper 35: DoVer: Intervention-Driven Auto Debugging for LLM Multi-Agent Systems

**Relevance Score:** 9/10

**Paper ID:** 2512.06749

**Authors:** Ming Ma, Jue Zhang, Fangkai Yang, Yu Kang, Qingwei Lin (and 2 more)

**Institutions:** Microsoft

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.06749)
- [arXiv](https://arxiv.org/abs/2512.06749)

**Abstract:**

Large language model (LLM)-based multi-agent systems are challenging to debug because failures often arise from long, branching interaction traces. The prevailing practice is to leverage LLMs for log-based failure localization, attributing errors to a specific agent and step. However, this paradigm has two key limitations: (i) log-only debugging lacks validation, producing untested hypotheses, and (ii) single-step or single-agent attribution is often ill-posed, as we find that multiple distinct interventions can independently repair the failed task. To address the first limitation, we introduce DoVer, an intervention-driven debugging framework, which augments hypothesis generation with active verification through targeted interventions (e.g., editing messages, altering plans). For the second limitation, rather than evaluating on attribution accuracy, we focus on measuring whether the system resolves the failure or makes quantifiable progress toward task success, reflecting a more outcome-oriented view of debugging. Within the Magnetic-One agent framework, on the datasets derived from GAIA and AssistantBench, DoVer flips 18-28% of failed trials into successes, achieves up to 16% milestone progress, and validates or refutes 30-60% of failure hypotheses. DoVer also performs effectively on a different dataset (GSMPlus) and agent framework (AG2), where it recovers 49% of failed trials. These results highlight intervention as a practical mechanism for improving reliability in agentic systems and open opportunities for more robust, scalable debugging methods for LLM-based multi-agent systems. Project website and code will be available at https://aka.ms/DoVer.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses debugging and validation in LLM-based multi-agent systems, which aligns closely with the user's query. The intervention-driven debugging framework introduced in the paper provides a practical mechanism for verifying reasoning correctness and resolving errors in multi-agent systems. The focus on active verification through interventions and outcome-oriented debugging offers valuable methodological insights for improving reliability and detecting errors or invalid steps in reasoning processes. Additionally, the paper's emphasis on hypothesis validation and milestone progress aligns with the user's interest in verification-based feedback and refinement.

**Key Connections to Your Query:**
- Intervention-driven debugging for validation
- Outcome-oriented reasoning correctness
- Verification-based feedback mechanisms

**Potential Value:**

The researcher can gain insights into intervention-driven debugging methods, practical frameworks for reasoning validation, and approaches for improving reliability in LLM-based systems.

---

## Paper 36: Decouple to Generalize: Context-First Self-Evolving Learning for Data-Scarce Vision-Language Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.06835

**Authors:** Tingyu Li, Zheng Sun, Jingxuan Wei, Siyuan Li, Conghui He (and 2 more)

**Institutions:** odl-raiser

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.06835)
- [arXiv](https://arxiv.org/abs/2512.06835)

**Abstract:**

Recent vision-language models (VLMs) achieve remarkable reasoning through reinforcement learning (RL), which provides a feasible solution for realizing continuous self-evolving large vision-language models (LVLMs) in the era of experience. However, RL for VLMs requires abundant high-quality multimodal data, especially challenging in specialized domains like chemistry, earth sciences, and multimodal mathematics. Existing strategies such as synthetic data and self-rewarding mechanisms suffer from limited distributions and alignment difficulties, ultimately causing reward hacking: models exploit high-reward patterns, collapsing policy entropy and destabilizing training. We propose DoGe (Decouple to Generalize), a dual-decoupling framework that guides models to first learn from context rather than problem solving by refocusing on the problem context scenarios overlooked by synthetic data methods. By decoupling learning process into dual components (Thinker and Solver), we reasonably quantify the reward signals of this process and propose a two-stage RL post-training approach from freely exploring context to practically solving tasks. Second, to increase the diversity of training data, DoGe constructs an evolving curriculum learning pipeline: an expanded native domain knowledge corpus and an iteratively evolving seed problems pool. Experiments show that our method consistently outperforms the baseline across various benchmarks, providing a scalable pathway for realizing self-evolving LVLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning and self-evolving learning in vision-language models (VLMs), proposing a dual-decoupling framework (DoGe) that separates context learning from problem solving. It introduces methods for quantifying reward signals and evolving curriculum learning, which are highly relevant to the user's query on verification-based feedback and metrics for reasoning correctness. The iterative learning pipeline and reward quantification mechanisms could be adapted for logical correctness, faithfulness, and groundedness metrics in LLMs or neuro-symbolic systems.

**Key Connections to Your Query:**
- Dual-decoupling framework for reasoning validation
- Quantification of reward signals for logical correctness
- Iterative curriculum learning for refinement

**Potential Value:**

The researcher could leverage DoGe's framework to design self-reflection mechanisms, automated metrics rubrics, and iterative refinement processes for reasoning validation in LLMs and autonomous agents.

---

## Paper 37: Towards a Science of Scaling Agent Systems

**Relevance Score:** 9/10

**Paper ID:** 2512.08296

**Authors:** Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall (and 14 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.08296)
- [arXiv](https://arxiv.org/abs/2512.08296)

**Abstract:**

Agents, language model (LM)-based systems that are capable of reasoning, planning, and acting are becoming the dominant paradigm for real-world AI applications. Despite this widespread adoption, the principles that determine their performance remain underexplored, leaving practitioners to rely on heuristics rather than principled design choices. We address this gap by deriving quantitative scaling principles for agent systems. We evaluate this across four diverse benchmarks: Finance-Agent, BrowseComp-Plus, PlanCraft, and Workbench. Using five canonical architectures (Single, Independent, Centralized, Decentralized, Hybrid) instantiated across three LLM families, we perform a controlled evaluation spanning 180 configurations with standardized tools and token budgets. We derive a predictive model using empirical coordination metrics, including efficiency, overhead, error amplification, and redundancy, that achieves cross-validated R^2=0.513. We identify three dominant effects: (1) a tool-coordination trade-off: under fixed computational budgets, tool-heavy tasks suffer disproportionately from multi-agent overhead. (2) a capability saturation: coordination yields diminishing or negative returns (beta=-0.408, p<0.001) once single-agent baselines exceed ~45%. (3) topology-dependent error amplification: independent agents amplify errors 17.2x through unchecked propagation, while centralized coordination contains this to 4.4x. Centralized coordination improves performance by 80.9% on parallelizable tasks like financial reasoning, while decentralized coordination excels on dynamic web navigation (+9.2% vs. +0.2%). Yet for sequential reasoning tasks, all multi-agent variants degraded performance by 39-70%. The framework predicts the optimal coordination strategy for 87% of held-out configurations, providing a predictive principle of agentic scaling based on measurable task properties.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly explores reasoning, planning, and acting in agent systems based on LLMs. It investigates error amplification, coordination metrics, and performance principles, which align closely with the user's interest in verification and validation of reasoning, logical consistency checks, and metrics for reasoning correctness. The identification of topology-dependent error amplification and capability saturation provides critical insights into how reasoning errors propagate and how they might be mitigated.

**Key Connections to Your Query:**
- Error amplification in agent systems
- Coordination metrics for reasoning correctness
- Scaling principles for agent systems

**Potential Value:**

The researcher can gain valuable insights into error propagation mechanisms, coordination trade-offs, and performance scaling principles, which could inform the development of verification-based feedback systems and automated metrics rubrics for logical correctness and groundedness.

---

## Paper 38: BEAVER: An Efficient Deterministic LLM Verifier

**Relevance Score:** 9/10

**Paper ID:** 2512.05439

**Authors:** Tarun Suresh, Nalin Wadhwa, Debangshu Banerjee, Gagandeep Singh

**Institutions:** University of Illinois at Urbana-Champaign

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.05439)
- [arXiv](https://arxiv.org/abs/2512.05439)

**Abstract:**

As large language models (LLMs) transition from research prototypes to production systems, practitioners often need reliable methods to verify that model outputs satisfy required constraints. While sampling-based estimates provide an intuition of model behavior, they offer no sound guarantees. We present BEAVER, the first practical framework for computing deterministic, sound probability bounds on LLM constraint satisfaction. Given any prefix-closed semantic constraint, BEAVER systematically explores the generation space using novel token trie and frontier data structures, maintaining provably sound bounds at every iteration. We formalize the verification problem, prove soundness of our approach, and evaluate BEAVER on correctness verification, privacy verification and secure code generation tasks across multiple state of the art LLMs. BEAVER achieves 6 to 8 times tighter probability bounds and identifies 3 to 4 times more high risk instances compared to baseline methods under identical computational budgets, enabling precise characterization and risk assessment that loose bounds or empirical evaluation cannot provide.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces BEAVER, a deterministic framework for verifying LLM outputs against semantic constraints. The focus on deterministic, sound probability bounds for constraint satisfaction directly aligns with the user's interest in formal methods, logical consistency checks, and verification-based feedback. The token trie and frontier data structures proposed in the paper provide innovative approaches for systematically exploring generation spaces, which could be adapted for verifying reasoning correctness and detecting invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Deterministic verification of LLM outputs against semantic constraints
- Novel token trie and frontier data structures for systematic exploration
- Application to correctness verification and risk assessment

**Potential Value:**

The researcher can learn from the formalization of the verification problem and adapt the deterministic methods and data structures proposed in the paper to enhance reasoning correctness and error detection in LLMs and autonomous agents.

---

## Paper 39: State over Tokens: Characterizing the Role of Reasoning Tokens

**Relevance Score:** 9/10

**Paper ID:** 2512.12777

**Authors:** Mosh Levy, Zohar Elyoseph, Shauli Ravfogel, Yoav Goldberg

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.12777)
- [arXiv](https://arxiv.org/abs/2512.12777)

**Abstract:**

Large Language Models (LLMs) can generate reasoning tokens before their final answer to boost performance on complex tasks. While these sequences seem like human thought processes, empirical evidence reveals that they are not a faithful explanation of the model's actual reasoning process. To address this gap between appearance and function, we introduce the State over Tokens (SoT) conceptual framework. SoT reframes reasoning tokens not as a linguistic narrative, but as an externalized computational state -- the sole persistent information carrier across the model's stateless generation cycles. This explains how the tokens can drive correct reasoning without being a faithful explanation when read as text and surfaces previously overlooked research questions on these tokens. We argue that to truly understand the process that LLMs do, research must move beyond reading the reasoning tokens as text and focus on decoding them as state.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces the 'State over Tokens' (SoT) conceptual framework, which reframes reasoning tokens as computational states rather than linguistic narratives. This aligns closely with the user's query on verifying and validating reasoning in LLMs, particularly in understanding and improving chain-of-thought reasoning. The paper highlights the gap between the appearance of reasoning tokens and their actual function, which is critical for detecting errors, hallucinations, and invalid steps in reasoning. The SoT framework could inspire new approaches for autoformalization, logical consistency checks, and verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Conceptual framework for reasoning tokens
- Decoding reasoning tokens as computational states
- Insights into chain-of-thought reasoning validation

**Potential Value:**

The researcher could use the SoT framework to develop methods for verifying reasoning correctness and detecting invalid steps in chain-of-thought reasoning. It also provides a foundation for exploring metrics and feedback mechanisms for reasoning refinement.

---

## Paper 40: MMGR: Multi-Modal Generative Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.14691

**Authors:** Zefan Cai, Haoyi Qiu, Tianyi Ma, Haozhe Zhao, Gengze Zhou (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.14691)
- [arXiv](https://arxiv.org/abs/2512.14691)

**Abstract:**

Video foundation models generate visually realistic and temporally coherent content, but their reliability as world simulators depends on whether they capture physical, logical, and spatial constraints. Existing metrics such as Frechet Video Distance (FVD) emphasize perceptual quality and overlook reasoning failures, including violations of causality, physics, and global consistency. We introduce MMGR (Multi-Modal Generative Reasoning Evaluation and Benchmark), a principled evaluation framework based on five reasoning abilities: Physical, Logical, 3D Spatial, 2D Spatial, and Temporal. MMGR evaluates generative reasoning across three domains: Abstract Reasoning (ARC-AGI, Sudoku), Embodied Navigation (real-world 3D navigation and localization), and Physical Commonsense (sports and compositional interactions). MMGR applies fine-grained metrics that require holistic correctness across both video and image generation. We benchmark leading video models (Veo-3, Sora-2, Wan-2.2) and image models (Nano-banana, Nano-banana Pro, GPT-4o-image, Qwen-image), revealing strong performance gaps across domains. Models show moderate success on Physical Commonsense tasks but perform poorly on Abstract Reasoning (below 10 percent accuracy on ARC-AGI) and struggle with long-horizon spatial planning in embodied settings. Our analysis highlights key limitations in current models, including overreliance on perceptual data, weak global state consistency, and objectives that reward visual plausibility over causal correctness. MMGR offers a unified diagnostic benchmark and a path toward reasoning-aware generative world models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces MMGR, a framework for evaluating reasoning abilities in generative models across multiple domains, including logical consistency, physical commonsense, and spatial reasoning. It directly aligns with the query's focus on metrics for reasoning correctness, logical consistency checks, and detecting errors or invalid steps in reasoning. The fine-grained metrics and analysis of reasoning failures provide critical insights into evaluating and improving reasoning in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Evaluation of logical consistency
- Metrics for reasoning correctness
- Detection of reasoning failures

**Potential Value:**

The researcher can leverage the MMGR framework and metrics to develop robust evaluation methods for reasoning in LLMs and autonomous agents. The paper also highlights limitations in current models, which could inform future research directions.

---

## Paper 41: Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models

**Relevance Score:** 9/10

**Paper ID:** 2512.13607

**Authors:** Boxin Wang, Chankyu Lee, Nayeon Lee, Sheng-Chieh Lin, Wenliang Dai (and 7 more)

**Institutions:** NVIDIA

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.13607)
- [arXiv](https://arxiv.org/abs/2512.13607)

**Abstract:**

Building general-purpose reasoning models with reinforcement learning (RL) entails substantial cross-domain heterogeneity, including large variation in inference-time response lengths and verification latency. Such variability complicates the RL infrastructure, slows training, and makes training curriculum (e.g., response length extension) and hyperparameter selection challenging. In this work, we propose cascaded domain-wise reinforcement learning (Cascade RL) to develop general-purpose reasoning models, Nemotron-Cascade, capable of operating in both instruct and deep thinking modes. Departing from conventional approaches that blend heterogeneous prompts from different domains, Cascade RL orchestrates sequential, domain-wise RL, reducing engineering complexity and delivering state-of-the-art performance across a wide range of benchmarks. Notably, RLHF for alignment, when used as a pre-step, boosts the model's reasoning ability far beyond mere preference optimization, and subsequent domain-wise RLVR stages rarely degrade the benchmark performance attained in earlier domains and may even improve it (see an illustration in Figure 1). Our 14B model, after RL, outperforms its SFT teacher, DeepSeek-R1-0528, on LiveCodeBench v5/v6/Pro and achieves silver-medal performance in the 2025 International Olympiad in Informatics (IOI). We transparently share our training and data recipes.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses general-purpose reasoning models and introduces cascaded domain-wise reinforcement learning (Cascade RL) for improving reasoning capabilities. The focus on verification latency and domain-wise reinforcement learning aligns closely with the user's query on verification and validation of reasoning. The insights into RLHF (Reinforcement Learning with Human Feedback) for alignment and domain-wise RLVR (Reinforcement Learning for Verification and Refinement) stages provide valuable methodologies for improving reasoning correctness and logical consistency. Additionally, the paper discusses challenges in reasoning infrastructure and curriculum design, which could inform approaches for refining reasoning processes in LLMs.

**Key Connections to Your Query:**
- Domain-wise reinforcement learning for reasoning refinement
- RLHF for alignment and reasoning improvement
- Verification latency considerations

**Potential Value:**

The researcher can gain critical insights into reinforcement learning techniques for reasoning refinement, methods for addressing verification latency, and strategies for improving logical consistency and correctness in reasoning models.

---

## Paper 42: Differentiable Evolutionary Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2512.13399

**Authors:** Sitao Cheng, Tianle Li, Xuhan Huang, Xunjian Yin, Difan Zou

**Institutions:** DERL_Group

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.13399)
- [arXiv](https://arxiv.org/abs/2512.13399)
- [GitHub](https://github.com/sitaocheng/DERL) (⭐ 15 stars)

**Abstract:**

The design of effective reward functions presents a central and often arduous challenge in reinforcement learning (RL), particularly when developing autonomous agents for complex reasoning tasks. While automated reward optimization approaches exist, they typically rely on derivative-free evolutionary heuristics that treat the reward function as a black box, failing to capture the causal relationship between reward structure and task performance. To bridge this gap, we propose Differentiable Evolutionary Reinforcement Learning (DERL), a bilevel framework that enables the autonomous discovery of optimal reward signals. In DERL, a Meta-Optimizer evolves a reward function (i.e., Meta-Reward) by composing structured atomic primitives, guiding the training of an inner-loop policy. Crucially, unlike previous evolution, DERL is differentiable in its metaoptimization: it treats the inner-loop validation performance as a signal to update the Meta-Optimizer via reinforcement learning. This allows DERL to approximate the "meta-gradient" of task success, progressively learning to generate denser and more actionable feedback. We validate DERL across three distinct domains: robotic agent (ALFWorld), scientific simulation (ScienceWorld), and mathematical reasoning (GSM8k, MATH). Experimental results show that DERL achieves state-of-the-art performance on ALFWorld and ScienceWorld, significantly outperforming methods relying on heuristic rewards, especially in out-of-distribution scenarios. Analysis of the evolutionary trajectory demonstrates that DERL successfully captures the intrinsic structure of tasks, enabling selfimproving agent alignment without human intervention.

### 🎯 Relevance Analysis

**Reasoning:**

The Differentiable Evolutionary Reinforcement Learning (DERL) paper is highly relevant as it explicitly addresses reasoning tasks, including mathematical reasoning, and introduces a bilevel framework for optimizing reward signals. The focus on structured atomic primitives and meta-gradients aligns with the query's interest in formal methods and verification-based feedback for refinement. The application of DERL to mathematical reasoning tasks suggests strong potential for adapting its techniques to logical consistency checks and error detection in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Optimization of reward signals for reasoning tasks
- Application to mathematical reasoning
- Structured atomic primitives for formal methods

**Potential Value:**

The researcher can explore DERL's bilevel framework to develop automated metrics for logical correctness and groundedness, and adapt its meta-optimization techniques for detecting errors and invalid steps in reasoning processes.

---

## Paper 43: EVOLVE-VLA: Test-Time Training from Environment Feedback for Vision-Language-Action Models

**Relevance Score:** 9/10

**Paper ID:** 2512.14666

**Authors:** Zechen Bai, Chen Gao, Mike Zheng Shou

**Institutions:** Show Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.14666)
- [arXiv](https://arxiv.org/abs/2512.14666)
- [GitHub](https://github.com/showlab/EVOLVE-VLA) (⭐ 57 stars)

**Abstract:**

Achieving truly adaptive embodied intelligence requires agents that learn not just by imitating static demonstrations, but by continuously improving through environmental interaction, which is akin to how humans master skills through practice. Vision-Language-Action (VLA) models have advanced robotic manipulation by leveraging large language models, yet remain fundamentally limited by Supervised Finetuning (SFT): requiring hundreds of demonstrations per task, rigidly memorizing trajectories, and failing to adapt when deployment conditions deviate from training. We introduce EVOLVE-VLA, a test-time training framework enabling VLAs to continuously adapt through environment interaction with minimal or zero task-specific demonstrations. The key technical challenge is replacing oracle reward signals (unavailable at test time) with autonomous feedback. We address this through a learned progress estimator providing dense feedback, and critically, we design our framework to ``tame'' this inherently noisy signal via two mechanisms: (1) an accumulative progress estimation mechanism smoothing noisy point-wise estimates, and (2) a progressive horizon extension strategy enabling gradual policy evolution. EVOLVE-VLA achieves substantial gains: +8.6\% on long-horizon tasks, +22.0\% in 1-shot learning, and enables cross-task generalization -- achieving 20.8\% success on unseen tasks without task-specific demonstrations training (vs. 0\% for pure SFT). Qualitative analysis reveals emergent capabilities absent in demonstrations, including error recovery and novel strategies. This work represents a critical step toward VLAs that truly learn and adapt, moving beyond static imitation toward continuous self-improvements.

### 🎯 Relevance Analysis

**Reasoning:**

EVOLVE-VLA introduces a test-time training framework for Vision-Language-Action models that adapts through environmental feedback, which aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The use of a learned progress estimator to provide autonomous feedback and mechanisms to smooth noisy signals are directly relevant to detecting errors, invalid steps, and improving reasoning correctness. The framework's ability to adapt policies progressively and generalize to unseen tasks resonates with the user's focus on refining reasoning and improving groundedness in autonomous agents.

**Key Connections to Your Query:**
- Verification-based feedback for self-reflection
- Mechanisms for smoothing noisy feedback signals
- Progressive policy evolution for reasoning refinement

**Potential Value:**

The researcher can gain valuable insights into feedback-driven refinement, mechanisms for handling noisy signals, and approaches for improving reasoning correctness and groundedness in autonomous agents.

---

## Paper 44: Universal Reasoning Model

**Relevance Score:** 9/10

**Paper ID:** 2512.14693

**Authors:** Zitian Gao, Lynx Chen, Yihao Xiao, He Xing, Ran Tao (and 3 more)

**Institutions:** Ubiquant

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.14693)
- [arXiv](https://arxiv.org/abs/2512.14693)
- [GitHub](https://github.com/zitian-gao/URM) (⭐ 3 stars)

**Abstract:**

Universal transformers (UTs) have been widely used for complex reasoning tasks such as ARC-AGI and Sudoku, yet the specific sources of their performance gains remain underexplored. In this work, we systematically analyze UTs variants and show that improvements on ARC-AGI primarily arise from the recurrent inductive bias and strong nonlinear components of Transformer, rather than from elaborate architectural designs. Motivated by this finding, we propose the Universal Reasoning Model (URM), which enhances the UT with short convolution and truncated backpropagation. Our approach substantially improves reasoning performance, achieving state-of-the-art 53.8% pass@1 on ARC-AGI 1 and 16.0% pass@1 on ARC-AGI 2. Our code is avaliable at https://github.com/zitian-gao/URM.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs by proposing the Universal Reasoning Model (URM), which enhances reasoning performance on complex tasks like ARC-AGI. The focus on analyzing inductive biases and improving reasoning architectures aligns closely with the user's query. The use of recurrent inductive bias and truncated backpropagation could be adapted for improving logical consistency and detecting invalid steps in reasoning. Additionally, the systematic analysis of reasoning models provides conceptual insights relevant to verification and validation.

**Key Connections to Your Query:**
- Analysis of inductive biases in reasoning models
- Improvement of reasoning performance using architectural enhancements

**Potential Value:**

The researcher can gain actionable methods for enhancing reasoning correctness and conceptual insights into the sources of reasoning performance gains in LLMs.

---

## Paper 45: Puzzle Curriculum GRPO for Vision-Centric Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.14944

**Authors:** Ahmadreza Jeddi, Hakki Can Karaimer, Hue Nguyen, Zhongling Wang, Ke Zhao (and 5 more)

**Institutions:** Samsung Research

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.14944)
- [arXiv](https://arxiv.org/abs/2512.14944)
- [GitHub](https://github.com/SamsungLabs/PC-GRPO) (⭐ 2 stars)

**Abstract:**

Recent reinforcement learning (RL) approaches like outcome-supervised GRPO have advanced chain-of-thought reasoning in Vision Language Models (VLMs), yet key issues linger: (i) reliance on costly and noisy hand-curated annotations or external verifiers; (ii) flat and sparse reward schemes in GRPO; and (iii) logical inconsistency between a chain's reasoning and its final answer. We present Puzzle Curriculum GRPO (PC-GRPO), a supervision-free recipe for RL with Verifiable Rewards (RLVR) that strengthens visual reasoning in VLMs without annotations or external verifiers. PC-GRPO replaces labels with three self-supervised puzzle environments: PatchFit, Rotation (with binary rewards) and Jigsaw (with graded partial credit mitigating reward sparsity). To counter flat rewards and vanishing group-relative advantages, we introduce a difficulty-aware curriculum that dynamically weights samples and peaks at medium difficulty. We further monitor Reasoning-Answer Consistency (RAC) during post-training: mirroring reports for vanilla GRPO in LLMs, RAC typically rises early then degrades; our curriculum delays this decline, and consistency-enforcing reward schemes further boost RAC. RAC correlates with downstream accuracy. Across diverse benchmarks and on Qwen-7B and Qwen-3B backbones, PC-GRPO improves reasoning quality, training stability, and end-task accuracy, offering a practical path to scalable, verifiable, and interpretable RL post-training for VLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning validation and logical consistency in chain-of-thought reasoning for Vision Language Models (VLMs). The introduction of Reasoning-Answer Consistency (RAC) as a metric aligns closely with the query's focus on metrics for reasoning correctness and logical consistency. Additionally, the curriculum-based RL approach with verifiable rewards offers a scalable and interpretable method for improving reasoning quality, which could be adapted for neuro-symbolic approaches and formal methods in LLMs. The self-supervised puzzle environments and consistency-enforcing reward schemes provide practical insights into detecting errors and refining reasoning processes.

**Key Connections to Your Query:**
- Reasoning-Answer Consistency metric
- Self-supervised puzzle environments
- Consistency-enforcing reward schemes

**Potential Value:**

The researcher can leverage the RAC metric and curriculum-based RL approach to develop automated metrics rubrics for logical correctness and groundedness, as well as scalable methods for reasoning validation in LLMs.

---

## Paper 46: Can LLMs Guide Their Own Exploration? Gradient-Guided Reinforcement Learning for LLM Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.15687

**Authors:** Zhenwen Liang, Sidi Lu, Wenhao Yu, Kishan Panaganti, Yujun Zhou (and 2 more)

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.15687)
- [arXiv](https://arxiv.org/abs/2512.15687)

**Abstract:**

Reinforcement learning has become essential for strengthening the reasoning abilities of large language models, yet current exploration mechanisms remain fundamentally misaligned with how these models actually learn. Entropy bonuses and external semantic comparators encourage surface level variation but offer no guarantee that sampled trajectories differ in the update directions that shape optimization. We propose G2RL, a gradient guided reinforcement learning framework in which exploration is driven not by external heuristics but by the model own first order update geometry. For each response, G2RL constructs a sequence level feature from the model final layer sensitivity, obtainable at negligible cost from a standard forward pass, and measures how each trajectory would reshape the policy by comparing these features within a sampled group. Trajectories that introduce novel gradient directions receive a bounded multiplicative reward scaler, while redundant or off manifold updates are deemphasized, yielding a self referential exploration signal that is naturally aligned with PPO style stability and KL control. Across math and general reasoning benchmarks (MATH500, AMC, AIME24, AIME25, GPQA, MMLUpro) on Qwen3 base 1.7B and 4B models, G2RL consistently improves pass@1, maj@16, and pass@k over entropy based GRPO and external embedding methods. Analyzing the induced geometry, we find that G2RL expands exploration into substantially more orthogonal and often opposing gradient directions while maintaining semantic coherence, revealing that a policy own update space provides a far more faithful and effective basis for guiding exploration in large language model reinforcement learning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs by proposing a gradient-guided reinforcement learning framework (G2RL) that aligns exploration mechanisms with the model's own optimization geometry. It discusses improving reasoning benchmarks and introduces self-referential exploration signals, which are highly relevant to the user's query on verification-based feedback and refinement. The focus on expanding exploration into orthogonal gradient directions aligns with the goal of detecting errors and invalid steps in reasoning processes.

**Key Connections to Your Query:**
- Gradient-guided reinforcement learning for reasoning improvement
- Self-referential exploration signals for feedback and refinement
- Analysis of induced geometry for reasoning correctness

**Potential Value:**

The researcher can leverage the G2RL framework to explore novel methods for reasoning verification and refinement, particularly using gradient-based metrics for logical correctness and self-reflection.

---

## Paper 47: FrontierCS: Evolving Challenges for Evolving Intelligence

**Relevance Score:** 9/10

**Paper ID:** 2512.15699

**Authors:** Qiuyang Mang, Wenhao Chai, Zhifei Li, Huanzhi Mao, Shang Zhou (and 46 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.15699)
- [arXiv](https://arxiv.org/abs/2512.15699)

**Abstract:**

We introduce FrontierCS, a benchmark of 156 open-ended problems across diverse areas of computer science, designed and reviewed by experts, including CS PhDs and top-tier competitive programming participants and problem setters. Unlike existing benchmarks that focus on tasks with known optimal solutions, FrontierCS targets problems where the optimal solution is unknown, but the quality of a solution can be objectively evaluated. Models solve these tasks by implementing executable programs rather than outputting a direct answer. FrontierCS includes algorithmic problems, which are often NP-hard variants of competitive programming problems with objective partial scoring, and research problems with the same property. For each problem we provide an expert reference solution and an automatic evaluator. Combining open-ended design, measurable progress, and expert curation, FrontierCS provides a benchmark at the frontier of computer-science difficulty. Empirically, we find that frontier reasoning models still lag far behind human experts on both the algorithmic and research tracks, that increasing reasoning budgets alone does not close this gap, and that models often over-optimize for generating merely workable code instead of discovering high-quality algorithms and system designs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces FrontierCS, a benchmark for open-ended computer science problems that require executable program solutions and measurable progress evaluation. It is highly relevant to the query as it addresses reasoning challenges, measurable correctness, and the gap between model-generated solutions and human expertise. The emphasis on objective evaluation and partial scoring aligns with the need for metrics for reasoning correctness, logical consistency, and groundedness in LLMs. Additionally, the insights into models over-optimizing for workable solutions rather than high-quality reasoning could inform verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Objective evaluation of reasoning quality
- Benchmarking reasoning challenges
- Insights into model reasoning gaps

**Potential Value:**

The researcher can leverage the benchmark design and evaluation methodologies to develop metrics for reasoning correctness and logical consistency in LLMs. The paper also provides insights into model limitations that could inform refinement and self-reflection mechanisms.

---

## Paper 48: JustRL: Scaling a 1.5B LLM with a Simple RL Recipe

**Relevance Score:** 9/10

**Paper ID:** 2512.16649

**Authors:** Bingxiang He, Zekai Qu, Zeyuan Liu, Yinghao Chen, Yuxin Zuo (and 7 more)

**Institutions:** Tsinghua University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16649)
- [arXiv](https://arxiv.org/abs/2512.16649)
- [GitHub](https://github.com/thunlp/JustRL) (⭐ 188 stars)

**Abstract:**

Recent advances in reinforcement learning for large language models have converged on increasing complexity: multi-stage training pipelines, dynamic hyperparameter schedules, and curriculum learning strategies. This raises a fundamental question: Is this complexity necessary? We present JustRL, a minimal approach using single-stage training with fixed hyperparameters that achieves state-of-the-art performance on two 1.5B reasoning models (54.9\% and 64.3\% average accuracy across nine mathematical benchmarks) while using 2times less compute than sophisticated approaches. The same hyperparameters transfer across both models without tuning, and training exhibits smooth, monotonic improvement over 4,000+ steps without the collapses or plateaus that typically motivate interventions. Critically, ablations reveal that adding ``standard tricks'' like explicit length penalties and robust verifiers may degrade performance by collapsing exploration. These results suggest that the field may be adding complexity to solve problems that disappear with a stable, scaled-up baseline. We release our models and code to establish a simple, validated baseline for the community.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs, focusing on reinforcement learning techniques to improve reasoning performance on mathematical benchmarks. It critiques the complexity of existing RL approaches and proposes a minimal, stable training pipeline that achieves state-of-the-art performance. The emphasis on simplicity and stability in training aligns with the query's focus on verification and validation of reasoning. The ablation studies and insights into avoiding exploration collapse could be highly relevant for designing metrics and feedback mechanisms for reasoning correctness and refinement.

**Key Connections to Your Query:**
- Reinforcement learning for reasoning improvement
- Ablation studies on exploration stability
- Minimal training pipelines for robust reasoning

**Potential Value:**

The researcher can gain critical insights into reinforcement learning techniques for reasoning validation, as well as methods to avoid exploration collapse and improve reasoning correctness metrics.

---

## Paper 49: Exploration v.s. Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward

**Relevance Score:** 9/10

**Paper ID:** 2512.16912

**Authors:** Peter Chen, Xiaopeng Li, Ziniu Li, Wotao Yin, Xi Chen (and 1 more)

**Institutions:** Columbia University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16912)
- [arXiv](https://arxiv.org/abs/2512.16912)

**Abstract:**

This paper examines the exploration-exploitation trade-off in reinforcement learning with verifiable rewards (RLVR), a framework for improving the reasoning of Large Language Models (LLMs). Recent studies suggest that RLVR can elicit strong mathematical reasoning in LLMs through two seemingly paradoxical mechanisms: spurious rewards, which suppress exploitation by rewarding outcomes unrelated to the ground truth, and entropy minimization, which suppresses exploration by pushing the model toward more confident and deterministic outputs, highlighting a puzzling dynamic: both discouraging exploitation and discouraging exploration improve reasoning performance, yet the underlying principles that reconcile these effects remain poorly understood. We focus on two fundamental questions: (i) how policy entropy relates to performance, and (ii) whether spurious rewards yield gains, potentially through the interplay of clipping bias and model contamination. Our results show that clipping bias under spurious rewards reduces policy entropy, leading to more confident and deterministic outputs, while entropy minimization alone is insufficient for improvement. We further propose a reward-misalignment model explaining why spurious rewards can enhance performance beyond contaminated settings. Our findings clarify the mechanisms behind spurious-reward benefits and provide principles for more effective RLVR training.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly examines reinforcement learning with verifiable rewards (RLVR) for improving reasoning in LLMs, which aligns closely with the user's query. The exploration-exploitation trade-off and mechanisms such as spurious rewards and entropy minimization provide deep insights into optimizing reasoning performance and understanding the dynamics of reward alignment. The paper also proposes a reward-misalignment model, which could be highly useful for designing verification-based feedback systems and automated metrics rubrics for logical correctness and faithfulness. The focus on mathematical reasoning and policy entropy is particularly valuable for formal methods and logical consistency checks.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards for reasoning improvement
- Exploration-exploitation trade-off analysis in reasoning optimization
- Reward-misalignment model for enhancing reasoning performance

**Potential Value:**

The researcher can gain critical insights into designing RLVR frameworks for reasoning validation and optimization. The principles discussed in the paper could inspire new approaches for verification-based feedback, automated metrics rubrics, and detecting errors or invalid steps in chain-of-thought reasoning.

---

## Paper 50: Coupled Variational Reinforcement Learning for Language Model General Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2512.12576

**Authors:** Xueru Wen, Jie Lou, Yanjiang Liu, Hongyu Lin, Ben He (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.12576)
- [arXiv](https://arxiv.org/abs/2512.12576)

**Abstract:**

While reinforcement learning have achieved impressive progress in language model reasoning, they are constrained by the requirement for verifiable rewards. Recent verifier-free RL methods address this limitation by utilizing the intrinsic probabilities of LLMs generating reference answers as reward signals. However, these approaches typically sample reasoning traces conditioned only on the question. This design decouples reasoning-trace sampling from answer information, leading to inefficient exploration and incoherence between traces and final answers. In this paper, we propose \b{Coupled Variational Reinforcement Learning} (CoVRL), which bridges variational inference and reinforcement learning by coupling prior and posterior distributions through a hybrid sampling strategy. By constructing and optimizing a composite distribution that integrates these two distributions, CoVRL enables efficient exploration while preserving strong thought-answer coherence. Extensive experiments on mathematical and general reasoning benchmarks show that CoVRL improves performance by 12.4\% over the base model and achieves an additional 2.3\% improvement over strong state-of-the-art verifier-free RL baselines, providing a principled framework for enhancing the general reasoning capabilities of language models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning enhancement in LLMs through a novel Coupled Variational Reinforcement Learning (CoVRL) framework. It tackles coherence between reasoning traces and answers, which is critical for logical consistency and reasoning correctness. The hybrid sampling strategy and integration of variational inference with reinforcement learning provide methodological innovations that align closely with the user's query. Additionally, the focus on improving reasoning performance on benchmarks and addressing inefficiencies in exploration is highly relevant to the user's interest in metrics for reasoning correctness and validation-based feedback.

**Key Connections to Your Query:**
- Coupling prior and posterior distributions for reasoning coherence
- Hybrid sampling strategy for efficient exploration
- Improved reasoning performance on benchmarks

**Potential Value:**

The researcher can learn about principled frameworks for enhancing reasoning capabilities, efficient exploration strategies, and methods for improving coherence in chain-of-thought reasoning.

---

## Paper 51: Probing Scientific General Intelligence of LLMs with Scientist-Aligned Workflows

**Relevance Score:** 9/10

**Paper ID:** 2512.16969

**Authors:** Wanghan Xu, Yuhao Zhou, Yifan Zhou, Qinglong Cao, Shuo Li (and 102 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16969)
- [arXiv](https://arxiv.org/abs/2512.16969)
- [GitHub](https://github.com/InternScience/SGI-Bench) (⭐ 137 stars)

**Abstract:**

Despite advances in scientific AI, a coherent framework for Scientific General Intelligence (SGI)-the ability to autonomously conceive, investigate, and reason across scientific domains-remains lacking. We present an operational SGI definition grounded in the Practical Inquiry Model (PIM: Deliberation, Conception, Action, Perception) and operationalize it via four scientist-aligned tasks: deep research, idea generation, dry/wet experiments, and experimental reasoning. SGI-Bench comprises over 1,000 expert-curated, cross-disciplinary samples inspired by Science's 125 Big Questions, enabling systematic evaluation of state-of-the-art LLMs. Results reveal gaps: low exact match (10--20%) in deep research despite step-level alignment; ideas lacking feasibility and detail; high code executability but low execution result accuracy in dry experiments; low sequence fidelity in wet protocols; and persistent multimodal comparative-reasoning challenges. We further introduce Test-Time Reinforcement Learning (TTRL), which optimizes retrieval-augmented novelty rewards at inference, enhancing hypothesis novelty without reference answer. Together, our PIM-grounded definition, workflow-centric benchmark, and empirical insights establish a foundation for AI systems that genuinely participate in scientific discovery.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning validation and scientific general intelligence in LLMs, making it highly relevant to the user's query. The operational definition of Scientific General Intelligence (SGI) and the benchmark tasks for evaluating reasoning fidelity align closely with the user's focus on metrics for reasoning correctness and detecting errors in chain-of-thought reasoning. The introduction of Test-Time Reinforcement Learning (TTRL) for optimizing novelty rewards also provides a mechanism for self-reflection and refinement, which could be adapted to verification-based feedback systems.

**Key Connections to Your Query:**
- Reasoning fidelity evaluation
- Test-Time Reinforcement Learning for self-reflection
- Metrics for reasoning correctness

**Potential Value:**

The researcher can leverage the SGI framework and benchmarks to design robust evaluation metrics for reasoning correctness and explore TTRL as a method for improving reasoning reliability and detecting invalid steps.

---

## Paper 52: When Reasoning Meets Its Laws

**Relevance Score:** 9/10

**Paper ID:** 2512.17901

**Authors:** Junyu Zhang, Yifan Sun, Tianang Leng, Jingyan Shen, Liu Ziyin (and 2 more)

**Institutions:** University of Illinois at Urbana-Champaign

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.17901)
- [arXiv](https://arxiv.org/abs/2512.17901)
- [GitHub](https://github.com/ASTRAL-Group/LoRe) (⭐ 34 stars)

**Abstract:**

Despite the superior performance of Large Reasoning Models (LRMs), their reasoning behaviors are often counterintuitive, leading to suboptimal reasoning capabilities. To theoretically formalize the desired reasoning behaviors, this paper presents the Laws of Reasoning (LoRe), a unified framework that characterizes intrinsic reasoning patterns in LRMs. We first propose compute law with the hypothesis that the reasoning compute should scale linearly with question complexity. Beyond compute, we extend LoRe with a supplementary accuracy law. Since the question complexity is difficult to quantify in practice, we examine these hypotheses by two properties of the laws, monotonicity and compositionality. We therefore introduce LoRe-Bench, a benchmark that systematically measures these two tractable properties for large reasoning models. Evaluation shows that most reasoning models exhibit reasonable monotonicity but lack compositionality. In response, we develop an effective finetuning approach that enforces compute-law compositionality. Extensive empirical studies demonstrate that better compliance with compute laws yields consistently improved reasoning performance on multiple benchmarks, and uncovers synergistic effects across properties and laws. Project page: https://lore-project.github.io/

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning behaviors in large reasoning models (LRMs) and proposes a formalized framework, the Laws of Reasoning (LoRe), to characterize intrinsic reasoning patterns. The compute and accuracy laws, along with their properties of monotonicity and compositionality, align closely with the query's focus on logical consistency checks and metrics for reasoning correctness. The LoRe-Bench benchmark and the finetuning approach for enforcing compositionality provide practical tools and methods for improving reasoning validation and correctness in LLMs.

**Key Connections to Your Query:**
- Formalized framework for reasoning validation (Laws of Reasoning)
- Benchmark for measuring reasoning properties (LoRe-Bench)
- Finetuning approach for improving reasoning compliance

**Potential Value:**

The researcher can directly leverage the LoRe framework and benchmark to study reasoning correctness and validation in LLMs. The finetuning approach could inspire methods for enhancing logical consistency and compositionality in reasoning models.

---

## Paper 53: Seed-Prover 1.5: Mastering Undergraduate-Level Theorem Proving via Learning from Experience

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

This paper is highly relevant as it directly addresses formal theorem proving using LLMs, which is closely related to the user's query on verification and validation of reasoning in LLMs. The use of reinforcement learning to improve formal reasoning capabilities aligns with the user's interest in neuro-symbolic approaches and verification-based feedback. The paper also discusses leveraging formal feedback to enhance reasoning correctness, which ties into the user's focus on metrics for logical correctness and faithfulness.

**Key Connections to Your Query:**
- Formal theorem proving using LLMs
- Reinforcement learning for reasoning improvement
- Use of formal feedback for validation and refinement

**Potential Value:**

The researcher can gain insights into how reinforcement learning and formal feedback loops can be used to improve reasoning capabilities in LLMs. Additionally, the paper provides benchmarks and methodologies that could inspire new approaches for reasoning validation and correctness metrics.

---

## Paper 54: Turn-PPO: Turn-Level Advantage Estimation with PPO for Improved Multi-Turn RL in Agentic LLMs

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

Turn-PPO is highly relevant as it directly addresses reinforcement learning for reasoning in agentic LLMs, particularly in multi-turn settings requiring long-horizon reasoning. The introduction of turn-level advantage estimation and the turn-level MDP formulation aligns closely with the user's query on verification-based feedback for self-reflection and refinement. The paper's focus on stable and effective strategies for reasoning tasks in RL environments provides critical insights into improving reasoning correctness and detecting errors in multi-step decision-making processes.

**Key Connections to Your Query:**
- Turn-level advantage estimation for reasoning refinement
- Long-horizon reasoning in multi-turn RL tasks
- Strategies for stable reasoning in agentic LLMs

**Potential Value:**

The researcher can leverage the turn-level MDP formulation and advantage estimation strategies to design mechanisms for reasoning validation, feedback loops for self-reflection, and refinement in LLMs. The insights into improving reasoning stability and correctness in RL environments could directly inform methods for detecting errors and invalid steps in chain-of-thought reasoning.

---

## Paper 55: Does It Tie Out? Towards Autonomous Legal Agents in Venture Capital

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

This paper is highly relevant as it directly addresses challenges in reasoning validation, evidence traceability, and deterministic outputs in specialized workflows (legal AI). The proposed world model architecture for capitalization tie-out automation aligns closely with the user's query on verification and validation of reasoning in LLMs and autonomous agents. The emphasis on multi-document reasoning, strict evidence traceability, and applied intelligence provides valuable insights into methods for ensuring logical consistency and correctness in reasoning processes.

**Key Connections to Your Query:**
- Multi-document reasoning
- Evidence traceability
- Deterministic outputs
- World model architecture for applied intelligence

**Potential Value:**

The researcher can gain critical insights into designing architectures for reasoning validation, traceability, and deterministic outputs, which are directly applicable to the query domain.

---

## Paper 56: Understanding Syllogistic Reasoning in LLMs from Formal and Natural Language Perspectives

**Relevance Score:** 9/10

**Paper ID:** 2512.12620

**Authors:** Aheli Poddar, Saptarshi Sahoo, Sujata Ghosh

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.12620)
- [arXiv](https://arxiv.org/abs/2512.12620)
- [GitHub](https://github.com/XAheli/Logic-in-LLMs) (⭐ 1 stars)

**Abstract:**

We study syllogistic reasoning in LLMs from the logical and natural language perspectives. In process, we explore fundamental reasoning capabilities of the LLMs and the direction this research is moving forward. To aid in our studies, we use 14 large language models and investigate their syllogistic reasoning capabilities in terms of symbolic inferences as well as natural language understanding. Even though this reasoning mechanism is not a uniform emergent property across LLMs, the perfect symbolic performances in certain models make us wonder whether LLMs are becoming more and more formal reasoning mechanisms, rather than making explicit the nuances of human reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the user's query by studying syllogistic reasoning in LLMs from formal and natural language perspectives. It investigates symbolic inferences and reasoning capabilities, which are central to validating reasoning correctness and logical consistency. The exploration of reasoning mechanisms across different LLMs aligns with the user's interest in detecting errors, invalid steps, and logical correctness in chain-of-thought reasoning. The paper also provides insights into how formal reasoning mechanisms are emerging in LLMs, which could inspire methods for autoformalization and theorem-proving approaches.

**Key Connections to Your Query:**
- Study of syllogistic reasoning and symbolic inferences in LLMs
- Analysis of formal reasoning mechanisms in LLMs
- Insights into logical consistency and reasoning correctness

**Potential Value:**

The researcher can gain direct insights into reasoning validation techniques, symbolic inference analysis, and the emergence of formal reasoning mechanisms in LLMs. This paper could inform the development of metrics for reasoning correctness and methods for autoformalization of chain-of-thought reasoning.

---

## Paper 57: Bottom-up Policy Optimization: Your Language Model Policy Secretly Contains Internal Policies

**Relevance Score:** 9/10

**Paper ID:** 2512.19673

**Authors:** Yuqiao Tan, Minzheng Wang, Shizhu He, Huanxuan Liao, Chengfeng Zhao (and 4 more)

**Institutions:** Chinese Academic of Science Institute of Automation

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.19673)
- [arXiv](https://arxiv.org/abs/2512.19673)
- [GitHub](https://github.com/Trae1ounG/BuPO) (⭐ 52 stars)

**Abstract:**

Existing reinforcement learning (RL) approaches treat large language models (LLMs) as a single unified policy, overlooking their internal mechanisms. Understanding how policy evolves across layers and modules is therefore crucial for enabling more targeted optimization and raveling out complex reasoning mechanisms. In this paper, we decompose the language model policy by leveraging the intrinsic split of the Transformer residual stream and the equivalence between the composition of hidden states with the unembedding matrix and the resulting samplable policy. This decomposition reveals Internal Layer Policies, corresponding to contributions from individual layers, and Internal Modular Policies, which align with the self-attention and feed-forward network (FFN) components within each layer. By analyzing the entropy of internal policy, we find that: (a) Early layers keep high entropy for exploration, top layers converge to near-zero entropy for refinement, with convergence patterns varying across model series. (b) LLama's prediction space rapidly converges in the final layer, whereas Qwen-series models, especially Qwen3, exhibit a more human-like, progressively structured reasoning pattern. Motivated by these findings, we propose Bottom-up Policy Optimization (BuPO), a novel RL paradigm that directly optimizes the internal layer policy during early training. By aligning training objective at lower layer, BuPO reconstructs foundational reasoning capabilities and achieves superior performance. Extensive experiments on complex reasoning benchmarks demonstrates the effectiveness of our method. Our code is available at https://github.com/Trae1ounG/BuPO.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the internal mechanisms of LLMs and proposes Bottom-up Policy Optimization (BuPO), which aligns with the user's query on verification and validation of reasoning. By decomposing internal policies within LLMs, the paper provides a framework for understanding and optimizing reasoning mechanisms. The analysis of entropy across layers and the structured reasoning patterns observed in different models are highly relevant to logical consistency checks and detecting errors in chain-of-thought reasoning. The BuPO paradigm could inspire new approaches for refining foundational reasoning capabilities in LLMs.

**Key Connections to Your Query:**
- Decomposition of internal policies in LLMs
- Entropy analysis for reasoning patterns
- Bottom-up Policy Optimization for foundational reasoning

**Potential Value:**

The researcher can learn methods for analyzing and optimizing reasoning mechanisms within LLMs, as well as frameworks for detecting invalid steps and improving logical consistency in chain-of-thought reasoning.

---

## Paper 58: Reinforcement Learning for Self-Improving Agent with Skill Library

**Relevance Score:** 9/10

**Paper ID:** 2512.17102

**Authors:** Jiongxiao Wang, Qiaojing Yan, Yawei Wang, Yijun Tian, Soumya Smruti Mishra (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.17102)
- [arXiv](https://arxiv.org/abs/2512.17102)

**Abstract:**

Large Language Model (LLM)-based agents have demonstrated remarkable capabilities in complex reasoning and multi-turn interactions but struggle to continuously improve and adapt when deployed in new environments. One promising approach is implementing skill libraries that allow agents to learn, validate, and apply new skills. However, current skill library approaches rely primarily on LLM prompting, making consistent skill library implementation challenging. To overcome these challenges, we propose a Reinforcement Learning (RL)-based approach to enhance agents' self-improvement capabilities with a skill library. Specifically, we introduce Skill Augmented GRPO for self-Evolution (SAGE), a novel RL framework that systematically incorporates skills into learning. The framework's key component, Sequential Rollout, iteratively deploys agents across a chain of similar tasks for each rollout. As agents navigate through the task chain, skills generated from previous tasks accumulate in the library and become available for subsequent tasks. Additionally, the framework enhances skill generation and utilization through a Skill-integrated Reward that complements the original outcome-based rewards. Experimental results on AppWorld demonstrate that SAGE, when applied to supervised-finetuned model with expert experience, achieves 8.9% higher Scenario Goal Completion while requiring 26% fewer interaction steps and generating 59% fewer tokens, substantially outperforming existing approaches in both accuracy and efficiency.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the query's focus on self-reflection, refinement, and learning in LLM-based agents through reinforcement learning and skill libraries. The proposed SAGE framework systematically incorporates skills into learning, validates them, and applies them iteratively, which aligns with the query's interest in verification-based feedback and automated metrics for reasoning correctness. The emphasis on skill-integrated rewards and sequential rollout for continuous improvement provides critical insights into designing mechanisms for detecting and correcting errors in reasoning.

**Key Connections to Your Query:**
- Skill library for reasoning validation
- Reinforcement learning for self-reflection and refinement
- Sequential rollout for continuous improvement

**Potential Value:**

The researcher could leverage the SAGE framework to design systems for reasoning validation and refinement, adapt the skill-integrated reward mechanism for logical correctness metrics, and explore sequential rollout strategies for detecting and correcting reasoning errors.

---

## Paper 59: INTELLECT-3: Technical Report

**Relevance Score:** 9/10

**Paper ID:** 2512.16144

**Authors:** Prime Intellect Team, Mika Senghaas, Fares Obeid, Sami Jaghouar, William Brown (and 18 more)

**Institutions:** Prime Intellect

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.16144)
- [arXiv](https://arxiv.org/abs/2512.16144)

**Abstract:**

We present INTELLECT-3, a 106B-parameter Mixture-of-Experts model (12B active) trained with large-scale reinforcement learning on our end-to-end RL infrastructure stack. INTELLECT-3 achieves state of the art performance for its size across math, code, science and reasoning benchmarks, outperforming many larger frontier models. We open-source the model together with the full infrastructure stack used to create it, including RL frameworks, complete recipe, and a wide collection of environments, built with the verifiers library, for training and evaluation from our Environments Hub community platform. Built for this effort, we introduce prime-rl, an open framework for large-scale asynchronous reinforcement learning, which scales seamlessly from a single node to thousands of GPUs, and is tailored for agentic RL with first-class support for multi-turn interactions and tool use. Using this stack, we run both SFT and RL training on top of the GLM-4.5-Air-Base model, scaling RL training up to 512 H200s with high training efficiency.

### 🎯 Relevance Analysis

**Reasoning:**

INTELLECT-3 is highly relevant to the query as it directly addresses reasoning, decision-making, and verification in LLMs through reinforcement learning and tool use. The inclusion of verifiers for training and evaluation aligns with the query's focus on logical consistency checks and metrics for reasoning correctness. The open-source infrastructure stack and environments hub provide a valuable resource for experimenting with verification-based feedback and self-reflection mechanisms. Additionally, the paper's emphasis on multi-turn interactions and tool use offers conceptual insights into refining reasoning processes in autonomous agents.

**Key Connections to Your Query:**
- Use of verifiers for training and evaluation
- Multi-turn interactions and tool use for reasoning refinement
- Open-source infrastructure for experimentation

**Potential Value:**

The researcher can leverage the verifiers library and environments hub to explore verification-based feedback mechanisms, as well as study the model's approach to multi-turn reasoning and tool use for enhancing logical correctness and decision-making.

---

## Paper 60: FaithLens: Detecting and Explaining Faithfulness Hallucination

**Relevance Score:** 9/10

**Paper ID:** 2512.20182

**Authors:** Shuzheng Si, Qingyi Wang, Haozhe Zhao, Yuzhuo Bai, Guanqiao Chen (and 6 more)

**Institutions:** Tsinghua NLP Group

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.20182)
- [arXiv](https://arxiv.org/abs/2512.20182)
- [GitHub](https://github.com/S1s-Z/FaithLens) (⭐ 95 stars)

**Abstract:**

Recognizing whether outputs from large language models (LLMs) contain faithfulness hallucination is crucial for real-world applications, e.g., retrieval-augmented generation and summarization. In this paper, we introduce FaithLens, a cost-efficient and effective faithfulness hallucination detection model that can jointly provide binary predictions and corresponding explanations to improve trustworthiness. To achieve this, we first synthesize training data with explanations via advanced LLMs and apply a well-defined data filtering strategy to ensure label correctness, explanation quality, and data diversity. Subsequently, we fine-tune the model on these well-curated training data as a cold start and further optimize it with rule-based reinforcement learning, using rewards for both prediction correctness and explanation quality. Results on 12 diverse tasks show that the 8B-parameter FaithLens outperforms advanced models such as GPT-4.1 and o3. Also, FaithLens can produce high-quality explanations, delivering a distinctive balance of trustworthiness, efficiency, and effectiveness.

### 🎯 Relevance Analysis

**Reasoning:**

FaithLens directly addresses faithfulness hallucination detection in LLM outputs, which is a critical aspect of the user's query. The paper introduces a model that combines binary prediction with explanation generation, optimized using rule-based reinforcement learning. This aligns with the user's interest in metrics for reasoning correctness, faithfulness, and groundedness. The methodology for synthesizing training data and optimizing explanation quality provides a robust framework for detecting errors and refining reasoning processes in LLMs.

**Key Connections to Your Query:**
- Faithfulness hallucination detection
- Rule-based reinforcement learning for optimizing reasoning metrics
- Explanation generation for trustworthiness and refinement

**Potential Value:**

The researcher can leverage FaithLens' approach to develop automated metrics rubrics for logical correctness and groundedness. The explanation generation mechanism could be adapted for self-reflection and refinement in reasoning systems.

---

## Paper 61: Rethinking Sample Polarity in Reinforcement Learning with Verifiable Rewards

**Relevance Score:** 9/10

**Paper ID:** 2512.21625

**Authors:** Xinyu Tang, Yuliang Zhan, Zhixun Li, Wayne Xin Zhao, Zhenduo Zhang (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.21625)
- [arXiv](https://arxiv.org/abs/2512.21625)

**Abstract:**

Large reasoning models (LRMs) are typically trained using reinforcement learning with verifiable reward (RLVR) to enhance their reasoning abilities. In this paradigm, policies are updated using both positive and negative self-generated rollouts, which correspond to distinct sample polarities. In this paper, we provide a systematic investigation into how these sample polarities affect RLVR training dynamics and behaviors. We find that positive samples sharpen existing correct reasoning patterns, while negative samples encourage exploration of new reasoning paths. We further explore how adjusting the advantage values of positive and negative samples at both the sample level and the token level affects RLVR training. Based on these insights, we propose an Adaptive and Asymmetric token-level Advantage shaping method for Policy Optimization, namely A3PO, that more precisely allocates advantage signals to key tokens across different polarities. Experiments across five reasoning benchmarks demonstrate the effectiveness of our approach.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reinforcement learning with verifiable rewards (RLVR) for improving reasoning in large reasoning models (LRMs). It investigates how sample polarities (positive and negative rollouts) affect reasoning training dynamics and proposes an adaptive advantage shaping method (A3PO) for optimizing reasoning policies. The focus on verifiable rewards, token-level advantage allocation, and systematic exploration of reasoning paths aligns closely with the user's query on verification-based feedback, metrics for reasoning correctness, and refinement of reasoning processes. The methods and insights could be directly applied to improving reasoning validation and self-reflection in LLMs.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Adaptive advantage shaping for reasoning refinement
- Systematic exploration of reasoning paths

**Potential Value:**

The researcher can leverage the RLVR paradigm and A3PO method to enhance reasoning validation, self-reflection, and refinement in LLMs, as well as gain insights into training dynamics for reasoning models.

---

## Paper 62: SmartSnap: Proactive Evidence Seeking for Self-Verifying Agents

**Relevance Score:** 9/10

**Paper ID:** 2512.22322

**Authors:** Shaofei Cai, Yulei Qin, Haojia Lin, Zihan Xu, Gang Li (and 8 more)

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.22322)
- [arXiv](https://arxiv.org/abs/2512.22322)
- [GitHub](https://github.com/TencentYoutuResearch/SmartSnap) (⭐ 4 stars)

**Abstract:**

Agentic reinforcement learning (RL) holds great promise for the development of autonomous agents under complex GUI tasks, but its scalability remains severely hampered by the verification of task completion. Existing task verification is treated as a passive, post-hoc process: a verifier (i.e., rule-based scoring script, reward or critic model, and LLM-as-a-Judge) analyzes the agent's entire interaction trajectory to determine if the agent succeeds. Such processing of verbose context that contains irrelevant, noisy history poses challenges to the verification protocols and therefore leads to prohibitive cost and low reliability. To overcome this bottleneck, we propose SmartSnap, a paradigm shift from this passive, post-hoc verification to proactive, in-situ self-verification by the agent itself. We introduce the Self-Verifying Agent, a new type of agent designed with dual missions: to not only complete a task but also to prove its accomplishment with curated snapshot evidences. Guided by our proposed 3C Principles (Completeness, Conciseness, and Creativity), the agent leverages its accessibility to the online environment to perform self-verification on a minimal, decisive set of snapshots. Such evidences are provided as the sole materials for a general LLM-as-a-Judge verifier to determine their validity and relevance. Experiments on mobile tasks across model families and scales demonstrate that our SmartSnap paradigm allows training LLM-driven agents in a scalable manner, bringing performance gains up to 26.08% and 16.66% respectively to 8B and 30B models. The synergizing between solution finding and evidence seeking facilitates the cultivation of efficient, self-verifying agents with competitive performance against DeepSeek V3.1 and Qwen3-235B-A22B.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a proactive self-verification paradigm for autonomous agents, directly addressing the query's focus on verification and validation of reasoning. The concept of 'self-verifying agents' aligns closely with verification-based feedback mechanisms for self-reflection and refinement. The 3C Principles (Completeness, Conciseness, and Creativity) and the use of curated snapshot evidence for task verification provide valuable methodological insights. While the focus is on GUI tasks, the framework and principles could be adapted for reasoning correctness and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Proactive self-verification paradigm
- 3C Principles for reasoning validation
- Use of curated evidence for verification

**Potential Value:**

The researcher could leverage the self-verification framework and 3C Principles to design methods for reasoning correctness checks, error detection, and feedback mechanisms in LLMs and autonomous agents.

---

## Paper 63: Monadic Context Engineering

**Relevance Score:** 9/10

**Paper ID:** 2512.22431

**Authors:** Yifan Zhang, Mengdi Wang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2512.22431)
- [arXiv](https://arxiv.org/abs/2512.22431)

**Abstract:**

The proliferation of Large Language Models (LLMs) has catalyzed a shift towards autonomous agents capable of complex reasoning and tool use. However, current agent architectures are frequently constructed using imperative, ad hoc patterns. This results in brittle systems plagued by difficulties in state management, error handling, and concurrency. This paper introduces Monadic Context Engineering (MCE), a novel architectural paradigm leveraging the algebraic structures of Functors, Applicative Functors, and Monads to provide a formal foundation for agent design. MCE treats agent workflows as computational contexts where cross-cutting concerns, such as state propagation, short-circuiting error handling, and asynchronous execution, are managed intrinsically by the algebraic properties of the abstraction. We demonstrate how Monads enable robust sequential composition, how Applicatives provide a principled structure for parallel execution, and crucially, how Monad Transformers allow for the systematic composition of these capabilities. This layered approach enables developers to construct complex, resilient, and efficient AI agents from simple, independently verifiable components. We further extend this framework to describe Meta-Agents, which leverage MCE for generative orchestration, dynamically creating and managing sub-agent workflows through metaprogramming. Project Page: https://github.com/yifanzhang-pro/monadic-context-engineering.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Monadic Context Engineering (MCE), a formal architectural paradigm for designing autonomous agents capable of complex reasoning. The use of algebraic structures like Monads and Applicative Functors to manage state propagation, error handling, and concurrency directly aligns with the query's focus on formal methods for reasoning verification and validation. The systematic composition of capabilities using Monad Transformers offers a robust framework for ensuring logical consistency and correctness in agent workflows. Additionally, the concept of Meta-Agents dynamically orchestrating sub-agent workflows could inspire approaches for self-reflection and refinement in reasoning processes.

**Key Connections to Your Query:**
- Formal methods for reasoning validation
- Systematic composition of agent capabilities
- Dynamic orchestration of workflows for self-reflection

**Potential Value:**

The researcher can gain critical insights into using algebraic structures for designing resilient reasoning systems and explore the Meta-Agent concept for implementing verification-based feedback and refinement mechanisms in autonomous agents.

---

## Paper 64: Supervised Reinforcement Learning: From Expert Trajectories to Step-wise
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.25992

**Authors:** Yihe Deng, I-Hung Hsu, Jun Yan, Zifeng Wang, Rujun Han (and 5 more)

**Institutions:** Google

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.25992)
- [arXiv](https://arxiv.org/abs/2510.25992)

**Abstract:**

Large Language Models (LLMs) often struggle with problems that require
multi-step reasoning. For small-scale open-source models, Reinforcement
Learning with Verifiable Rewards (RLVR) fails when correct solutions are rarely
sampled even after many attempts, while Supervised Fine-Tuning (SFT) tends to
overfit long demonstrations through rigid token-by-token imitation. To address
this gap, we propose Supervised Reinforcement Learning (SRL), a framework that
reformulates problem solving as generating a sequence of logical "actions". SRL
trains the model to generate an internal reasoning monologue before committing
to each action. It provides smoother rewards based on the similarity between
the model's actions and expert actions extracted from the SFT dataset in a
step-wise manner. This supervision offers richer learning signals even when all
rollouts are incorrect, while encouraging flexible reasoning guided by expert
demonstrations. As a result, SRL enables small models to learn challenging
problems previously unlearnable by SFT or RLVR. Moreover, initializing training
with SRL before refining with RLVR yields the strongest overall performance.
Beyond reasoning benchmarks, SRL generalizes effectively to agentic software
engineering tasks, establishing it as a robust and versatile training framework
for reasoning-oriented LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs through the proposed Supervised Reinforcement Learning (SRL) framework. SRL focuses on step-wise reasoning and generates internal reasoning monologues, which aligns closely with the user's interest in chain-of-thought reasoning and verification-based feedback. The framework provides smoother rewards and encourages flexible reasoning, which could be adapted for validating logical consistency and detecting errors in reasoning. The paper also discusses combining SRL with RLVR for enhanced performance, offering methodological insights into refining reasoning processes in LLMs.

**Key Connections to Your Query:**
- Step-wise reasoning and internal monologues
- Flexible reasoning guided by expert demonstrations
- Combining SRL with RLVR for refinement

**Potential Value:**

The researcher can learn about SRL's approach to reasoning validation, its reward mechanisms, and how it enables small models to tackle complex reasoning tasks. This could inspire new methods for reasoning correctness metrics and verification-based feedback systems.

---

## Paper 65: EHR-R1: A Reasoning-Enhanced Foundational Language Model for Electronic
  Health Record Analysis

**Relevance Score:** 9/10

**Paper ID:** 2510.25628

**Authors:** Yusheng Liao, Chaoyi Wu, Junwei Liu, Shuyang Jiang, Pengcheng Qiu (and 10 more)

**Institutions:** Shanghai Jiao Tong University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.25628)
- [arXiv](https://arxiv.org/abs/2510.25628)
- [GitHub](https://github.com/MAGIC-AI4Med/EHR-R1) (⭐ 20 stars)

**Abstract:**

Electronic Health Records (EHRs) contain rich yet complex information, and
their automated analysis is critical for clinical decision-making. Despite
recent advances of large language models (LLMs) in clinical workflows, their
ability to analyze EHRs remains limited due to narrow task coverage and lack of
EHR-oriented reasoning capabilities. This paper aims to bridge the gap,
specifically, we present EHR-Ins, a large-scale, comprehensive EHR reasoning
instruction dataset, comprising 300k high-quality reasoning cases and 4M
non-reasoning cases across 42 distinct EHR tasks. Its core innovation is a
thinking-graph-driven framework that enables to generate high-quality reasoning
data at scale. Based on it, we develop EHR-R1, a series of reasoning-enhanced
LLMs with up to 72B parameters tailored for EHR analysis. Through a multi-stage
training paradigm, including domain adaptation, reasoning enhancement, and
reinforcement learning, EHR-R1 systematically acquires domain knowledge and
diverse reasoning capabilities, enabling accurate and robust EHR analysis.
Lastly, we introduce EHR-Bench, a new benchmark curated from MIMIC-IV, spanning
42 tasks, to comprehensively assess reasoning and prediction across EHR
scenarios. In experiments, we show that the resulting EHR-R1 consistently
outperforms state-of-the-art commercial and open-source LLMs (including
DeepSeek-V3 and GPT-4o), surpassing GPT-4o by over 30 points on MIMIC-Bench and
achieving a 10\% higher zero-shot AUROC on EHRSHOT. Collectively, EHR-Ins,
EHR-R1, and EHR-Bench have significantly advanced the development for more
reliable and clinically relevant EHR analysis.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning enhancement in LLMs, particularly in the domain of electronic health records (EHRs). The use of a thinking-graph-driven framework for generating high-quality reasoning data and the multi-stage training paradigm (including domain adaptation, reasoning enhancement, and reinforcement learning) align closely with the query's focus on verification and validation of reasoning. Additionally, the benchmarks introduced for assessing reasoning and prediction provide valuable insights into metrics for reasoning correctness and groundedness. The paper's emphasis on reasoning capabilities and systematic evaluation makes it a critical resource for the research query.

**Key Connections to Your Query:**
- Thinking-graph-driven framework for reasoning data generation
- Multi-stage training paradigm for reasoning enhancement
- Benchmarks for assessing reasoning correctness

**Potential Value:**

The researcher can learn about frameworks for reasoning data generation, multi-stage training methods for reasoning enhancement, and benchmark design for evaluating reasoning correctness, which are directly applicable to the query domain.

---

## Paper 66: PORTool: Tool-Use LLM Training with Rewarded Tree

**Relevance Score:** 9/10

**Paper ID:** 2510.26020

**Authors:** Feijie Wu, Weiwu Zhu, Yuxiang Zhang, Soumya Chatterjee, Jiarong Zhu (and 3 more)

**Institutions:** Apple

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.26020)
- [arXiv](https://arxiv.org/abs/2510.26020)

**Abstract:**

Current tool-use large language models (LLMs) are trained on static datasets,
enabling them to interact with external tools and perform multi-step,
tool-integrated reasoning, which produces tool-call trajectories. However,
these models imitate how a query is resolved in a generic tool-call routine,
thereby failing to explore possible solutions and demonstrating limited
performance in an evolved, dynamic tool-call environment. In this work, we
propose PORTool, a reinforcement learning (RL) method that encourages a
tool-use LLM to explore various trajectories yielding the correct answer.
Specifically, this method starts with generating multiple rollouts for a given
query, and some of them share the first few tool-call steps, thereby forming a
tree-like structure. Next, we assign rewards to each step, based on its ability
to produce a correct answer and make successful tool calls. A shared step
across different trajectories receives the same reward, while different steps
under the same fork receive different rewards. Finally, these step-wise rewards
are used to calculate fork-relative advantages, blended with
trajectory-relative advantages, to train the LLM for tool use. The experiments
utilize 17 tools to address user queries, covering both time-sensitive and
time-invariant topics. We conduct ablation studies to systematically justify
the necessity and the design robustness of step-wise rewards. Furthermore, we
compare the proposed PORTool with other training approaches and demonstrate
significant improvements in final accuracy and the number of tool-call steps.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces PORTool, a reinforcement learning method for training tool-use LLMs with a focus on exploring diverse reasoning trajectories. The tree-like structure of rollouts and the use of step-wise rewards align closely with the user's interest in detecting errors, invalid steps, and refining reasoning processes. The emphasis on dynamic environments and multi-step reasoning is highly relevant to the query's focus on chain-of-thought reasoning validation and refinement. The paper also provides insights into designing reward mechanisms for logical correctness and consistency, which are critical for verification-based feedback systems.

**Key Connections to Your Query:**
- Reinforcement learning for reasoning refinement
- Detection of invalid steps in reasoning trajectories
- Design of reward mechanisms for logical correctness

**Potential Value:**

The researcher can leverage the tree-like rollout structure and reward mechanisms to develop methods for validating and refining reasoning in LLMs. The paper also offers insights into handling dynamic reasoning environments and multi-step processes.

---

## Paper 67: MR-Align: Meta-Reasoning Informed Factuality Alignment for Large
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

This paper is highly relevant as it directly addresses the verification and validation of reasoning in large reasoning models (LRMs). The proposed MR-ALIGN framework focuses on aligning the reasoning process itself to improve factuality, which aligns closely with the user's query on logical consistency checks, verification-based feedback, and metrics for reasoning correctness. The use of meta-reasoning and implicit rewards to reshape reasoning trajectories is particularly valuable for enhancing logical correctness and groundedness in reasoning models.

**Key Connections to Your Query:**
- Meta-reasoning informed alignment for reasoning correctness
- Quantification of state transition probabilities for reasoning validation
- Improvement of factual fidelity through reasoning process alignment

**Potential Value:**

The researcher can gain insights into methods for aligning reasoning processes to improve logical consistency and factuality, as well as techniques for quantifying reasoning trajectories and constructing implicit rewards for reasoning validation.

---

## Paper 68: OpenSIR: Open-Ended Self-Improving Reasoner

**Relevance Score:** 9/10

**Paper ID:** 2511.00602

**Authors:** Wai-Chung Kwan, Joshua Ong Jun Leang, Pavlos Vougiouklis, Jeff Z. Pan, Marco Valentino (and 1 more)

**Institutions:** EdinburghNLP - Natural Language Processing Group at the University of Edinburgh

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.00602)
- [arXiv](https://arxiv.org/abs/2511.00602)
- [GitHub](https://github.com/EdinburghNLP/OpenSIR) (⭐ 0 stars)

**Abstract:**

Recent advances in large language model (LLM) reasoning through reinforcement
learning rely on annotated datasets for verifiable rewards, which may limit
models' ability to surpass human-level performance. While self-play offers a
promising alternative, existing approaches depend on external verifiers or
cannot learn open-endedly. We present Open-Ended Self-Improving Reasoner
(OpenSIR), a self-play framework where an LLM learns to generate and solve
novel problems by alternating teacher and student roles without external
supervision. To generate novel problems, OpenSIR optimises for both difficulty
and diversity, rewarding problems that challenge appropriately while exploring
distinct concepts, enabling open-ended mathematical discovery. Starting from a
single trivial seed problem, OpenSIR substantially improves instruction models:
Llama-3.2-3B-Instruct advances from 73.9 to 78.3 on GSM8K, and from 28.8 to
34.4 on College Math, while Gemma-2-2B-Instruct rises from 38.5 to 58.7 on
GSM8K. Our analyses reveal that OpenSIR achieves open-ended learning through
co-evolving teacher-student roles that adaptively calibrate difficulty and
drive diverse exploration, progressing autonomously from basic to advanced
mathematics.

### 🎯 Relevance Analysis

**Reasoning:**

OpenSIR is highly relevant to the query as it directly addresses reasoning validation and refinement in LLMs through self-play and open-ended learning. The framework's focus on generating novel problems and calibrating difficulty aligns with the query's emphasis on verification-based feedback and self-reflection. Additionally, OpenSIR's ability to autonomously progress from basic to advanced reasoning tasks offers valuable insights into automated metrics for reasoning correctness and logical consistency.

**Key Connections to Your Query:**
- Self-play framework for reasoning validation
- Adaptive calibration of difficulty and diversity
- Open-ended learning for reasoning refinement

**Potential Value:**

The researcher can gain critical insights into how self-play and adaptive teacher-student roles can be leveraged for reasoning validation, as well as methods for generating diverse and challenging problems to enhance reasoning capabilities.

---

## Paper 69: Towards Robust Mathematical Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.01846

**Authors:** Thang Luong, Dawsen Hwang, Hoang H. Nguyen, Golnaz Ghiasi, Yuri Chervonyi (and 15 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.01846)
- [arXiv](https://arxiv.org/abs/2511.01846)
- [GitHub](https://github.com/google-deepmind/superhuman) (⭐ 78 stars)

**Abstract:**

Finding the right north-star metrics is highly critical for advancing the
mathematical reasoning capabilities of foundation models, especially given that
existing evaluations are either too easy or only focus on getting correct short
answers. To address these issues, we present IMO-Bench, a suite of advanced
reasoning benchmarks, vetted by a panel of top specialists and that
specifically targets the level of the International Mathematical Olympiad
(IMO), the most prestigious venue for young mathematicians. IMO-AnswerBench
first tests models on 400 diverse Olympiad problems with verifiable short
answers. IMO-Proof Bench is the next-level evaluation for proof-writing
capabilities, which includes both basic and advanced IMO level problems as well
as detailed grading guidelines to facilitate automatic grading. These
benchmarks played a crucial role in our historic achievement of the gold-level
performance at IMO 2025 with Gemini Deep Think (Luong and Lockhart, 2025). Our
model achieved 80.0% on IMO-AnswerBench and 65.7% on the advanced IMO-Proof
Bench, surpassing the best non-Gemini models by large margins of 6.9% and 42.4%
respectively. We also showed that autograders built with Gemini reasoning
correlate well with human evaluations and construct IMO-GradingBench, with 1000
human gradings on proofs, to enable further progress in automatic evaluation of
long-form answers. We hope that IMO-Bench will help the community towards
advancing robust mathematical reasoning and release it at
https://imobench.github.io/.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses robust mathematical reasoning and introduces benchmarks for evaluating proof-writing capabilities and reasoning correctness. The IMO-Bench suite and its grading guidelines align closely with the user's interest in metrics for reasoning correctness, logical consistency, and groundedness. The development of autograders for automatic evaluation of long-form answers and their correlation with human evaluations is particularly valuable for detecting errors and invalid steps in chain-of-thought reasoning. The paper provides both methodological and conceptual insights that could significantly advance the user's research.

**Key Connections to Your Query:**
- Development of benchmarks for reasoning correctness and proof-writing
- Automatic evaluation of long-form reasoning answers
- Correlation of autograders with human evaluations

**Potential Value:**

The researcher can leverage the IMO-Bench suite and grading guidelines to develop metrics for logical correctness and groundedness. The autograder methodology could inspire tools for detecting errors and hallucinations in chain-of-thought reasoning. Additionally, the paper provides a framework for evaluating reasoning capabilities at a high level of complexity, which could be adapted for other reasoning tasks.

---

## Paper 70: Multi-Step Knowledge Interaction Analysis via Rank-2 Subspace
  Disentanglement

**Relevance Score:** 9/10

**Paper ID:** 2511.01706

**Authors:** Sekh Mainul Islam, Pepa Atanasova, Isabelle Augenstein

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.01706)
- [arXiv](https://arxiv.org/abs/2511.01706)
- [GitHub](https://github.com/copenlu/pk-ck-knowledge-disentanglement) (⭐ 1 stars)

**Abstract:**

Natural Language Explanations (NLEs) describe how Large Language Models
(LLMs) make decisions, drawing on both external Context Knowledge (CK) and
Parametric Knowledge (PK) stored in model weights. Understanding their
interaction is key to assessing the grounding of NLEs, yet it remains
underexplored. Prior work has largely examined only single-step generation,
typically the final answer, and has modelled PK and CK interaction only as a
binary choice in a rank-1 subspace. This overlooks richer forms of interaction,
such as complementary or supportive knowledge. We propose a novel rank-2
projection subspace that disentangles PK and CK contributions more accurately
and use it for the first multi-step analysis of knowledge interactions across
longer NLE sequences. Experiments on four QA datasets and three open-weight
instruction-tuned LLMs show that diverse knowledge interactions are poorly
represented in a rank-1 subspace but are effectively captured in our rank-2
formulation. Our multi-step analysis reveals that hallucinated NLEs align
strongly with the PK direction, context-faithful ones balance PK and CK, and
Chain-of-Thought prompting for NLEs shifts generated NLEs toward CK by reducing
PK reliance. This work provides the first framework for systematic studies of
multi-step knowledge interactions in LLMs through a richer rank-2 subspace
disentanglement. Code and data:
https://github.com/copenlu/pk-ck-knowledge-disentanglement.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the user's query by analyzing multi-step knowledge interactions in LLMs and providing a framework for disentangling parametric and context knowledge contributions. The rank-2 subspace disentanglement method offers a novel approach to understanding logical consistency and grounding in chain-of-thought reasoning. Additionally, the findings on hallucinated versus context-faithful explanations and the impact of chain-of-thought prompting align closely with the user's interest in metrics for reasoning correctness, faithfulness, and groundedness, as well as detecting errors or invalid steps.

**Key Connections to Your Query:**
- Rank-2 subspace disentanglement for knowledge interaction analysis
- Insights into hallucinations and context-faithful reasoning
- Impact of chain-of-thought prompting on reasoning

**Potential Value:**

The researcher can leverage the rank-2 subspace framework to systematically study logical consistency and grounding in reasoning tasks. The insights into hallucinations and the effects of chain-of-thought prompting could inform the development of automated metrics and verification-based feedback mechanisms for refining reasoning in LLMs.

---

## Paper 71: Shorter but not Worse: Frugal Reasoning via Easy Samples as Length
  Regularizers in Math RLVR

**Relevance Score:** 9/10

**Paper ID:** 2511.01937

**Authors:** Abdelaziz Bounhar, Hadi Abdine, Evan Dufraisse, Ahmad Chamma, Amr Mohamed (and 3 more)

**Institutions:** MBZUAI-IFM Paris Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.01937)
- [arXiv](https://arxiv.org/abs/2511.01937)
- [GitHub](https://github.com/MBZUAI-Paris/Frugal-AI-Math) (⭐ 7 stars)

**Abstract:**

Large language models (LLMs) trained for step-by-step reasoning often become
excessively verbose, raising inference cost. Standard Reinforcement Learning
with Verifiable Rewards (RLVR) pipelines filter out ``easy'' problems for
training efficiency, leaving the model to train primarily on harder problems
that require longer reasoning chains. This skews the output length distribution
upward, resulting in a model that conflates ``thinking longer'' with
``thinking better''. In this work, we show that retaining and modestly
up-weighting moderately easy problems acts as an implicit length regularizer.
Exposing the model to solvable short-chain tasks constrains its output
distribution and prevents runaway verbosity. The result is
\emph{emergent brevity for free}: the model learns to solve harder
problems without inflating the output length,  despite the absence of
any explicit length penalization. RLVR experiments using this approach on
Qwen3-4B-Thinking-2507 (with a 16k token limit) achieve baseline
pass@1 AIME25 accuracy while generating solutions that are, on average, nearly
twice as short. The code is available at
https://github.com/MBZUAI-Paris/Frugal-AI{GitHub}, with datasets and
models on
https://huggingface.co/collections/MBZUAI-Paris/k2-think-mini-68dcfa8b114686a4bd3dc2bc{Hugging
Face}.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning validation in LLMs, focusing on reducing verbosity while maintaining reasoning correctness. The use of Reinforcement Learning with Verifiable Rewards (RLVR) and implicit length regularization aligns closely with the query's interest in metrics for reasoning correctness and methods for detecting errors or invalid steps. The approach of exposing models to short-chain tasks to constrain output distribution could be adapted to improve logical consistency and faithfulness in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Reinforcement Learning with Verifiable Rewards (RLVR)
- Implicit length regularization for reasoning correctness
- Improving logical consistency in chain-of-thought reasoning

**Potential Value:**

The researcher can learn how RLVR and length regularization techniques can be used to enhance reasoning correctness and detect invalid steps in chain-of-thought reasoning, providing valuable methodological insights for their query.

---

## Paper 72: TabDSR: Decompose, Sanitize, and Reason for Complex Numerical Reasoning
  in Tabular Data

**Relevance Score:** 9/10

**Paper ID:** 2511.02219

**Authors:** Changjiang Jiang, Fengchang Yu, Haihua Chen, Wei Lu, Jin Zeng

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.02219)
- [arXiv](https://arxiv.org/abs/2511.02219)

**Abstract:**

Complex reasoning over tabular data is crucial in real-world data analysis,
yet large language models (LLMs) often underperform due to complex queries,
noisy data, and limited numerical capabilities. To address these issues, we
propose \method, a framework consisting of: (1) a query decomposer that breaks
down complex questions, (2) a table sanitizer that cleans and filters noisy
tables, and (3) a program-of-thoughts (PoT)-based reasoner that generates
executable code to derive the final answer from the sanitized table. To ensure
unbiased evaluation and mitigate data leakage, we introduce a new dataset,
CalTab151, specifically designed for complex numerical reasoning over tables.
Experimental results demonstrate that \method consistently outperforms existing
methods, achieving state-of-the-art (SOTA) performance with 8.79%, 6.08%, and
19.87% accuracy improvement on TAT-QA, TableBench, and \method, respectively.
Moreover, our framework integrates seamlessly with mainstream LLMs, providing a
robust solution for complex tabular numerical reasoning. These findings
highlight the effectiveness of our framework in enhancing LLM performance for
complex tabular numerical reasoning. Data and code are available upon request.

### 🎯 Relevance Analysis

**Reasoning:**

TabDSR directly addresses reasoning validation and improvement in LLMs, particularly in the context of complex numerical reasoning over tabular data. The proposed framework includes a query decomposer, table sanitizer, and program-of-thoughts-based reasoner, which align closely with the user's interest in chain-of-thought autoformalization and detecting errors in reasoning. The introduction of a new dataset (CalTab151) for unbiased evaluation and the use of executable code for reasoning validation are highly relevant to the query. This paper provides both methodological and conceptual insights that could be adapted for broader reasoning validation tasks.

**Key Connections to Your Query:**
- Program-of-thoughts-based reasoner
- Executable code for reasoning validation
- Query decomposition for complex reasoning

**Potential Value:**

The researcher can learn how to design frameworks for reasoning validation, leverage program-of-thoughts for logical consistency, and create unbiased evaluation datasets for reasoning correctness.

---

## Paper 73: SAIL-RL: Guiding MLLMs in When and How to Think via Dual-Reward RL Tuning

**Relevance Score:** 9/10

**Paper ID:** 2511.02280

**Authors:** Fangxun Shu, Yongjie Ye, Yue Liao, Zijian Kang, Weijie Yin (and 4 more)

**Institutions:** BytedanceDouyinContent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.02280)
- [arXiv](https://arxiv.org/abs/2511.02280)
- [GitHub](https://github.com/BytedanceDouyinContent/SAIL-RL) (⭐ 9 stars)

**Abstract:**

We introduce SAIL-RL, a reinforcement learning (RL) post-training framework that enhances the reasoning capabilities of multimodal large language models (MLLMs) by teaching them when and how to think. Existing approaches are limited by outcome-only supervision, which rewards correct answers without ensuring sound reasoning, and by uniform thinking strategies, which often lead to overthinking on simple tasks and underthinking on complex ones. SAIL-RL addresses these challenges with a dual reward system: the Thinking Reward, which evaluates reasoning quality through factual grounding, logical coherence, and answer consistency, and the Judging Reward, which adaptively determines whether deep reasoning or direct answering is appropriate. Experiments on the state-of-the-art SAIL-VL2 show that SAIL-RL improves reasoning and multimodal understanding benchmarks at both 4B and 8B scales, achieving competitive performance against commercial closed-source models such as GPT-4o, and substantially reduces hallucinations, establishing it as a principled framework for building more reliable and adaptive MLLMs. The code will be available at https://github.com/BytedanceDouyinContent/SAIL-RL.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning validation and improvement in multimodal large language models (MLLMs) using reinforcement learning. The dual reward system evaluates reasoning quality through factual grounding, logical coherence, and answer consistency, which aligns closely with the user's query. The framework also reduces hallucinations and improves adaptive reasoning, making it highly relevant for verification-based feedback and metrics for logical correctness.

**Key Connections to Your Query:**
- Dual reward system for reasoning validation
- Reduction of hallucinations and improvement in logical coherence
- Adaptive reasoning strategies

**Potential Value:**

The researcher can gain critical insights into reinforcement learning techniques for reasoning validation, methods to reduce hallucinations, and frameworks for adaptive reasoning in LLMs. This paper offers directly applicable methodologies and conceptual frameworks.

---

## Paper 74: DeepEyesV2: Toward Agentic Multimodal Model

**Relevance Score:** 9/10

**Paper ID:** 2511.05271

**Authors:** Jack Hong, Chenxiao Zhao, ChengLin Zhu, Weiheng Lu, Guohai Xu (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.05271)
- [arXiv](https://arxiv.org/abs/2511.05271)
- [GitHub](https://github.com/Visual-Agent/DeepEyes) (⭐ 1065 stars)

**Abstract:**

Agentic multimodal models should not only comprehend text and images, but
also actively invoke external tools, such as code execution environments and
web search, and integrate these operations into reasoning. In this work, we
introduce DeepEyesV2 and explore how to build an agentic multimodal model from
the perspectives of data construction, training methods, and model evaluation.
We observe that direct reinforcement learning alone fails to induce robust
tool-use behavior. This phenomenon motivates a two-stage training pipeline: a
cold-start stage to establish tool-use patterns, and reinforcement learning
stage to further refine tool invocation. We curate a diverse, moderately
challenging training dataset, specifically including examples where tool use is
beneficial. We further introduce RealX-Bench, a comprehensive benchmark
designed to evaluate real-world multimodal reasoning, which inherently requires
the integration of multiple capabilities, including perception, search, and
reasoning. We evaluate DeepEyesV2 on RealX-Bench and other representative
benchmarks, demonstrating its effectiveness across real-world understanding,
mathematical reasoning, and search-intensive tasks. Moreover, DeepEyesV2
exhibits task-adaptive tool invocation, tending to use image operations for
perception tasks and numerical computations for reasoning tasks. Reinforcement
learning further enables complex tool combinations and allows model to
selectively invoke tools based on context. We hope our study can provide
guidance for community in developing agentic multimodal models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces DeepEyesV2, an agentic multimodal model capable of invoking external tools for reasoning tasks. It directly addresses aspects of the user's query, such as reasoning validation, tool use for error detection, and integration of external processes into reasoning. The two-stage training pipeline and RealX-Bench benchmark provide valuable methodological insights for evaluating reasoning correctness and detecting invalid steps in decision-making processes.

**Key Connections to Your Query:**
- Tool invocation for reasoning validation
- Two-stage training pipeline for robust tool use
- RealX-Bench benchmark for evaluating reasoning correctness

**Potential Value:**

The researcher could gain critical insights into how external tools and benchmarks can be integrated into reasoning validation frameworks, as well as how training pipelines can be designed to improve logical correctness and error detection.

---

## Paper 75: VeriCoT: Neuro-symbolic Chain-of-Thought Validation via Logical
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

This paper directly addresses the user's query by introducing VeriCoT, a neuro-symbolic method for validating reasoning in LLMs using logical consistency checks. The approach formalizes Chain-of-Thought (CoT) reasoning into first-order logic, enabling automated solvers to verify logical validity and identify flawed reasoning. It also explores inference-time self-reflection, supervised fine-tuning, and preference fine-tuning using verification-based feedback, which aligns closely with the user's interest in verification-based refinement and learning automated metrics for reasoning correctness, faithfulness, and groundedness.

**Key Connections to Your Query:**
- Verification and validation of reasoning in LLMs using logical consistency checks
- Neuro-symbolic approaches for reasoning validation
- Formal methods and automated solvers for logical correctness
- Verification-based feedback for self-reflection and refinement

**Potential Value:**

The researcher can gain insights into methods for formalizing reasoning steps into logical representations, leveraging neuro-symbolic approaches for validation, and using verification signals for model improvement. This paper provides a strong methodological foundation for exploring reasoning correctness and detecting errors in CoT reasoning.

---

## Paper 76: Reasoning with Confidence: Efficient Verification of LLM Reasoning Steps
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

This paper is highly relevant as it directly addresses the verification and validation of reasoning in LLMs, which is a core aspect of the user's query. It proposes a lightweight method for verifying reasoning steps using uncertainty quantification heads (UHeads), which aligns with the user's interest in scalable verification methods. The use of internal states of LLMs to estimate uncertainty provides a novel approach to reasoning correctness and introspection, which could be adapted or extended to neuro-symbolic approaches or formal methods. Additionally, the paper explores domains like mathematics and planning, which are relevant to logical consistency checks and reasoning correctness.

**Key Connections to Your Query:**
- Verification of reasoning steps in LLMs
- Use of uncertainty quantification for reasoning correctness
- Scalable and generalizable introspective methods

**Potential Value:**

The researcher can gain insights into lightweight verification methods, introspective reasoning techniques, and the use of internal LLM states for logical consistency checks. This paper could inspire new approaches for detecting errors and invalid steps in reasoning chains.

---

## Paper 77: Reinforcement Learning Improves Traversal of Hierarchical Knowledge in LLMs

**Relevance Score:** 9/10

**Paper ID:** 2511.05933

**Authors:** Renfei Zhang, Manasa Kaniselvan, Niloofar Mireshghallah

**Institutions:** Meta AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.05933)
- [arXiv](https://arxiv.org/abs/2511.05933)

**Abstract:**

Reinforcement learning (RL) is often credited with improving language model reasoning and generalization at the expense of degrading memorized knowledge. We challenge this narrative by observing that RL-enhanced models consistently outperform their base and supervised fine-tuned (SFT) counterparts on pure knowledge recall tasks, particularly those requiring traversal of hierarchical, structured knowledge (e.g., medical codes). We hypothesize these gains stem not from newly acquired data, but from improved procedural skills in navigating and searching existing knowledge hierarchies within the model parameters. To support this hypothesis, we show that structured prompting, which explicitly guides SFTed models through hierarchical traversal, recovers most of the performance gap (reducing 24pp to 7pp on MedConceptsQA for DeepSeek-V3/R1). We further find that while prompting improves final-answer accuracy, RL-enhanced models retain superior ability to recall correct procedural paths on deep-retrieval tasks. Finally our layer-wise internal activation analysis reveals that while factual representations (e.g., activations for the statement "code 57.95 refers to urinary infection") maintain high cosine similarity between SFT and RL models, query representations (e.g., "what is code 57.95") diverge noticeably, indicating that RL primarily transforms how models traverse knowledge rather than the knowledge representation itself.

### 🎯 Relevance Analysis

**Reasoning:**

This paper investigates how reinforcement learning improves traversal of hierarchical knowledge in LLMs, with a focus on procedural reasoning and structured prompting. It directly aligns with the user's interest in metrics for reasoning correctness, logical consistency checks, and detecting errors in chain-of-thought reasoning. The findings on RL-enhanced models' ability to recall procedural paths and the divergence in query representations are particularly relevant for understanding and validating reasoning processes. Additionally, the layer-wise activation analysis provides insights into how reasoning paths are represented internally, which could inspire novel verification techniques.

**Key Connections to Your Query:**
- Metrics for reasoning correctness
- Logical consistency checks
- Procedural reasoning validation
- Layer-wise activation analysis

**Potential Value:**

The researcher can leverage the insights into RL-enhanced reasoning processes and structured prompting to develop methods for validating reasoning correctness and detecting errors in chain-of-thought reasoning.

---

## Paper 78: Long Grounded Thoughts: Distilling Compositional Visual Reasoning Chains at Scale

**Relevance Score:** 9/10

**Paper ID:** 2511.05705

**Authors:** David Acuna, Chao-Han Huck Yang, Yuntian Deng, Jaehun Jung, Ximing Lu (and 4 more)

**Institutions:** NVIDIA

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.05705)
- [arXiv](https://arxiv.org/abs/2511.05705)

**Abstract:**

Recent progress in multimodal reasoning has been driven largely by undisclosed datasets and proprietary data synthesis recipes, leaving open questions about how to systematically build large-scale, vision-centric reasoning datasets, particularly for tasks that go beyond visual math. In this work, we introduce a new reasoning data generation framework spanning diverse skills and levels of complexity with over 1M high-quality synthetic vision-centric questions. The dataset also includes preference data and instruction prompts supporting both offline and online RL. Our synthesis framework proceeds in two stages: (1) scale; and (2) complexity. Reasoning traces are then synthesized through a two-stage process that leverages VLMs and reasoning LLMs, producing CoT traces for VLMs that capture the richness and diverse cognitive behaviors found in frontier reasoning models. Remarkably, we show that finetuning Qwen2.5-VL-7B on our data outperforms all open-data baselines across all evaluated vision-centric benchmarks, and even surpasses strong closed-data models such as MiMo-VL-7B-RL on V* Bench, CV-Bench and MMStar-V. Perhaps most surprising, despite being entirely vision-centric, our data transfers positively to text-only reasoning (MMLU-Pro) and audio reasoning (MMAU), demonstrating its effectiveness. Similarly, despite not containing videos or embodied visual data, we observe notable gains when evaluating on a single-evidence embodied QA benchmark (NiEH). Finally, we use our data to analyze the entire VLM post-training pipeline. Our empirical analysis highlights that (i) SFT on high-quality data with non-linear reasoning traces is essential for effective online RL, (ii) staged offline RL matches online RL's performance while reducing compute demands, and (iii) careful SFT on high quality data can substantially improve out-of-domain, cross-modality transfer.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a framework for generating large-scale reasoning datasets with compositional visual reasoning chains. The synthesis of reasoning traces using vision-language models (VLMs) and reasoning LLMs aligns closely with the user's query on chain-of-thought reasoning and validation. The focus on groundedness, cognitive behaviors, and preference data offers valuable insights into metrics for reasoning correctness and faithfulness. Additionally, the demonstrated transferability of reasoning data across modalities (text, audio, embodied QA) provides strong methodological and conceptual value for multi-modal reasoning validation.

**Key Connections to Your Query:**
- Generation of reasoning datasets with compositional reasoning chains
- Use of VLMs and reasoning LLMs for chain-of-thought synthesis
- Metrics for groundedness and reasoning correctness

**Potential Value:**

The researcher can learn about systematic approaches to reasoning data generation, methods for validating chain-of-thought reasoning, and insights into multi-modal reasoning validation and transferability.

---

## Paper 79: The Path Not Taken: RLVR Provably Learns Off the Principals

**Relevance Score:** 9/10

**Paper ID:** 2511.08567

**Authors:** Hanqing Zhu, Zhenyu Zhang, Hanxian Huang, DiJia Su, Zechun Liu (and 9 more)

**Institutions:** AI at Meta

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.08567)
- [arXiv](https://arxiv.org/abs/2511.08567)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) reliably improves the reasoning performance of large language models, yet it appears to modify only a small fraction of parameters. We revisit this paradox and show that sparsity is a surface artifact of a model-conditioned optimization bias: for a fixed pretrained model, updates consistently localize to preferred parameter regions, highly consistent across runs and largely invariant to datasets and RL recipes. We mechanistically explain these dynamics with a Three-Gate Theory: Gate I (KL Anchor) imposes a KL-constrained update; Gate II (Model Geometry) steers the step off principal directions into low-curvature, spectrum-preserving subspaces; and Gate III (Precision) hides micro-updates in non-preferred regions, making the off-principal bias appear as sparsity. We then validate this theory and, for the first time, provide a parameter-level characterization of RLVR's learning dynamics: RLVR learns off principal directions in weight space, achieving gains via minimal spectral drift, reduced principal-subspace rotation, and off-principal update alignment. In contrast, SFT targets principal weights, distorts the spectrum, and even lags RLVR.
  Together, these results provide the first parameter-space account of RLVR's training dynamics, revealing clear regularities in how parameters evolve. Crucially, we show that RL operates in a distinct optimization regime from SFT, so directly adapting SFT-era parameter-efficient fine-tuning (PEFT) methods can be flawed, as evidenced by our case studies on advanced sparse fine-tuning and LoRA variants. We hope this work charts a path toward a white-box understanding of RLVR and the design of geometry-aware, RLVR-native learning algorithms, rather than repurposed SFT-era heuristics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it focuses on Reinforcement Learning with Verifiable Rewards (RLVR), a method that improves reasoning performance in LLMs. The detailed analysis of RLVR's parameter-space dynamics and its distinct optimization regime provides critical insights into how reasoning correctness can be enhanced through targeted updates. The emphasis on verifiable rewards aligns directly with the user's query about verification-based feedback for self-reflection and refinement. Additionally, the Three-Gate Theory offers a conceptual framework that could inspire new approaches to reasoning validation.

**Key Connections to Your Query:**
- Reinforcement Learning with Verifiable Rewards (RLVR)
- Parameter-space dynamics for reasoning improvement
- Three-Gate Theory for optimization and reasoning validation

**Potential Value:**

The researcher can leverage RLVR's methods to design systems that use verifiable rewards for reasoning validation and refinement. The Three-Gate Theory provides a framework for understanding optimization dynamics, which could inform the development of automated metrics for logical correctness and groundedness.

---

## Paper 80: Stemming Hallucination in Language Models Using a Licensing Oracle

**Relevance Score:** 9/10

**Paper ID:** 2511.06073

**Authors:** Simeon Emanuilov, Richard Ackermann

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.06073)
- [arXiv](https://arxiv.org/abs/2511.06073)

**Abstract:**

Language models exhibit remarkable natural language generation capabilities
but remain prone to hallucinations, generating factually incorrect information
despite producing syntactically coherent responses. This study introduces the
Licensing Oracle, an architectural solution designed to stem hallucinations in
LMs by enforcing truth constraints through formal validation against structured
knowledge graphs. Unlike statistical approaches that rely on data scaling or
fine-tuning, the Licensing Oracle embeds a deterministic validation step into
the model's generative process, ensuring that only factually accurate claims
are made. We evaluated the effectiveness of the Licensing Oracle through
experiments comparing it with several state-of-the-art methods, including
baseline language model generation, fine-tuning for factual recall, fine-tuning
for abstention behavior, and retrieval-augmented generation (RAG). Our results
demonstrate that although RAG and fine-tuning improve performance, they fail to
eliminate hallucinations. In contrast, the Licensing Oracle achieved perfect
abstention precision (AP = 1.0) and zero false answers (FAR-NE = 0.0), ensuring
that only valid claims were generated with 89.1% accuracy in factual responses.
This work shows that architectural innovations, such as the Licensing Oracle,
offer a necessary and sufficient solution for hallucinations in domains with
structured knowledge representations, offering guarantees that statistical
methods cannot match. Although the Licensing Oracle is specifically designed to
address hallucinations in fact-based domains, its framework lays the groundwork
for truth-constrained generation in future AI systems, providing a new path
toward reliable, epistemically grounded models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses stemming hallucinations in language models using formal validation methods. The Licensing Oracle introduces deterministic validation against structured knowledge graphs, which aligns closely with the user's interest in formal methods, logical consistency checks, and verification-based feedback. The architectural innovation provides a concrete approach for ensuring reasoning correctness and faithfulness, making it a critical resource for the query.

**Key Connections to Your Query:**
- Formal validation against structured knowledge graphs
- Architectural solution for hallucination prevention

**Potential Value:**

The researcher can gain insights into deterministic validation techniques, explore the Licensing Oracle's methodology, and adapt its approach for logical correctness and verification-based feedback in reasoning tasks.

---

## Paper 81: Solving a Million-Step LLM Task with Zero Errors

**Relevance Score:** 9/10

**Paper ID:** 2511.09030

**Authors:** Elliot Meyerson, Giuseppe Paolo, Roberto Dailey, Hormoz Shahrzad, Olivier Francon (and 4 more)

**Institutions:** Cognizant

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.09030)
- [arXiv](https://arxiv.org/abs/2511.09030)

**Abstract:**

LLMs have achieved remarkable breakthroughs in reasoning, insights, and tool use, but chaining these abilities into extended processes at the scale of those routinely executed by humans, organizations, and societies has remained out of reach. The models have a persistent error rate that prevents scale-up: for instance, recent experiments in the Towers of Hanoi benchmark domain showed that the process inevitably becomes derailed after at most a few hundred steps. Thus, although LLM research is often still benchmarked on tasks with relatively few dependent logical steps, there is increasing attention on the ability (or inability) of LLMs to perform long range tasks. This paper describes MAKER, the first system that successfully solves a task with over one million LLM steps with zero errors, and, in principle, scales far beyond this level. The approach relies on an extreme decomposition of a task into subtasks, each of which can be tackled by focused microagents. The high level of modularity resulting from the decomposition allows error correction to be applied at each step through an efficient multi-agent voting scheme. This combination of extreme decomposition and error correction makes scaling possible. Thus, the results suggest that instead of relying on continual improvement of current LLMs, massively decomposed agentic processes (MDAPs) may provide a way to efficiently solve problems at the level of organizations and societies.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the challenge of scaling reasoning tasks in LLMs while maintaining logical correctness and error-free execution. The MAKER system's extreme decomposition of tasks into subtasks and the use of multi-agent voting for error correction align closely with the user's query on verification and validation of reasoning. The modular approach and emphasis on error correction provide valuable insights into designing robust reasoning systems.

**Key Connections to Your Query:**
- Extreme task decomposition for logical consistency
- Multi-agent voting for error correction
- Scalable reasoning processes in LLMs

**Potential Value:**

The researcher can learn how modular decomposition and voting mechanisms can be used to ensure logical correctness and scalability in reasoning tasks, directly contributing to the development of robust neuro-symbolic approaches and automated metrics for reasoning validation.

---

## Paper 82: ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents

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

This paper is highly relevant as it directly addresses the evaluation of reasoning in LLMs through the use of rubrics for assessing factual grounding, reasoning soundness, and clarity. The introduction of a complexity framework for categorizing tasks and the development of evaluation protocols align closely with the user's query on metrics for reasoning correctness and verification-based feedback. The benchmark and rubrics provide a structured approach to evaluating reasoning, which could be adapted or extended for neuro-symbolic methods, formal methods, and logical consistency checks.

**Key Connections to Your Query:**
- Rubric-based evaluation
- Complexity framework for reasoning tasks
- Assessment of reasoning soundness and factual grounding

**Potential Value:**

The researcher can gain insights into designing robust evaluation metrics and protocols for reasoning correctness and groundedness, as well as leveraging rubrics for verification-based feedback and refinement.

---

## Paper 83: MM-CRITIC: A Holistic Evaluation of Large Multimodal Models as Multimodal Critique

**Relevance Score:** 9/10

**Paper ID:** 2511.09067

**Authors:** Gailun Zeng, Ziyang Luo, Hongzhan Lin, Yuchen Tian, Kaixin Li (and 3 more)

**Institutions:** HKBU NLP Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.09067)
- [arXiv](https://arxiv.org/abs/2511.09067)
- [GitHub](https://github.com/MichealZeng0420/MM-Critic) (⭐ 0 stars)

**Abstract:**

The ability of critique is vital for models to self-improve and serve as reliable AI assistants. While extensively studied in language-only settings, multimodal critique of Large Multimodal Models (LMMs) remains underexplored despite their growing capabilities in tasks like captioning and visual reasoning. In this work, we introduce MM-CRITIC, a holistic benchmark for evaluating the critique ability of LMMs across multiple dimensions: basic, correction, and comparison. Covering 8 main task types and over 500 tasks, MM-CRITIC collects responses from various LMMs with different model sizes and is composed of 4471 samples. To enhance the evaluation reliability, we integrate expert-informed ground answers into scoring rubrics that guide GPT-4o in annotating responses and generating reference critiques, which serve as anchors for trustworthy judgments. Extensive experiments validate the effectiveness of MM-CRITIC and provide a comprehensive assessment of leading LMMs' critique capabilities under multiple dimensions. Further analysis reveals some key insights, including the correlation between response quality and critique, and varying critique difficulty across evaluation dimensions. Our code is available at https://github.com/MichealZeng0420/MM-Critic.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces MM-CRITIC, a benchmark for evaluating the critique ability of large multimodal models (LMMs) across multiple dimensions, including correction and comparison. The focus on critique and self-improvement aligns closely with the user's query regarding verification-based feedback for self-reflection and refinement. The integration of expert-informed ground answers and scoring rubrics for evaluation provides a structured approach to assessing reasoning correctness and logical consistency. Additionally, the paper offers insights into the correlation between response quality and critique, which could inform the development of automated metrics for logical correctness and faithfulness.

**Key Connections to Your Query:**
- Critique and self-reflection in LMMs
- Structured evaluation rubrics
- Correlation between response quality and reasoning critique

**Potential Value:**

The researcher can gain valuable insights into how critique mechanisms can be used for reasoning validation and refinement, and how structured rubrics can be applied to assess logical consistency and correctness. The benchmark methodology could inspire new approaches for detecting errors and improving reasoning in LLMs.

---

## Paper 84: MarsRL: Advancing Multi-Agent Reasoning System via Reinforcement Learning with Agentic Pipeline Parallelism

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

MarsRL directly addresses multi-agent reasoning systems and introduces reinforcement learning with agentic pipeline parallelism to refine solutions iteratively. This aligns closely with the user's query, particularly in the areas of verification-based feedback, reasoning refinement, and learning automated metrics for correctness. The paper's focus on agent-specific reward mechanisms and pipeline-inspired training offers valuable methodological insights for optimizing reasoning systems and detecting errors or invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Multi-agent reasoning systems with iterative refinement
- Agent-specific reward mechanisms for reasoning optimization
- Pipeline-inspired training for handling long trajectories

**Potential Value:**

The researcher can gain critical insights into multi-agent systems, iterative refinement processes, and reward-based optimization techniques for reasoning validation and refinement in LLMs.

---

## Paper 85: Experience-Guided Adaptation of Inference-Time Reasoning Strategies

**Relevance Score:** 9/10

**Paper ID:** 2511.11519

**Authors:** Adam Stein, Matthew Trager, Benjamin Bowman, Michael Kleinman, Aditya Chattopadhyay (and 2 more)

**Institutions:** Amazon Web Services

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.11519)
- [arXiv](https://arxiv.org/abs/2511.11519)

**Abstract:**

Enabling agentic AI systems to adapt their problem-solving approaches based on post-training interactions remains a fundamental challenge. While systems that update and maintain a memory at inference time have been proposed, existing designs only steer the system by modifying textual input to a language model or agent, which means that they cannot change sampling parameters, remove tools, modify system prompts, or switch between agentic and workflow paradigms. On the other hand, systems that adapt more flexibly require offline optimization and remain static once deployed. We present Experience-Guided Reasoner (EGuR), which generates tailored strategies -- complete computational procedures involving LLM calls, tools, sampling parameters, and control logic -- dynamically at inference time based on accumulated experience. We achieve this using an LLM-based meta-strategy -- a strategy that outputs strategies -- enabling adaptation of all strategy components (prompts, sampling parameters, tool configurations, and control logic). EGuR operates through two components: a Guide generates multiple candidate strategies conditioned on the current problem and structured memory of past experiences, while a Consolidator integrates execution feedback to improve future strategy generation. This produces complete, ready-to-run strategies optimized for each problem, which can be cached, retrieved, and executed as needed without wasting resources. Across five challenging benchmarks (AIME 2025, 3-SAT, and three Big Bench Extra Hard tasks), EGuR achieves up to 14% accuracy improvements over the strongest baselines while reducing computational costs by up to 111x, with both metrics improving as the system gains experience.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the query by presenting a system (EGuR) that dynamically adapts inference-time reasoning strategies based on accumulated experience and feedback. The concepts of strategy generation, feedback integration, and dynamic adaptation align closely with verification-based feedback and self-reflection mechanisms for LLMs. The methodology of using a meta-strategy to optimize reasoning processes and the structured memory for experience-guided adaptation are highly relevant to the user's research on improving reasoning correctness and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Dynamic adaptation of reasoning strategies
- Feedback integration for refinement
- Meta-strategy for optimizing reasoning

**Potential Value:**

The researcher can leverage the EGuR framework to develop systems that refine reasoning processes in LLMs using verification-based feedback and structured memory for self-reflection.

---

## Paper 86: Live-SWE-agent: Can Software Engineering Agents Self-Evolve on the Fly?

**Relevance Score:** 9/10

**Paper ID:** 2511.13646

**Authors:** Chunqiu Steven Xia, Zhe Wang, Yan Yang, Yuxiang Wei, Lingming Zhang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.13646)
- [arXiv](https://arxiv.org/abs/2511.13646)
- [GitHub](https://github.com/OpenAutoCoder/live-swe-agent) (⭐ 199 stars)

**Abstract:**

Large Language Models (LLMs) are reshaping almost all industries, including software engineering. In recent years, a number of LLM agents have been proposed to solve real-world software problems. Such software agents are typically equipped with a suite of coding tools and can autonomously decide the next actions to form complete trajectories to solve end-to-end software tasks. While promising, they typically require dedicated design and may still be suboptimal, since it can be extremely challenging and costly to exhaust the entire agent scaffold design space. Recognizing that software agents are inherently software themselves that can be further refined/modified, researchers have proposed a number of self-improving software agents recently, including the Darwin-Gödel Machine (DGM). Meanwhile, such self-improving agents require costly offline training on specific benchmarks and may not generalize well across different LLMs or benchmarks. In this paper, we propose Live-SWE-agent, the first live software agent that can autonomously and continuously evolve itself on-the-fly during runtime when solving real-world software problems. More specifically, Live-SWE-agent starts with the most basic agent scaffold with only access to bash tools (e.g., mini-SWE-agent), and autonomously evolves its own scaffold implementation while solving real-world software problems. Our evaluation on the widely studied SWE-bench Verified benchmark shows that Live-SWE-agent can achieve an impressive solve rate of 75.4% without test-time scaling, outperforming all existing open-source software agents and approaching the performance of the best proprietary solution. Moreover, Live-SWE-agent outperforms state-of-the-art manually crafted software agents on the recent SWE-Bench Pro benchmark, achieving the best-known solve rate of 45.8%.

### 🎯 Relevance Analysis

**Reasoning:**

Live-SWE-agent is highly relevant as it directly addresses the concept of self-evolving agents, focusing on autonomous refinement and evolution during runtime. The paper discusses how agents can improve themselves while solving real-world problems, which aligns closely with the user's interest in verification-based feedback, self-reflection, and refinement in reasoning. The methodology of starting with a basic scaffold and evolving autonomously is particularly valuable for designing systems that detect and correct errors or invalid steps in chain-of-thought reasoning. Additionally, the evaluation on a verified benchmark highlights the importance of logical correctness and faithfulness in autonomous decision-making.

**Key Connections to Your Query:**
- Autonomous refinement and self-evolution during runtime
- Error detection and correction in reasoning trajectories
- Evaluation on verified benchmarks for logical correctness

**Potential Value:**

The researcher can gain insights into designing self-evolving reasoning systems that autonomously detect and refine invalid steps, leveraging the scaffold evolution methodology and benchmark evaluation strategies.

---

## Paper 87: SafeGRPO: Self-Rewarded Multimodal Safety Alignment via Rule-Governed Policy Optimization

**Relevance Score:** 9/10

**Paper ID:** 2511.12982

**Authors:** Xuankun Rong, Wenke Huang, Tingfeng Wang, Daiguo Zhou, Bo Du (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.12982)
- [arXiv](https://arxiv.org/abs/2511.12982)
- [GitHub](https://github.com/XuankunRong/SafeGRPO) (⭐ 7 stars)

**Abstract:**

Multimodal large language models (MLLMs) have demonstrated impressive reasoning and instruction-following capabilities, yet their expanded modality space introduces new compositional safety risks that emerge from complex text-image interactions. Such cross-modal couplings can produce unsafe semantics even when individual inputs are benign, exposing the fragile safety awareness of current MLLMs. While recent works enhance safety by guiding models to reason about potential risks, unregulated reasoning traces may compromise alignment; although Group Relative Policy Optimization (GRPO) offers self-rewarded refinement without human supervision, it lacks verifiable signals for reasoning safety. To address this, we propose SafeGRPO a self-rewarded multimodal safety alignment framework that integrates rule-governed reward construction into GRPO, enabling interpretable and verifiable optimization of reasoning safety. Built upon the constructed SafeTag-VL-3K dataset with explicit visual, textual, and combined safety tags, SafeGRPO performs step-guided safety thinking to enforce structured reasoning and behavior alignment, substantially improving multimodal safety awareness, compositional robustness, and reasoning stability across diverse benchmarks without sacrificing general capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces SafeGRPO, a framework for multimodal safety alignment that integrates rule-governed reward construction into reasoning optimization. The explicit focus on structured reasoning, safety alignment, and verifiable optimization directly aligns with the user's interest in verification and validation of reasoning in LLMs and autonomous agents. The use of rule-based approaches and interpretable reasoning traces provides a strong connection to neuro-symbolic methods, formal methods, and logical consistency checks. Additionally, the emphasis on compositional robustness and reasoning stability is highly relevant to the query.

**Key Connections to Your Query:**
- Rule-governed reward construction for reasoning safety
- Structured reasoning and behavior alignment
- Verifiable optimization of reasoning processes

**Potential Value:**

The researcher could gain valuable insights into rule-based reasoning optimization and safety alignment techniques, which are directly applicable to verifying and validating reasoning in LLMs. The structured reasoning framework and compositional robustness methods could inspire new approaches for improving logical correctness and detecting errors in chain-of-thought reasoning.

---

## Paper 88: VIDEOP2R: Video Understanding from Perception to Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.11113

**Authors:** Yifan Jiang, Yueying Wang, Rui Zhao, Toufiq Parag, Zhimin Chen (and 2 more)

**Institutions:** Amazon

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.11113)
- [arXiv](https://arxiv.org/abs/2511.11113)

**Abstract:**

Reinforcement fine-tuning (RFT), a two-stage framework consisting of supervised fine-tuning (SFT) and reinforcement learning (RL) has shown promising results on improving reasoning ability of large language models (LLMs). Yet extending RFT to large video language models (LVLMs) remains challenging. We propose VideoP2R, a novel process-aware video RFT framework that enhances video reasoning by modeling perception and reasoning as distinct processes. In the SFT stage, we develop a three-step pipeline to generate VideoP2R-CoT-162K, a high-quality, process-aware chain-of-thought (CoT) dataset for perception and reasoning. In the RL stage, we introduce a novel process-aware group relative policy optimization (PA-GRPO) algorithm that supplies separate rewards for perception and reasoning. Extensive experiments show that VideoP2R achieves state-of-the-art (SotA) performance on six out of seven video reasoning and understanding benchmarks. Ablation studies further confirm the effectiveness of our process-aware modeling and PA-GRPO and demonstrate that model's perception output is information-sufficient for downstream reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in large video language models (LVLMs) and introduces a process-aware chain-of-thought (CoT) dataset and reinforcement fine-tuning framework. The focus on separating perception and reasoning processes aligns closely with the user's query on logical consistency checks and chain-of-thought reasoning validation. The novel process-aware group relative policy optimization (PA-GRPO) algorithm, which supplies separate rewards for perception and reasoning, could be adapted for reasoning correctness metrics and verification-based feedback in LLMs. The ablation studies and benchmarks provide valuable insights into evaluating reasoning quality.

**Key Connections to Your Query:**
- Process-aware modeling for reasoning validation
- Chain-of-thought dataset creation and reinforcement fine-tuning
- Metrics and rewards for reasoning correctness

**Potential Value:**

The researcher could leverage the process-aware modeling framework and PA-GRPO algorithm to design metrics for reasoning correctness and implement verification-based feedback mechanisms. The chain-of-thought dataset creation methodology could also inspire autoformalization approaches for reasoning validation.

---

## Paper 89: ATLAS: A High-Difficulty, Multidisciplinary Benchmark for Frontier Scientific Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.14366

**Authors:** Hongwei Liu, Junnan Liu, Shudong Liu, Haodong Duan, Yuqiang Li (and 31 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.14366)
- [arXiv](https://arxiv.org/abs/2511.14366)

**Abstract:**

The rapid advancement of Large Language Models (LLMs) has led to performance saturation on many established benchmarks, questioning their ability to distinguish frontier models. Concurrently, existing high-difficulty benchmarks often suffer from narrow disciplinary focus, oversimplified answer formats, and vulnerability to data contamination, creating a fidelity gap with real-world scientific inquiry. To address these challenges, we introduce ATLAS (AGI-Oriented Testbed for Logical Application in Science), a large-scale, high-difficulty, and cross-disciplinary evaluation suite composed of approximately 800 original problems. Developed by domain experts (PhD-level and above), ATLAS spans seven core scientific fields: mathematics, physics, chemistry, biology, computer science, earth science, and materials science. Its key features include: (1) High Originality and Contamination Resistance, with all questions newly created or substantially adapted to prevent test data leakage; (2) Cross-Disciplinary Focus, designed to assess models' ability to integrate knowledge and reason across scientific domains; (3) High-Fidelity Answers, prioritizing complex, open-ended answers involving multi-step reasoning and LaTeX-formatted expressions over simple multiple-choice questions; and (4) Rigorous Quality Control, employing a multi-stage process of expert peer review and adversarial testing to ensure question difficulty, scientific value, and correctness. We also propose a robust evaluation paradigm using a panel of LLM judges for automated, nuanced assessment of complex answers. Preliminary results on leading models demonstrate ATLAS's effectiveness in differentiating their advanced scientific reasoning capabilities. We plan to develop ATLAS into a long-term, open, community-driven platform to provide a reliable "ruler" for progress toward Artificial General Intelligence.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a benchmark designed to evaluate multi-step reasoning and logical application in scientific domains, which aligns closely with the user's query. The focus on high-fidelity answers, multi-step reasoning, and rigorous quality control provides valuable insights into metrics for reasoning correctness, logical consistency, and groundedness. The benchmark's cross-disciplinary nature and adversarial testing methods could also inspire approaches for detecting errors and invalid reasoning steps.

**Key Connections to Your Query:**
- Multi-step reasoning evaluation
- Metrics for reasoning correctness and logical consistency
- Adversarial testing for error detection

**Potential Value:**

The researcher can leverage the benchmark design and evaluation methods to develop frameworks for verifying and validating reasoning in LLMs and autonomous agents, particularly in scientific and multidisciplinary contexts.

---

## Paper 90: Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.16043

**Authors:** Peng Xia, Kaide Zeng, Jiaqi Liu, Can Qin, Fang Wu (and 3 more)

**Institutions:** University of North Carolina at Chapel Hill

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.16043)
- [arXiv](https://arxiv.org/abs/2511.16043)
- [GitHub](https://github.com/aiming-lab/Agent0) (⭐ 963 stars)

**Abstract:**

Large Language Model (LLM) Agents, often trained with Reinforcement Learning (RL), are constrained by a dependency on human-curated data, limiting scalability and tethering AI to human knowledge. Existing self-evolution frameworks offer an alternative but are typically restricted by the model's inherent capabilities and single-round interactions, hindering the development of complex curricula involving tool use or dynamic reasoning. We introduce Agent0, a fully autonomous framework that evolves high-performing agents without external data through multi-step co-evolution and seamless tool integration. Agent0 establishes a symbiotic competition between two agents initialized from the same base LLM: a curriculum agent that proposes increasingly challenging frontier tasks, and an executor agent that learns to solve them. We integrate external tools to enhance the executor's problem-solving capacity; this improvement, in turn, pressures the curriculum agent to construct more complex, tool-aware tasks. Through this iterative process, Agent0 establishes a self-reinforcing cycle that continuously produces high-quality curricula. Empirically, Agent0 substantially boosts reasoning capabilities, improving the Qwen3-8B-Base model by 18% on mathematical reasoning and 24% on general reasoning benchmarks. Code is available at https://github.com/aiming-lab/Agent0.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the evolution of reasoning capabilities in LLMs through autonomous frameworks and tool integration. The iterative co-evolution process and symbiotic competition between agents align closely with the query's focus on verification-based feedback and refinement. The paper also demonstrates improvements in reasoning benchmarks, which are relevant for metrics of correctness and logical consistency. The use of external tools for enhanced problem-solving could inspire methods for detecting errors or invalid steps in reasoning.

**Key Connections to Your Query:**
- Iterative co-evolution for reasoning refinement
- Tool integration for enhanced problem-solving
- Metrics for reasoning improvement

**Potential Value:**

The researcher can gain critical insights into autonomous reasoning refinement frameworks, methods for iterative feedback, and the role of tool integration in improving logical reasoning capabilities.

---

## Paper 91: DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research

**Relevance Score:** 9/10

**Paper ID:** 2511.19399

**Authors:** Rulin Shao, Akari Asai, Shannon Zejiang Shen, Hamish Ivison, Varsha Kishore (and 16 more)

**Institutions:** RL ReSearch

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19399)
- [arXiv](https://arxiv.org/abs/2511.19399)
- [GitHub](https://github.com/rlresearch/dr-tulu) (⭐ 509 stars)

**Abstract:**

Deep research models perform multi-step research to produce long-form, well-attributed answers. However, most open deep research models are trained on easily verifiable short-form QA tasks via reinforcement learning with verifiable rewards (RLVR), which does not extend to realistic long-form tasks. We address this with Reinforcement Learning with Evolving Rubrics (RLER), in which we construct and maintain rubrics that co-evolve with the policy model during training; this allows the rubrics to incorporate information that the model has newly explored and to provide discriminative, on-policy feedback. Using RLER, we develop Deep Research Tulu (DR Tulu-8B), the first open model that is directly trained for open-ended, long-form deep research. Across four long-form deep research benchmarks in science, healthcare and general domains, DR Tulu substantially outperforms existing open deep research models, and matches or exceeds proprietary deep research systems, while being significantly smaller and cheaper per query. To facilitate future research, we release all data, models, and code, including our new MCP-based agent infrastructure for deep research systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it introduces Reinforcement Learning with Evolving Rubrics (RLER), a framework for constructing and maintaining rubrics that evolve alongside the policy model during training. This approach aligns closely with verification-based feedback for self-reflection and refinement in reasoning validation. The paper's focus on long-form deep research tasks and the use of evolving rubrics to provide discriminative, on-policy feedback could be directly adapted to assess reasoning correctness, logical consistency, and faithfulness in LLMs. Additionally, the infrastructure for deep research systems and benchmarks could offer valuable resources for evaluating reasoning in autonomous agents.

**Key Connections to Your Query:**
- Reinforcement Learning with Evolving Rubrics (RLER)
- Verification-based feedback for self-reflection and refinement
- Infrastructure and benchmarks for deep research systems

**Potential Value:**

The researcher could leverage the RLER framework to design adaptive rubrics for reasoning validation and refinement in LLMs. The paper's methodologies and benchmarks could inspire new approaches for evaluating reasoning correctness, logical consistency, and faithfulness in autonomous agents.

---

## Paper 92: Representational Stability of Truth in Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2511.19166

**Authors:** Samantha Dies, Courtney Maynard, Germans Savcisens, Tina Eliassi-Rad

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19166)
- [arXiv](https://arxiv.org/abs/2511.19166)

**Abstract:**

Large language models (LLMs) are widely used for factual tasks such as "What treats asthma?" or "What is the capital of Latvia?". However, it remains unclear how stably LLMs encode distinctions between true, false, and neither-true-nor-false content in their internal probabilistic representations. We introduce representational stability as the robustness of an LLM's veracity representations to perturbations in the operational definition of truth. We assess representational stability by (i) training a linear probe on an LLM's activations to separate true from not-true statements and (ii) measuring how its learned decision boundary shifts under controlled label changes. Using activations from sixteen open-source models and three factual domains, we compare two types of neither statements. The first are fact-like assertions about entities we believe to be absent from any training data. We call these unfamiliar neither statements. The second are nonfactual claims drawn from well-known fictional contexts. We call these familiar neither statements. The unfamiliar statements induce the largest boundary shifts, producing up to 40% flipped truth judgements in fragile domains (such as word definitions), while familiar fictional statements remain more coherently clustered and yield smaller changes (leq 8.2%). These results suggest that representational stability stems more from epistemic familiarity than from linguistic form. More broadly, our approach provides a diagnostic for auditing and training LLMs to preserve coherent truth assignments under semantic uncertainty, rather than optimizing for output accuracy alone.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the stability of truth representations in LLMs, which is a critical aspect of reasoning verification and validation. The introduction of representational stability as a diagnostic tool aligns closely with the user's interest in metrics for reasoning correctness and logical consistency checks. The use of linear probes to assess truth judgements and the analysis of boundary shifts under controlled label changes provide methodological insights that could be adapted for detecting errors, hallucinations, or invalid steps in chain-of-thought reasoning. The distinction between unfamiliar and familiar neither statements offers conceptual insights into epistemic familiarity, which could inform approaches for grounding and faithfulness in reasoning.

**Key Connections to Your Query:**
- Representational stability as a diagnostic tool
- Linear probes for assessing truth judgements
- Analysis of boundary shifts under label changes

**Potential Value:**

The researcher can gain valuable methods for auditing reasoning correctness and logical consistency in LLMs, as well as conceptual insights into grounding and epistemic familiarity.

---

## Paper 93: Agent0-VL: Exploring Self-Evolving Agent for Tool-Integrated Vision-Language Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.19900

**Authors:** Jiaqi Liu, Kaiwen Xiong, Peng Xia, Yiyang Zhou, Haonian Ji (and 4 more)

**Institutions:** University of North Carolina at Chapel Hill

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.19900)
- [arXiv](https://arxiv.org/abs/2511.19900)
- [GitHub](https://github.com/aiming-lab/Agent0/tree/main/Agent0-VL) (⭐ 962 stars)

**Abstract:**

Vision-language agents have achieved remarkable progress in a variety of multimodal reasoning tasks; however, their learning remains constrained by the limitations of human-annotated supervision. Recent self-rewarding approaches attempt to overcome this constraint by allowing models to act as their own critics or reward providers. Yet, purely text-based self-evaluation struggles to verify complex visual reasoning steps and often suffers from evaluation hallucinations. To address these challenges, inspired by recent advances in tool-integrated reasoning, we propose Agent0-VL, a self-evolving vision-language agent that achieves continual improvement with tool-integrated reasoning. Agent0-VL incorporates tool usage not only into reasoning but also into self-evaluation and self-repair, enabling the model to introspect, verify, and refine its reasoning through evidence-grounded analysis. It unifies two synergistic roles within a single LVLM: a Solver that performs multi-turn tool-integrated reasoning, and a Verifier that generates structured feedback and fine-grained self-rewards through tool-grounded critique. These roles interact through a Self-Evolving Reasoning Cycle, where tool-based verification and reinforcement learning jointly align the reasoning and evaluation distributions for stable self-improvement. Through this zero-external-reward evolution, Agent0-VL aligns its reasoning and verification behaviors without any human annotation or external reward models, achieving continual self-improvement. Experiments on geometric problem solving and visual scientific analysis show that Agent0-VL achieves an 12.5% improvement over the base model. Our code is available at https://github.com/aiming-lab/Agent0/Agent0-VL{this https URL}.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses self-evaluation, verification, and refinement in reasoning for vision-language agents. The proposed Agent0-VL framework incorporates tool-based verification and self-repair mechanisms, which align closely with the query's focus on logical consistency checks, verification-based feedback, and self-reflection. The Self-Evolving Reasoning Cycle and tool-integrated critique provide concrete methods for reasoning validation and refinement.

**Key Connections to Your Query:**
- Tool-based verification and self-repair mechanisms
- Self-Evolving Reasoning Cycle for continual improvement
- Structured feedback and fine-grained self-rewards

**Potential Value:**

The researcher can directly apply the methods and frameworks from this paper to develop systems for reasoning validation, self-reflection, and refinement in LLMs and autonomous agents.

---

## Paper 94: Cognitive Foundations for Reasoning and Their Manifestation in LLMs

**Relevance Score:** 9/10

**Paper ID:** 2511.16660

**Authors:** Priyanka Kargupta, Shuyue Stella Li, Haocheng Wang, Jinu Lee, Shan Chen (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.16660)
- [arXiv](https://arxiv.org/abs/2511.16660)
- [GitHub](https://github.com/pkargupta/cognitive_foundations/) (⭐ 26 stars)

**Abstract:**

Large language models (LLMs) solve complex problems yet fail on simpler variants, suggesting they achieve correct outputs through mechanisms fundamentally different from human reasoning. To understand this gap, we synthesize cognitive science research into a taxonomy of 28 cognitive elements spanning reasoning invariants, meta-cognitive controls, representations for organizing reasoning & knowledge, and transformation operations. We introduce a fine-grained evaluation framework and conduct the first large-scale empirical analysis of 192K traces from 18 models across text, vision, and audio, complemented by 54 human think-aloud traces, which we make publicly available. We find that models under-utilize cognitive elements correlated with success, narrowing to rigid sequential processing on ill-structured problems where diverse representations and meta-cognitive monitoring are critical. Human traces show more abstraction and conceptual processing, while models default to surface-level enumeration. Meta-analysis of 1.6K LLM reasoning papers reveals the research community concentrates on easily quantifiable elements (sequential organization: 55%, decomposition: 60%) but neglecting meta-cognitive controls (self-awareness: 16%) that correlate with success. Models possess behavioral repertoires associated with success but fail to deploy them spontaneously. Leveraging these patterns, we develop test-time reasoning guidance that automatically scaffold successful structures, improving performance by up to 66.7% on complex problems. By establishing a shared vocabulary between cognitive science and LLM research, our framework enables systematic diagnosis of reasoning failures and principled development of models that reason through robust cognitive mechanisms rather than spurious shortcuts, while providing tools to test theories of human cognition at scale.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the cognitive foundations of reasoning in LLMs and introduces a taxonomy of cognitive elements relevant to reasoning. The fine-grained evaluation framework and empirical analysis of reasoning traces provide valuable methodologies for assessing reasoning correctness and logical consistency. The paper highlights gaps in meta-cognitive controls and reasoning invariants, which are critical for verification and validation. Additionally, the test-time reasoning guidance proposed in the paper aligns with the user's interest in verification-based feedback for self-reflection and refinement. The meta-analysis of reasoning papers offers conceptual insights into current research trends and areas for improvement.

**Key Connections to Your Query:**
- Taxonomy of cognitive elements
- Fine-grained evaluation framework
- Meta-cognitive controls
- Test-time reasoning guidance

**Potential Value:**

The researcher can learn about cognitive elements that influence reasoning success, methods for evaluating reasoning traces, and approaches for scaffolding reasoning structures to improve logical correctness and faithfulness.

---

## Paper 95: SPHINX: A Synthetic Environment for Visual Perception and Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2511.20814

**Authors:** Md Tanvirul Alam, Saksham Aggarwal, Justin Yang Chae, Nidhi Rastogi

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.20814)
- [arXiv](https://arxiv.org/abs/2511.20814)
- [GitHub](https://github.com/xashru/sphinx) (⭐ 0 stars)

**Abstract:**

We present Sphinx, a synthetic environment for visual perception and reasoning that targets core cognitive primitives. Sphinx procedurally generates puzzles using motifs, tiles, charts, icons, and geometric primitives, each paired with verifiable ground-truth solutions, enabling both precise evaluation and large-scale dataset construction. The benchmark covers 25 task types spanning symmetry detection, geometric transformations, spatial reasoning, chart interpretation, and sequence prediction. Evaluating recent large vision-language models (LVLMs) shows that even state-of-the-art GPT-5 attains only 51.1% accuracy, well below human performance. Finally, we demonstrate that reinforcement learning with verifiable rewards (RLVR) substantially improves model accuracy on these tasks and yields gains on external visual reasoning benchmarks, highlighting its promise for advancing multimodal reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces SPHINX, a synthetic environment for visual perception and reasoning, with verifiable ground-truth solutions. The focus on precise evaluation and reinforcement learning with verifiable rewards aligns closely with the query's emphasis on metrics for reasoning correctness, logical consistency checks, and verification-based feedback. The benchmark tasks, such as spatial reasoning and sequence prediction, could be adapted to test logical correctness and faithfulness in LLMs and autonomous agents. The use of verifiable rewards for improving reasoning accuracy is particularly valuable.

**Key Connections to Your Query:**
- Synthetic environment for reasoning evaluation
- Verifiable ground-truth solutions for precise evaluation
- Reinforcement learning with verifiable rewards

**Potential Value:**

The researcher can leverage SPHINX's framework and benchmarks to design experiments for validating reasoning correctness and logical consistency in LLMs and autonomous agents.

---

## Paper 96: Agentic Learner with Grow-and-Refine Multimodal Semantic Memory

**Relevance Score:** 9/10

**Paper ID:** 2511.21678

**Authors:** Weihao Bo, Shan Zhang, Yanpeng Sun, Jingjing Wu, Qunyi Xie (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2511.21678)
- [arXiv](https://arxiv.org/abs/2511.21678)
- [GitHub](https://github.com/weihao-bo/ViLoMem) (⭐ 36 stars)

**Abstract:**

MLLMs exhibit strong reasoning on isolated queries, yet they operate de novo -- solving each problem independently and often repeating the same mistakes. Existing memory-augmented agents mainly store past trajectories for reuse. However, trajectory-based memory suffers from brevity bias, gradually losing essential domain knowledge. More critically, even in truly multimodal problem-solving settings, it records only a single-modality trace of past behavior, failing to preserve how visual attention and logical reasoning jointly contributed to the solution. This is fundamentally misaligned with human cognition: semantic memory is both multimodal and integrated, preserving visual and abstract knowledge through coordinated but distinct representational streams. We thus introduce ViLoMem, a dual-stream memory framework that constructs compact, schema-based memory. It separately encodes visual distraction patterns and logical reasoning errors, enabling MLLMs to learn from their successful and failed experiences. Following a grow-and-refine principle, the system incrementally accumulates and updates multimodal semantic knowledge -- preserving stable, generalizable strategies while avoiding catastrophic forgetting. Across six multimodal benchmarks, ViLoMem consistently improves pass@1 accuracy and substantially reduces repeated visual and logical errors. Ablations confirm the necessity of dual-stream memory with explicit distraction--hallucination separation, demonstrating the value of error-aware multimodal memory for lifelong and cross-domain agentic learning. Our project page will be available at https://weihao-bo.github.io/ViLoMeo-page.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reasoning errors, logical consistency, and self-reflection in memory-augmented agents. The proposed ViLoMem framework, which separates visual distraction patterns and logical reasoning errors, aligns closely with the user's interest in detecting errors and invalid steps in reasoning. The grow-and-refine principle for multimodal semantic memory offers a novel approach for self-reflection and refinement, which could be adapted for verification-based feedback mechanisms. The explicit focus on reducing repeated logical errors and improving reasoning accuracy makes this paper particularly valuable for the user's research.

**Key Connections to Your Query:**
- Detection of reasoning errors
- Self-reflection and refinement
- Dual-stream memory for logical consistency

**Potential Value:**

The researcher can leverage the ViLoMem framework to design systems that improve reasoning correctness through memory-based self-reflection and refinement. The separation of distraction and reasoning errors could inspire new metrics for logical correctness and faithfulness.

---

## Paper 97: TruthRL: Incentivizing Truthful LLMs via Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.25760

**Authors:** Zhepei Wei, Xiao Yang, Kai Sun, Jiaqi Wang, Rulin Shao (and 10 more)

**Institutions:** AI at Meta

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25760)
- [arXiv](https://arxiv.org/abs/2509.25760)

**Abstract:**

While large language models (LLMs) have demonstrated strong performance on
factoid question answering, they are still prone to hallucination and
untruthful responses, particularly when tasks demand information outside their
parametric knowledge. Indeed, truthfulness requires more than accuracy --
models must also recognize uncertainty and abstain when unsure to avoid
hallucinations. This presents a fundamental challenge for existing methods:
approaches that optimize for accuracy often amplify hallucinations, while those
that encourage abstention can become overly conservative, sacrificing correct
answers. Both extremes ultimately compromise truthfulness. In this work, we
present TruthRL, a general reinforcement learning (RL) framework that directly
optimizes the truthfulness of LLMs. Specifically, we implement TruthRL using
GRPO with a simple yet effective ternary reward that distinguishes correct
answers, hallucinations, and abstentions. It incentivizes models to reduce
hallucinations not only by providing correct responses, but also by enabling
abstention when uncertain, thereby improving truthfulness. Extensive
experiments across four knowledge-intensive benchmarks show that, compared to
vanilla RL, TruthRL significantly reduces hallucinations by 28.9% and improves
truthfulness by 21.1%, with consistent gains across various backbone models
(e.g., Qwen, Llama) under both retrieval and non-retrieval setups. In-depth
ablation study demonstrates that vanilla accuracy-driven methods, such as
supervised fine-tuning or RL with a binary reward, struggle to balance factual
correctness and uncertainty. In contrast, our proposed truthfulness-driven
TruthRL achieves strong performance in both accuracy and truthfulness,
underscoring the importance of learning objective design for developing
truthful LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the challenge of hallucinations and untruthful responses in LLMs, which aligns closely with the user's query on detecting errors and invalid steps in reasoning. The TruthRL framework optimizes truthfulness using reinforcement learning with a ternary reward system that distinguishes correct answers, hallucinations, and abstentions. This approach provides a concrete method for incentivizing logical correctness and faithfulness in reasoning processes. Additionally, the paper's focus on reducing hallucinations and improving truthfulness through abstention mechanisms offers valuable insights for verification-based feedback and self-reflection in autonomous agents.

**Key Connections to Your Query:**
- Detecting hallucinations and invalid steps in reasoning
- Optimizing truthfulness and logical correctness
- Reinforcement learning for reasoning validation

**Potential Value:**

The researcher can leverage the TruthRL framework to design systems that incentivize logical correctness and reduce hallucinations, as well as explore abstention mechanisms for improving reasoning validation and self-reflection.

---

## Paper 98: Rethinking Reward Models for Multi-Domain Test-Time Scaling

**Relevance Score:** 9/10

**Paper ID:** 2510.00492

**Authors:** Dong Bok Lee, Seanie Lee, Sangwoo Park, Minki Kang, Jinheon Baek (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.00492)
- [arXiv](https://arxiv.org/abs/2510.00492)
- [GitHub](https://github.com/db-Lee/Multi-RM) (⭐ 14 stars)

**Abstract:**

The reliability of large language models (LLMs) during test-time scaling is
often assessed with external verifiers or reward models that
distinguish correct reasoning from flawed logic. Prior work generally assumes
that process reward models (PRMs), which score every intermediate reasoning
step, outperform outcome reward models (ORMs) that assess only the final
answer. This view is based mainly on evidence from narrow, math-adjacent
domains. We present the first unified evaluation of four reward model variants,
discriminative ORM and PRM (\DisORM, \DisPRM) and generative ORM and PRM
(\GenORM, \GenPRM), across 14 diverse domains. Contrary to conventional wisdom,
we find that (i) \DisORM performs on par with \DisPRM, (ii) \GenPRM is not
competitive, and (iii) overall, \GenORM is the most robust, yielding
significant and consistent gains across every tested domain. We attribute this
to PRM-style stepwise scoring, which inherits label noise from LLM
auto-labeling and has difficulty evaluating long reasoning trajectories,
including those involving self-correcting reasoning. Our theoretical analysis
shows that step-wise aggregation compounds errors as reasoning length grows,
and our empirical observations confirm this effect. These findings challenge
the prevailing assumption that fine-grained supervision is always better and
support generative outcome verification for multi-domain deployment. We
publicly release our code, datasets, and checkpoints at
https://github.com/db-Lee/Multi-RM{\small\texttt{https://github.com/db-Lee/Multi-RM}}
to facilitate future research in multi-domain settings.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the reliability of reasoning in LLMs through reward models, comparing process reward models (PRMs) and outcome reward models (ORMs). It provides a unified evaluation across diverse domains and challenges assumptions about fine-grained supervision versus outcome-based verification. The findings on generative outcome verification and stepwise aggregation errors are highly relevant to the user's query, particularly in the context of metrics for reasoning correctness, logical consistency checks, and verification-based feedback for refinement.

**Key Connections to Your Query:**
- Evaluation of reward models for reasoning verification
- Insights into stepwise aggregation errors and outcome-based verification

**Potential Value:**

The researcher could use the paper's findings to refine metrics for reasoning correctness and explore generative outcome verification as a robust approach for multi-domain reasoning validation.

---

## Paper 99: Thinking Sparks!: Emergent Attention Heads in Reasoning Models During
  Post Training

**Relevance Score:** 9/10

**Paper ID:** 2509.25758

**Authors:** Yein Park, Minbyul Jeong, Jaewoo Kang

**Institutions:** Korea University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25758)
- [arXiv](https://arxiv.org/abs/2509.25758)

**Abstract:**

The remarkable capabilities of modern large reasoning models are largely
unlocked through post-training techniques such as supervised fine-tuning and
reinforcement learning. However, the architectural mechanisms behind such
improvements remain largely opaque. In this work, we use circuit analysis to
demonstrate that post-training for complex reasoning sparks the emergence of
novel, functionally specialized attention heads. These heads collectively
support structured reasoning and computation. Our comparative analysis across
Qwen families and DeepSeek-distilled model reveals that these emergent heads
evolve differently under different training regimes. Distillation and SFT
foster a cumulative addition of stable reasoning heads. In contrast, group
relative policy optimization operates in a dynamic search mode: relatively few
attention heads are iteratively activated, evaluated, and pruned, with their
survival closely tracking fluctuations in the task reward signal. Furthermore,
we find that controllable think on/off models do not possess dedicated thinking
heads. Instead, turning off explicit reasoning triggers a broader-but less
efficient-set of compensatory heads. Through ablation and qualitative analyses,
we connect these circuit-level dynamics to a crucial performance trade-off:
strengthened heads enable sophisticated problem-solving strategies for
difficult problems but can also introduce over-thinking failure modes, such as
calculation errors or logical loops on simpler tasks. These findings connect
circuit-level dynamics to macro-level performance, identifying an inherent
tension where complex reasoning comes at the cost of elementary computations.
More broadly, our work points to future directions for training policy design,
emphasizing the need to balance the development of effective reasoning
strategies with the assurance of reliable, flawless execution.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs by analyzing the emergence of attention heads during post-training and their role in structured reasoning. The discussion on circuit-level dynamics, performance trade-offs, and over-thinking failure modes aligns closely with the user's interest in verification and validation of reasoning. The paper provides insights into how reasoning mechanisms evolve and how they can be optimized, which could inspire methods for detecting errors, logical inconsistencies, and hallucinations in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Emergent attention heads in reasoning models
- Post-training dynamics and optimization
- Detection of reasoning errors and over-thinking failure modes

**Potential Value:**

The researcher can leverage the findings to understand reasoning mechanisms in LLMs and explore techniques for validating logical correctness and detecting invalid steps in reasoning.

---

## Paper 100: Benefits and Pitfalls of Reinforcement Learning for Language Model
  Planning: A Theoretical Perspective

**Relevance Score:** 9/10

**Paper ID:** 2509.22613

**Authors:** Siwei Wang, Yifei Shen, Haoran Sun, Shi Feng, Shang-Hua Teng (and 3 more)

**Institutions:** Microsoft Research

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.22613)
- [arXiv](https://arxiv.org/abs/2509.22613)

**Abstract:**

Recent reinforcement learning (RL) methods have substantially enhanced the
planning capabilities of Large Language Models (LLMs), yet the theoretical
basis for their effectiveness remains elusive. In this work, we investigate
RL's benefits and limitations through a tractable graph-based abstraction,
focusing on policy gradient (PG) and Q-learning methods. Our theoretical
analyses reveal that supervised fine-tuning (SFT) may introduce
co-occurrence-based spurious solutions, whereas RL achieves correct planning
primarily through exploration, underscoring exploration's role in enabling
better generalization. However, we also show that PG suffers from diversity
collapse, where output diversity decreases during training and persists even
after perfect accuracy is attained. By contrast, Q-learning provides two key
advantages: off-policy learning and diversity preservation at convergence. We
further demonstrate that careful reward design is necessary to prevent reward
hacking in Q-learning. Finally, applying our framework to the real-world
planning benchmark Blocksworld, we confirm that these behaviors manifest in
practice.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it provides a theoretical perspective on reinforcement learning (RL) methods for improving planning capabilities in LLMs. The exploration of policy gradient and Q-learning methods, along with their benefits and limitations, directly connects to the user's query on verification-based feedback for self-reflection and refinement. The paper also discusses reward design to prevent reward hacking, which aligns with the user's interest in metrics for reasoning correctness and logical consistency. Additionally, the theoretical insights into diversity collapse and generalization are valuable for understanding and improving reasoning processes in LLMs.

**Key Connections to Your Query:**
- Theoretical insights into reinforcement learning for reasoning refinement
- Reward design to prevent reward hacking
- Exploration's role in improving generalization and reasoning correctness

**Potential Value:**

The researcher can gain critical insights into how reinforcement learning methods can be used to refine reasoning processes, design effective feedback mechanisms, and improve logical consistency in LLMs.

---

## Paper 101: CORRECT: COndensed eRror RECognition via knowledge Transfer in
  multi-agent systems

**Relevance Score:** 9/10

**Paper ID:** 2509.24088

**Authors:** Yifan Yu, Moyan Li, Shaoyuan Xu, Jinmiao Fu, Xinhai Hou (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.24088)
- [arXiv](https://arxiv.org/abs/2509.24088)

**Abstract:**

Multi-agent systems (MAS) are increasingly capable of tackling complex
real-world tasks, yet their reliance on inter-agent coordination, tool use, and
long-horizon reasoning makes error recognition particularly challenging. Minor
errors can propagate across agents, escalating into task failures while
producing long, intertwined execution trajectories that impose significant
costs for both human developers and automated systems to debug and analyze. Our
key insight is that, despite surface differences in failure trajectories (e.g.,
logs), MAS errors often recur with similar structural patterns. This paper
presents CORRECT, the first lightweight, training-free framework that leverages
an online cache of distilled error schemata to recognize and transfer knowledge
of failure structures across new requests. This cache-based reuse allows LLMs
to perform targeted error localization at inference time, avoiding the need for
expensive retraining while adapting to dynamic MAS deployments in subseconds.
To support rigorous study in this domain, we also introduce CORRECT-Error, a
large-scale dataset of over 2,000 annotated trajectories collected through a
novel error-injection pipeline guided by real-world distributions, and further
validated through human evaluation to ensure alignment with natural failure
patterns. Experiments across seven diverse MAS applications show that CORRECT
improves step-level error localization up to 19.8% over existing advances while
at near-zero overhead, substantially narrowing the gap between automated and
human-level error recognition.

### 🎯 Relevance Analysis

**Reasoning:**

The paper directly addresses error recognition and localization in multi-agent systems, which aligns closely with the user's query on detecting errors and invalid reasoning steps in autonomous agents. The CORRECT framework leverages structural patterns of errors and knowledge transfer for targeted error localization, which could be highly relevant for verifying and validating reasoning in LLMs. Additionally, the introduction of a dataset (CORRECT-Error) and the lightweight, training-free approach provide practical tools and methodologies that could be adapted to reasoning validation tasks.

**Key Connections to Your Query:**
- Error recognition in multi-agent systems
- Knowledge transfer for error localization
- Lightweight, training-free framework

**Potential Value:**

The researcher could gain critical insights into error recognition frameworks, structural error patterns, and practical methodologies for reasoning validation in LLMs and autonomous agents. The dataset and framework could also serve as valuable resources for experimentation and adaptation.

---

## Paper 102: Why Can't Transformers Learn Multiplication? Reverse-Engineering Reveals
  Long-Range Dependency Pitfalls

**Relevance Score:** 9/10

**Paper ID:** 2510.00184

**Authors:** Xiaoyan Bai, Itamar Pres, Yuntian Deng, Chenhao Tan, Stuart Shieber (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.00184)
- [arXiv](https://arxiv.org/abs/2510.00184)
- [GitHub](https://github.com/ajyl/icot) (⭐ 9 stars)

**Abstract:**

Language models are increasingly capable, yet still fail at a seemingly
simple task of multi-digit multiplication. In this work, we study why, by
reverse-engineering a model that successfully learns multiplication via
implicit chain-of-thought, and report three findings: (1) Evidence of
long-range structure: Logit attributions and linear probes indicate that the
model encodes the necessary long-range dependencies for multi-digit
multiplication. (2) Mechanism: the model encodes long-range dependencies using
attention to construct a directed acyclic graph to ``cache'' and ``retrieve''
pairwise partial products. (3) Geometry: the model implements partial products
in attention heads by forming Minkowski sums between pairs of digits, and
digits are represented using a Fourier basis, both of which are intuitive and
efficient representations that the standard fine-tuning model lacks. With these
insights, we revisit the learning dynamics of standard fine-tuning and find
that the model converges to a local optimum that lacks the required long-range
dependencies. We further validate this understanding by introducing an
auxiliary loss that predicts the ``running sum'' via a linear regression probe,
which provides an inductive bias that enables the model to successfully learn
multi-digit multiplication. In summary, by reverse-engineering the mechanisms
of an implicit chain-of-thought model we uncover a pitfall for learning
long-range dependencies in Transformers and provide an example of how the
correct inductive bias can address this issue.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly investigates reasoning mechanisms in Transformers, specifically focusing on long-range dependencies and implicit chain-of-thought reasoning. It provides insights into the pitfalls of learning long-range dependencies and introduces an auxiliary loss to improve reasoning performance. These findings align closely with the user's query, particularly in the context of autoformalization of chain-of-thought reasoning, metrics for reasoning correctness, and verification-based feedback for refinement.

**Key Connections to Your Query:**
- Reverse-engineering implicit chain-of-thought reasoning
- Insights into learning dynamics and long-range dependencies
- Introduction of auxiliary loss for reasoning improvement

**Potential Value:**

The researcher can gain critical insights into the mechanisms of chain-of-thought reasoning and explore how auxiliary losses and inductive biases can be used to enhance reasoning correctness and logical consistency in LLMs.

---

## Paper 103: Boolean Satisfiability via Imitation Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.25411

**Authors:** Zewei Zhang, Huan Liu, Yuanhao Yu, Jun Chen, Xiangyu Xu

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25411)
- [arXiv](https://arxiv.org/abs/2509.25411)
- [GitHub](https://github.com/zewei-Zhang/ImitSAT) (⭐ 1 stars)

**Abstract:**

We propose ImitSAT, a branching policy for conflict-driven clause learning
(CDCL) solvers based on imitation learning for the Boolean satisfiability
problem (SAT). Unlike previous methods that predict instance-level signals to
improve CDCL branching indirectly, or rely on reinforcement learning and
insufficient CDCL information to enhance branching, ImitSAT learns from expert
KeyTrace that collapses a full run into the sequence of surviving decisions.
Replaying a KeyTrace on the same instance is nearly conflict-free, providing
dense decision-level supervision and directly reducing propagations -- the
dominant contributor to wall-clock time. This prefix-conditioned supervision
enables ImitSAT to reproduce high-quality branches without exploration,
yielding faster convergence, stable training, and seamless integration into
CDCL. Extensive experiments demonstrate that ImitSAT reduces propagation counts
and runtime, outperforming state-of-the-art learned approaches. We released the
source code and trained model at https://github.com/zewei-Zhang/ImitSAT

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the query topic through its focus on Boolean satisfiability and the use of imitation learning for CDCL solvers. The proposed ImitSAT method provides dense decision-level supervision and reduces propagations, which aligns with the goals of verifying logical consistency and optimizing reasoning processes. The use of KeyTrace for collapsing runs into surviving decisions offers a methodological approach that could be adapted for detecting errors or invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Imitation learning for logical consistency checks
- KeyTrace for dense decision-level supervision
- Optimizing reasoning processes in CDCL solvers

**Potential Value:**

The researcher can learn techniques for improving logical consistency checks, leveraging imitation learning for reasoning validation, and adapting KeyTrace methodology for error detection in chain-of-thought reasoning.

---

## Paper 104: RLP: Reinforcement as a Pretraining Objective

**Relevance Score:** 9/10

**Paper ID:** 2510.01265

**Authors:** Ali Hatamizadeh, Syeda Nahida Akter, Shrimai Prabhumoye, Jan Kautz, Mostofa Patwary (and 3 more)

**Institutions:** NVIDIA

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.01265)
- [arXiv](https://arxiv.org/abs/2510.01265)
- [GitHub](https://github.com/NVlabs/RLP) (⭐ 221 stars)

**Abstract:**

The dominant paradigm for training large reasoning models starts with
pre-training using next-token prediction loss on vast amounts of data.
Reinforcement learning, while powerful in scaling reasoning, is introduced only
as the very last phase of post-training, preceded by supervised fine-tuning.
While dominant, is this an optimal way of training? In this paper, we present
RLP, an information-driven reinforcement pretraining objective, that brings the
core spirit of reinforcement learning -- exploration -- to the last phase of
pretraining. The key idea is to treat chain-of-thought as an exploratory
action, with rewards computed based on the information gain it provides for
predicting future tokens. This training objective essentially encourages the
model to think for itself before predicting what comes next, thus teaching an
independent thinking behavior earlier in the pretraining. More concretely, the
reward signal measures the increase in log-likelihood of the next token when
conditioning on both context and a sampled reasoning chain, compared to
conditioning on context alone. This approach yields a verifier-free dense
reward signal, allowing for efficient training for the full document stream
during pretraining. Specifically, RLP reframes reinforcement learning for
reasoning as a pretraining objective on ordinary text, bridging the gap between
next-token prediction and the emergence of useful chain-of-thought reasoning.
Pretraining with RLP on Qwen3-1.7B-Base lifts the overall average across an
eight-benchmark math-and-science suite by 19%. With identical post-training,
the gains compound, with the largest improvements on reasoning-heavy tasks such
as AIME25 and MMLU-Pro. Applying RLP to the hybrid Nemotron-Nano-12B-v2
increases the overall average from 42.81% to 61.32% and raises the average on
scientific reasoning by 23%, demonstrating scalability across architectures and
model sizes.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs through the introduction of RLP, a reinforcement-based pretraining objective that encourages exploratory chain-of-thought reasoning. The use of rewards based on information gain aligns with metrics for reasoning correctness and logical consistency. Additionally, the verifier-free dense reward signal offers a novel approach to evaluating reasoning steps, which could be adapted for detecting errors or invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Reinforcement learning for reasoning
- Information-driven reward signals
- Chain-of-thought exploration

**Potential Value:**

The researcher can leverage the RLP framework to develop new metrics for reasoning correctness and explore how reinforcement learning can enhance logical consistency and faithfulness in autonomous agents.

---

## Paper 105: Tree-based Dialogue Reinforced Policy Optimization for Red-Teaming
  Attacks

**Relevance Score:** 9/10

**Paper ID:** 2510.02286

**Authors:** Ruohao Guo, Afshin Oroojlooy, Roshan Sridhar, Miguel Ballesteros, Alan Ritter (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.02286)
- [arXiv](https://arxiv.org/abs/2510.02286)

**Abstract:**

Despite recent rapid progress in AI safety, current large language models
remain vulnerable to adversarial attacks in multi-turn interaction settings,
where attackers strategically adapt their prompts across conversation turns and
pose a more critical yet realistic challenge. Existing approaches that discover
safety vulnerabilities either rely on manual red-teaming with human experts or
employ automated methods using pre-defined templates and human-curated attack
data, with most focusing on single-turn attacks. However, these methods did not
explore the vast space of possible multi-turn attacks, failing to consider
novel attack trajectories that emerge from complex dialogue dynamics and
strategic conversation planning. This gap is particularly critical given recent
findings that LLMs exhibit significantly higher vulnerability to multi-turn
attacks compared to single-turn attacks. We propose DialTree-RPO, an on-policy
reinforcement learning framework integrated with tree search that autonomously
discovers diverse multi-turn attack strategies by treating the dialogue as a
sequential decision-making problem, enabling systematic exploration without
manually curated data. Through extensive experiments, our approach not only
achieves more than 25.9% higher ASR across 10 target models compared to
previous state-of-the-art approaches, but also effectively uncovers new attack
strategies by learning optimal dialogue policies that maximize attack success
across multiple turns.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses adversarial vulnerabilities in LLMs during multi-turn interactions, which is closely related to reasoning validation and error detection. The proposed DialTree-RPO framework uses reinforcement learning and tree search to explore dialogue dynamics systematically, uncovering novel attack strategies. These techniques align with the user's query on detecting errors, invalid steps, and improving reasoning correctness. The tree-based approach and sequential decision-making framework could be adapted for verifying logical consistency and refining reasoning processes in LLMs.

**Key Connections to Your Query:**
- Tree-based exploration
- Sequential decision-making
- Multi-turn dialogue dynamics

**Potential Value:**

The researcher can leverage the tree-based reinforcement learning framework to develop methods for reasoning validation, error detection, and self-reflection in LLMs. Additionally, the insights into multi-turn interaction vulnerabilities could inform strategies for improving logical consistency and groundedness.

---

## Paper 106: A Rigorous Benchmark with Multidimensional Evaluation for Deep Research
  Agents: From Answers to Reports

**Relevance Score:** 9/10

**Paper ID:** 2510.02190

**Authors:** Yang Yao, Yixu Wang, Yuxuan Zhang, Yi Lu, Tianle Gu (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.02190)
- [arXiv](https://arxiv.org/abs/2510.02190)
- [GitHub](https://github.com/evigbyen/rigorousbench) (⭐ 7 stars)

**Abstract:**

Artificial intelligence is undergoing the paradigm shift from closed language
models to interconnected agent systems capable of external perception and
information integration. As a representative embodiment, Deep Research Agents
(DRAs) systematically exhibit the capabilities for task decomposition,
cross-source retrieval, multi-stage reasoning, and structured output, which
markedly enhance performance on complex and open-ended tasks. However, existing
benchmarks remain deficient in evaluation dimensions, response formatting, and
scoring mechanisms, limiting their capacity to assess such systems effectively.
This paper introduces a rigorous benchmark and a multidimensional evaluation
framework tailored to DRAs and report-style responses. The benchmark comprises
214 expert-curated challenging queries distributed across 10 broad thematic
domains, each accompanied by manually constructed reference bundles to support
composite evaluation. The framework enables comprehensive evaluation of
long-form reports generated by DRAs, incorporating integrated scoring metrics
for semantic quality, topical focus, and retrieval trustworthiness. Extensive
experimentation confirms the superior performance of mainstream DRAs over
web-search-tool-augmented reasoning models, yet reveals considerable scope for
further improvement. This study provides a robust foundation for capability
assessment, architectural refinement, and paradigm advancement in DRA systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a rigorous benchmark and multidimensional evaluation framework for Deep Research Agents (DRAs), focusing on task decomposition, multi-stage reasoning, and structured output. The evaluation metrics for semantic quality, topical focus, and retrieval trustworthiness directly align with the user's interest in metrics for reasoning correctness, faithfulness, and groundedness. Additionally, the benchmark's emphasis on composite evaluation and structured scoring mechanisms provides a strong foundation for assessing logical consistency and detecting errors in reasoning processes.

**Key Connections to Your Query:**
- Multidimensional evaluation framework for reasoning correctness
- Metrics for semantic quality, topical focus, and retrieval trustworthiness
- Benchmarking structured reasoning and output generation

**Potential Value:**

The researcher can leverage the evaluation framework and metrics proposed in this paper to develop automated rubrics for logical correctness, faithfulness, and groundedness in reasoning systems. The benchmark could also inspire new approaches for assessing and refining reasoning processes in LLMs and autonomous agents.

---

## Paper 107: Aristotle: IMO-level Automated Theorem Proving

**Relevance Score:** 9/10

**Paper ID:** 2510.01346

**Authors:** Tudor Achim, Alex Best, Kevin Der, Mathïs Fédérico, Sergei Gukov (and 17 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.01346)
- [arXiv](https://arxiv.org/abs/2510.01346)

**Abstract:**

We introduce Aristotle, an AI system that combines formal verification with
informal reasoning, achieving gold-medal-equivalent performance on the 2025
International Mathematical Olympiad problems. Aristotle integrates three main
components: a Lean proof search system, an informal reasoning system that
generates and formalizes lemmas, and a dedicated geometry solver. Our system
demonstrates state-of-the-art performance with favorable scaling properties for
automated theorem proving.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it combines formal verification and informal reasoning to achieve state-of-the-art performance in automated theorem proving. The integration of Lean proof search systems and informal reasoning systems aligns with the user's interest in formal methods, theorem provers, and autoformalization of reasoning processes. The paper provides a concrete example of how formal and informal reasoning can be combined effectively, offering both methodological and conceptual insights for verifying and validating reasoning in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Formal verification and informal reasoning integration
- Automated theorem proving using Lean proof systems
- Autoformalization of reasoning processes

**Potential Value:**

The researcher can learn how formal verification methods and informal reasoning systems can be integrated to enhance reasoning correctness and logical consistency. The approaches described in this paper could inspire new frameworks for validating reasoning in LLMs and detecting invalid steps in chain-of-thought processes.

---

## Paper 108: Fine-Grained Detection of Context-Grounded Hallucinations Using LLMs

**Relevance Score:** 9/10

**Paper ID:** 2509.22582

**Authors:** Yehonatan Peisakhovsky, Zorik Gekhman, Yosi Mass, Liat Ein-Dor, Roi Reichart

**Institutions:** Technion Israel institute of technology

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.22582)
- [arXiv](https://arxiv.org/abs/2509.22582)
- [GitHub](https://github.com/yonip97/The_final_benchmark) (⭐ 0 stars)

**Abstract:**

Context-grounded hallucinations are cases where model outputs contain
information not verifiable against the source text. We study the applicability
of LLMs for localizing such hallucinations, as a more practical alternative to
existing complex evaluation pipelines. In the absence of established benchmarks
for meta-evaluation of hallucinations localization, we construct one tailored
to LLMs, involving a challenging human annotation of over 1,000 examples. We
complement the benchmark with an LLM-based evaluation protocol, verifying its
quality in a human evaluation. Since existing representations of hallucinations
limit the types of errors that can be expressed, we propose a new
representation based on free-form textual descriptions, capturing the full
range of possible errors. We conduct a comprehensive study, evaluating four
large-scale LLMs, which highlights the benchmark's difficulty, as the best
model achieves an F1 score of only 0.67. Through careful analysis, we offer
insights into optimal prompting strategies for the task and identify the main
factors that make it challenging for LLMs: (1) a tendency to incorrectly flag
missing details as inconsistent, despite being instructed to check only facts
in the output; and (2) difficulty with outputs containing factually correct
information absent from the source - and thus not verifiable - due to alignment
with the model's parametric knowledge.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the detection of hallucinations in LLM outputs, which is highly relevant to the user's query. It discusses the use of LLMs for localizing context-grounded hallucinations and introduces a benchmark tailored for this purpose. The paper also explores optimal prompting strategies and challenges in verifying factual consistency, which aligns closely with the user's interest in metrics for reasoning correctness, detecting errors, and ensuring logical consistency. The insights into LLM-based evaluation protocols and free-form textual descriptions of errors could be directly applicable to the user's research.

**Key Connections to Your Query:**
- Detection of hallucinations in LLM outputs
- Evaluation protocols for reasoning correctness
- Challenges in verifying factual consistency

**Potential Value:**

The researcher can gain critical insights into methods for detecting hallucinations, designing benchmarks for reasoning verification, and understanding challenges in logical consistency checks. The paper's findings on prompting strategies and error representation could inspire new approaches for reasoning validation.

---

## Paper 109: One-Token Rollout: Guiding Supervised Fine-Tuning of LLMs with Policy
  Gradient

**Relevance Score:** 9/10

**Paper ID:** 2509.26313

**Authors:** Rui Ming, Haoyuan Wu, Shoubo Hu, Zhuolun He, Bei Yu

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.26313)
- [arXiv](https://arxiv.org/abs/2509.26313)

**Abstract:**

Supervised fine-tuning (SFT) is the predominant method for adapting large
language models (LLMs), yet it often struggles with generalization compared to
reinforcement learning (RL). In this work, we posit that this performance
disparity stems not just from the loss function, but from a more fundamental
difference: SFT learns from a fixed, pre-collected dataset, whereas RL utilizes
on-policy data sampled from the current policy. Building on this hypothesis, we
introduce one-token rollout (OTR), a novel fine-tuning algorithm that guides
SFT with the policy gradient method. OTR reframes the autoregressive learning
process by treating each token generation as a single-step reinforcement
learning trajectory. At each step, it performs a Monte Carlo ``rollout'' by
sampling multiple candidate tokens from the current policy's distribution. The
ground-truth token from the supervised data is then used to provide a reward
signal to these samples. Guided by policy gradient, our algorithm repurposes
static, off-policy supervised data into a dynamic, on-policy signal at the
token level, capturing the generalization benefits of on-policy learning while
bypassing the costly overhead of full sentence generation. Through extensive
experiments on a diverse suite of challenging benchmarks spanning mathematical
reasoning, code generation, and general domain reasoning, we demonstrate that
OTR consistently outperforms standard SFT. Our findings establish OTR as a
powerful and practical alternative for fine-tuning LLMs and provide compelling
evidence that the on-policy nature of data is a critical driver of
generalization, offering a promising new direction for fine-tuning LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it introduces a novel fine-tuning algorithm (One-Token Rollout) that combines supervised learning with reinforcement learning principles to improve reasoning generalization in LLMs. The use of policy gradient methods to guide reasoning aligns with the user's interest in verification-based feedback and refinement. Additionally, the paper demonstrates its effectiveness in challenging reasoning benchmarks, including mathematical reasoning and code generation, which are closely related to logical correctness and groundedness. While the paper does not explicitly address neuro-symbolic approaches or formal methods, its focus on improving reasoning correctness and generalization through dynamic feedback mechanisms makes it highly valuable for the user's research.

**Key Connections to Your Query:**
- Policy gradient methods for reasoning refinement
- Dynamic feedback mechanisms for improving reasoning correctness
- Application to challenging reasoning benchmarks

**Potential Value:**

The researcher can learn about dynamic fine-tuning methods, reinforcement learning-based reasoning refinement, and strategies for improving reasoning generalization in LLMs.

---

## Paper 110: LSPO: Length-aware Dynamic Sampling for Policy Optimization in LLM
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.01459

**Authors:** Weizhe Chen, Sven Koenig, Bistra Dilkina

**Institutions:** University of Southern California

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.01459)
- [arXiv](https://arxiv.org/abs/2510.01459)
- [GitHub](https://github.com/laonahongchen/LSPO) (⭐ 1 stars)

**Abstract:**

Since the release of Deepseek-R1, reinforcement learning with verifiable
rewards (RLVR) has become a central approach for training large language models
(LLMs) on reasoning tasks. Recent work has largely focused on modifying loss
functions to make RLVR more efficient and effective. In this paper, motivated
by studies of overthinking in LLMs, we propose Length-aware Sampling for Policy
Optimization (LSPO), a novel meta-RLVR algorithm that dynamically selects
training data at each step based on the average response length. We evaluate
LSPO across multiple base models and datasets, demonstrating that it
consistently improves learning effectiveness. In addition, we conduct a
detailed ablation study to examine alternative ways of incorporating length
signals into dynamic sampling, offering further insights and highlighting
promising directions for future research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs and proposes a novel reinforcement learning algorithm (LSPO) that incorporates dynamic sampling based on response length. The focus on reinforcement learning with verifiable rewards aligns with the query's emphasis on verification-based feedback for self-reflection and refinement. Additionally, the ablation study and insights into overthinking in LLMs provide valuable conceptual and methodological contributions to understanding and improving reasoning correctness and logical consistency.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Dynamic sampling for reasoning optimization
- Insights into overthinking in LLMs

**Potential Value:**

The researcher can gain critical insights into reinforcement learning approaches for reasoning tasks, dynamic sampling strategies, and methods for addressing overthinking or invalid reasoning steps in LLMs. This paper offers both direct relevance and actionable techniques for improving reasoning verification and validation.

---

## Paper 111: Personalized Reasoning: Just-In-Time Personalization and Why LLMs Fail
  At It

**Relevance Score:** 9/10

**Paper ID:** 2510.00177

**Authors:** Shuyue Stella Li, Avinandan Bose, Faeze Brahman, Simon Shaolei Du, Pang Wei Koh (and 2 more)

**Institutions:** University of Washington NLP

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.00177)
- [arXiv](https://arxiv.org/abs/2510.00177)
- [GitHub](https://github.com/stellalisy/PrefDisco) (⭐ 0 stars)

**Abstract:**

Current large language model (LLM) development treats task-solving and
preference alignment as separate challenges, optimizing first for objective
correctness, then for alignment to aggregated human preferences. This paradigm
fails in human-facing applications where solving a problem correctly is
insufficient if the response mismatches the user's needs. This challenge
intensifies in just-in-time scenarios where no prior user interaction history
exists due to cold-start conditions or privacy constraints. LLMs need to
identify what they don't know about user preferences, strategically elicit
preference values through questioning, then adapt their reasoning processes and
responses accordingly -- a complicated chain of cognitive processes which we
term personalized reasoning. We introduce PREFDISCO, an evaluation methodology
that transforms static benchmarks into interactive personalization tasks using
psychologically-grounded personas with sparse preferences. Our framework
creates scenarios where identical questions require different reasoning chains
depending on user context, as optimal explanation approaches vary by individual
expertise and preferences while maintaining factual accuracy. Evaluation of 21
frontier models across 10 tasks reveals 29.0% of naive personalization attempts
produce worse preference alignment than generic responses, yet generic
responses also fail to serve individual user needs effectively. These findings
suggest personalized reasoning requires dedicated development rather than
emerging naturally. PREFDISCO establishes personalized reasoning as a
measurable research frontier and reveals fundamental limitations in current
LLMs' interactive capabilities, providing a foundation for developing systems
that can adapt to individual users in education, healthcare, and technical
domains where personalization is critical.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning processes in LLMs, particularly in personalized reasoning scenarios. It introduces PREFDISCO, a framework for evaluating reasoning chains based on user preferences, which aligns with the query's focus on reasoning correctness and verification. The paper provides insights into adapting reasoning processes dynamically based on context, which could inform methods for detecting errors, invalid steps, or hallucinations in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Evaluation of reasoning chains
- Dynamic adaptation of reasoning processes
- Framework for personalized reasoning

**Potential Value:**

The researcher can leverage PREFDISCO to study reasoning correctness and alignment in LLMs, and adapt its methodologies for verifying logical consistency and detecting errors in chain-of-thought reasoning.

---

## Paper 112: Agentic Context Engineering: Evolving Contexts for Self-Improving
  Language Models

**Relevance Score:** 9/10

**Paper ID:** 2510.04618

**Authors:** Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.04618)
- [arXiv](https://arxiv.org/abs/2510.04618)
- [GitHub](https://github.com/ace-agent/ace) (⭐ 495 stars)

**Abstract:**

Large language model (LLM) applications such as agents and domain-specific
reasoning increasingly rely on context adaptation -- modifying inputs with
instructions, strategies, or evidence, rather than weight updates. Prior
approaches improve usability but often suffer from brevity bias, which drops
domain insights for concise summaries, and from context collapse, where
iterative rewriting erodes details over time. Building on the adaptive memory
introduced by Dynamic Cheatsheet, we introduce ACE (Agentic Context
Engineering), a framework that treats contexts as evolving playbooks that
accumulate, refine, and organize strategies through a modular process of
generation, reflection, and curation. ACE prevents collapse with structured,
incremental updates that preserve detailed knowledge and scale with
long-context models. Across agent and domain-specific benchmarks, ACE optimizes
contexts both offline (e.g., system prompts) and online (e.g., agent memory),
consistently outperforming strong baselines: +10.6% on agents and +8.6% on
finance, while significantly reducing adaptation latency and rollout cost.
Notably, ACE could adapt effectively without labeled supervision and instead by
leveraging natural execution feedback. On the AppWorld leaderboard, ACE matches
the top-ranked production-level agent on the overall average and surpasses it
on the harder test-challenge split, despite using a smaller open-source model.
These results show that comprehensive, evolving contexts enable scalable,
efficient, and self-improving LLM systems with low overhead.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces ACE (Agentic Context Engineering), a framework for evolving contexts in LLMs through generation, reflection, and curation. The modular process for refining and organizing strategies aligns strongly with the user's interest in verification-based feedback for self-reflection and refinement. The prevention of context collapse and the use of natural execution feedback for adaptation provide valuable insights into maintaining logical consistency and detecting errors in reasoning. Additionally, the structured updates and incremental refinement of contexts could inspire methods for autoformalization of chain-of-thought reasoning and metrics for correctness.

**Key Connections to Your Query:**
- Framework for self-reflection and refinement
- Prevention of context collapse
- Use of natural execution feedback for adaptation

**Potential Value:**

The researcher can learn how evolving contexts and structured updates can enhance reasoning validation, detect errors, and refine logical consistency in autonomous agents and LLMs.

---

## Paper 113: MITS: Enhanced Tree Search Reasoning for LLMs via Pointwise Mutual
  Information

**Relevance Score:** 9/10

**Paper ID:** 2510.03632

**Authors:** Jiaxi Li, Yucheng Shi, Jin Lu, Ninghao Liu

**Institutions:** University of Georgia

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.03632)
- [arXiv](https://arxiv.org/abs/2510.03632)

**Abstract:**

Tree search has become as a representative framework for test-time reasoning
with large language models (LLMs), exemplified by methods such as
Tree-of-Thought and Monte Carlo Tree Search that explore multiple reasoning
paths. However, it remains difficult to provide instant and reliable
quantitative assessments of intermediate reasoning step quality, and extensive
path exploration is computationally costly. To address this, we propose Mutual
Information Tree Search (MITS), a novel framework that guides reasoning with
information-theoretic principles. MITS introduces an effective scoring function
based on pointwise mutual information (PMI), which enables step-wise evaluation
of reasoning paths and search tree expansion via beam search without expensive
look-ahead simulations, achieving superior reasoning performances while
maintaining computational efficiency. The framework is complemented by an
entropy-based dynamic sampling strategy that adaptively allocates computational
resources to uncertain reasoning steps where exploration is most beneficial.
For final prediction, MITS employs a weighted voting scheme that combines PMI
scores with prediction consensus. Through comprehensive experiments on diverse
reasoning benchmarks, MITS consistently surpasses baseline methods,
establishing a principled and efficient framework for LLM reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning validation and improvement in LLMs through the Mutual Information Tree Search (MITS) framework. It introduces methods for step-wise evaluation of reasoning paths using pointwise mutual information (PMI), which aligns closely with the user's interest in logical consistency checks and metrics for reasoning correctness. The entropy-based dynamic sampling strategy and weighted voting scheme provide innovative approaches for detecting errors and refining reasoning processes. The paper also discusses computational efficiency in reasoning validation, which is a critical aspect for scalable verification methods.

**Key Connections to Your Query:**
- Step-wise reasoning evaluation
- Pointwise mutual information for logical consistency
- Dynamic sampling for error detection

**Potential Value:**

The researcher can gain valuable insights into principled frameworks for reasoning validation, efficient search strategies, and adaptive error detection mechanisms. The methods proposed could be directly adapted or inspire new approaches for verifying and refining reasoning in LLMs and autonomous agents.

---

## Paper 114: Slow-Fast Policy Optimization: Reposition-Before-Update for LLM
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.04072

**Authors:** Ziyan Wang, Zheng Wang, Jie Fu, Xingwei Qu, Qi Cheng (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.04072)
- [arXiv](https://arxiv.org/abs/2510.04072)
- [GitHub](https://github.com/Urheen/SFPO) (⭐ 2 stars)

**Abstract:**

Reinforcement learning (RL) has become central to enhancing reasoning in
large language models (LLMs). Yet on-policy algorithms such as Group Relative
Policy Optimization (GRPO) often suffer in early training: noisy gradients from
low-quality rollouts lead to unstable updates and inefficient exploration. We
introduce Slow-Fast Policy Optimization (SFPO), a simple yet efficient
framework to address these limitations via decomposing each step into three
stages: a short fast trajectory of inner steps on the same batch, a reposition
mechanism to control off-policy drift, and a final slow correction. This
reposition-before-update design preserves the objective and rollout process
unchanged, making SFPO plug-compatible with existing policy-gradient pipelines.
Extensive experiments demonstrate that SFPO consistently improves stability,
reduces rollouts, and accelerates convergence of reasoning RL training.
Specifically, it outperforms GRPO by up to 2.80 points in average on math
reasoning benchmarks. It also achieves up to 4.93 fewer rollouts
and a 4.19 reduction in wall-clock time to match GRPO's best
accuracy.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning optimization in LLMs using reinforcement learning (RL). The proposed Slow-Fast Policy Optimization (SFPO) framework introduces mechanisms to stabilize training and improve reasoning performance, which aligns closely with the user's query on verification-based feedback and refinement. The reposition-before-update design and its impact on reasoning benchmarks provide actionable insights into improving logical consistency and reducing errors in chain-of-thought reasoning. The focus on RL for reasoning optimization makes this paper a critical resource for the user's research.

**Key Connections to Your Query:**
- Reinforcement learning for reasoning optimization
- Stabilizing reasoning training
- Improving logical consistency and reducing errors

**Potential Value:**

The researcher can leverage the SFPO framework to enhance reasoning stability and correctness in LLMs, and explore its applicability to neuro-symbolic approaches or formal methods for reasoning validation.

---

## Paper 115: In-the-Flow Agentic System Optimization for Effective Planning and Tool
  Use

**Relevance Score:** 9/10

**Paper ID:** 2510.05592

**Authors:** Zhuofeng Li, Haoxiang Zhang, Seungju Han, Sheng Liu, Jianwen Xie (and 4 more)

**Institutions:** Stanford AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.05592)
- [arXiv](https://arxiv.org/abs/2510.05592)
- [GitHub](https://github.com/lupantech/AgentFlow) (⭐ 1481 stars)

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

This paper is highly relevant as it directly addresses reasoning optimization in agentic systems, including verification and validation modules. The proposed AgentFlow framework incorporates a verifier module that evaluates reasoning steps in multi-turn interactions, aligning closely with the user's query on reasoning correctness and verification-based feedback. The Flow-GRPO optimization method for long-horizon reasoning tasks provides a robust approach to improving reasoning accuracy and stability, which could be adapted for verifying logical consistency and detecting errors in chain-of-thought reasoning. The modular design (planner, executor, verifier, generator) and its focus on agentic systems offer critical insights into designing systems for reasoning validation and refinement.

**Key Connections to Your Query:**
- Verification module for reasoning
- Optimization for reasoning accuracy
- Modular agentic systems

**Potential Value:**

The researcher can learn from the modular design and optimization techniques to develop frameworks for reasoning validation, self-reflection, and refinement in LLMs and autonomous agents.

---

## Paper 116: Scaling Code-Assisted Chain-of-Thoughts and Instructions for Model
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.04081

**Authors:** Honglin Lin, Qizhi Pei, Xin Gao, Zhuoshi Pan, Yu Li (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.04081)
- [arXiv](https://arxiv.org/abs/2510.04081)
- [GitHub](https://github.com/LHL3341/Caco) (⭐ 8 stars)

**Abstract:**

Reasoning capability is pivotal for Large Language Models (LLMs) to solve
complex tasks, yet achieving reliable and scalable reasoning remains
challenging. While Chain-of-Thought (CoT) prompting has become a mainstream
approach, existing methods often suffer from uncontrolled generation,
insufficient quality, and limited diversity in reasoning paths. Recent efforts
leverage code to enhance CoT by grounding reasoning in executable steps, but
such methods are typically constrained to predefined mathematical problems,
hindering scalability and generalizability. In this work, we propose Caco
(Code-Assisted Chain-of-ThOught), a novel framework that automates the
synthesis of high-quality, verifiable, and diverse instruction-CoT reasoning
data through code-driven augmentation. Unlike prior work, Caco first fine-tunes
a code-based CoT generator on existing math and programming solutions in a
unified code format, then scales the data generation to a large amount of
diverse reasoning traces. Crucially, we introduce automated validation via code
execution and rule-based filtering to ensure logical correctness and structural
diversity, followed by reverse-engineering filtered outputs into natural
language instructions and language CoTs to enrich task adaptability. This
closed-loop process enables fully automated, scalable synthesis of reasoning
data with guaranteed executability. Experiments on our created Caco-1.3M
dataset demonstrate that Caco-trained models achieve strong competitive
performance on mathematical reasoning benchmarks, outperforming existing strong
baselines. Further analysis reveals that Caco's code-anchored verification and
instruction diversity contribute to superior generalization across unseen
tasks. Our work establishes a paradigm for building self-sustaining,
trustworthy reasoning systems without human intervention.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs through the Code-Assisted Chain-of-Thought (Caco) framework. The use of automated validation via code execution and rule-based filtering aligns closely with the user's interest in logical consistency checks, verification-based feedback, and metrics for reasoning correctness. The closed-loop process for synthesizing reasoning data with guaranteed executability offers critical insights into scalable and reliable reasoning validation methods.

**Key Connections to Your Query:**
- Automated validation via code execution
- Rule-based filtering for logical correctness
- Scalable synthesis of reasoning data

**Potential Value:**

The researcher can leverage the Caco framework to develop robust techniques for reasoning validation, explore scalable data synthesis methods, and gain insights into integrating code execution for logical consistency checks.

---

## Paper 117: CCD: Mitigating Hallucinations in Radiology MLLMs via Clinical
  Contrastive Decoding

**Relevance Score:** 9/10

**Paper ID:** 2509.23379

**Authors:** Xi Zhang, Zaiqiao Meng, Jake Lever, Edmond S. L. Ho

**Institutions:** University of Glasgow

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.23379)
- [arXiv](https://arxiv.org/abs/2509.23379)
- [GitHub](https://github.com/X-iZhang/CCD) (⭐ 7 stars)

**Abstract:**

Multimodal large language models (MLLMs) have recently achieved remarkable
progress in radiology by integrating visual perception with natural language
understanding. However, they often generate clinically unsupported
descriptions, known as medical hallucinations, which pose serious risks in
medical applications that demand accuracy and image-grounded outputs. Through
empirical analysis, we find that prompt-induced hallucinations remain prevalent
in radiology MLLMs, largely due to over-sensitivity to clinical sections. To
address this, we introduce Clinical Contrastive Cecoding (CCD), a training-free
and retrieval-free inference framework that integrates structured clinical
signals from task-specific radiology expert models. CCD introduces a dual-stage
contrastive mechanism to refine token-level logits during generation, thereby
enhancing clinical fidelity without modifying the base MLLM. Experiments on
three datasets and multiple models demonstrate that CCD consistently improves
overall performance on radiology report generation (RRG). On the MIMIC-CXR
dataset, it yields up to a 17% improvement in RadGraph-F1 when applied to
state-of-the-art RRG models. Our approach provides a lightweight and
generalisable solution for mitigating medical hallucinations, effectively
bridging expert models and MLLMs in radiology.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses mitigating hallucinations and improving groundedness in multimodal large language models (MLLMs). The Clinical Contrastive Decoding (CCD) framework introduces a dual-stage contrastive mechanism to refine token-level logits, which aligns closely with the user's query on detecting errors, hallucinations, and invalid steps in reasoning. The focus on enhancing clinical fidelity without modifying the base model provides a lightweight and generalizable approach that could inspire verification-based feedback mechanisms for reasoning validation.

**Key Connections to Your Query:**
- Mitigation of hallucinations in reasoning outputs
- Contrastive mechanisms for token-level refinement
- Groundedness and fidelity improvements in reasoning tasks

**Potential Value:**

The CCD framework could be adapted to refine reasoning outputs in LLMs by enhancing logical correctness and groundedness. The researcher can learn from the dual-stage contrastive mechanism to develop automated metrics for reasoning correctness and faithfulness.

---

## Paper 118: Let it Calm: Exploratory Annealed Decoding for Verifiable Reinforcement
  Learning

**Relevance Score:** 9/10

**Paper ID:** 2510.05251

**Authors:** Chenghao Yang, Lin Gui, Chenxiao Yang, Victor Veitch, Lizhu Zhang (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.05251)
- [arXiv](https://arxiv.org/abs/2510.05251)
- [GitHub](https://github.com/yangalan123/EAD-RLVR/tree/annealed_sampling/recipe/ead) (⭐ 4 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) is a powerful paradigm
for enhancing the reasoning capabilities of large language models (LLMs), yet
its success hinges on effective exploration. An ideal exploration strategy must
navigate two fundamental challenges: it must preserve sample quality while also
ensuring training stability. While standard fixed-temperature sampling is
simple, it struggles to balance these competing demands, as high temperatures
degrade sample quality and low temperatures limit discovery. In this work, we
propose a simpler and more effective strategy, Exploratory Annealed Decoding
(EAD), grounded in the insight that exploration is most impactful on early
tokens which define a sequence's semantic direction. EAD implements an
intuitive **explore-at-the-beginning, exploit-at-the-end** strategy by
annealing the sampling temperature from high to low during generation. This
dynamic schedule encourages meaningful, high-level diversity at the start, then
gradually lowers the temperature to preserve sample quality and keep the
sampling distribution close to the target policy, which is essential for stable
training. We demonstrate that EAD is a lightweight, plug-and-play method that
significantly improves sample efficiency, consistently outperforming
fixed-temperature sampling across various RLVR algorithms and model sizes. Our
work suggests that aligning exploration with the natural dynamics of sequential
generation offers a robust path to improving LLM reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it explores reinforcement learning with verifiable rewards (RLVR), focusing on improving reasoning capabilities in LLMs. The proposed Exploratory Annealed Decoding (EAD) method aligns exploration with sequential generation dynamics, which could be adapted for chain-of-thought reasoning validation. The emphasis on sample quality and training stability directly connects to the user's interest in metrics for reasoning correctness and verification-based feedback.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards (RLVR)
- Exploratory Annealed Decoding for reasoning improvement
- Focus on sample quality and training stability

**Potential Value:**

The researcher can gain insights into RLVR methods, exploration strategies, and dynamic sampling techniques for reasoning validation and refinement in LLMs.

---

## Paper 119: VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation

**Relevance Score:** 9/10

**Paper ID:** 2510.05156

**Authors:** Lesly Miculicich, Mihir Parmar, Hamid Palangi, Krishnamurthy Dj Dvijotham, Mirko Montanari (and 2 more)

**Institutions:** Google

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.05156)
- [arXiv](https://arxiv.org/abs/2510.05156)

**Abstract:**

The deployment of autonomous AI agents in sensitive domains, such as
healthcare, introduces critical risks to safety, security, and privacy. These
agents may deviate from user objectives, violate data handling policies, or be
compromised by adversarial attacks. Mitigating these dangers necessitates a
mechanism to formally guarantee that an agent's actions adhere to predefined
safety constraints, a challenge that existing systems do not fully address. We
introduce VeriGuard, a novel framework that provides formal safety guarantees
for LLM-based agents through a dual-stage architecture designed for robust and
verifiable correctness. The initial offline stage involves a comprehensive
validation process. It begins by clarifying user intent to establish precise
safety specifications. VeriGuard then synthesizes a behavioral policy and
subjects it to both testing and formal verification to prove its compliance
with these specifications. This iterative process refines the policy until it
is deemed correct. Subsequently, the second stage provides online action
monitoring, where VeriGuard operates as a runtime monitor to validate each
proposed agent action against the pre-verified policy before execution. This
separation of the exhaustive offline validation from the lightweight online
monitoring allows formal guarantees to be practically applied, providing a
robust safeguard that substantially improves the trustworthiness of LLM agents.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the verification and validation of LLM-based autonomous agents using formal methods. The VeriGuard framework provides formal safety guarantees through offline validation and online monitoring, which aligns closely with the user's interest in formal methods, verification-based feedback, and metrics for correctness and groundedness. The iterative refinement process for behavioral policies and the runtime monitoring of actions against pre-verified policies are particularly valuable for ensuring logical consistency and detecting errors or invalid steps in decision-making. While the focus is on safety constraints, the methodology can be adapted to broader reasoning validation tasks.

**Key Connections to Your Query:**
- Formal methods for reasoning validation
- Offline validation and iterative refinement
- Runtime monitoring for logical consistency

**Potential Value:**

The researcher can learn how to apply formal verification techniques to reasoning validation and decision-making processes, as well as how to design systems that separate offline validation from online monitoring for enhanced trustworthiness.

---

## Paper 120: Distributional Semantics Tracing: A Framework for Explaining
  Hallucinations in Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2510.06107

**Authors:** Gagan Bhatia, Somayajulu G Sripada, Kevin Allan, Jacobo Azcona

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.06107)
- [arXiv](https://arxiv.org/abs/2510.06107)
- [GitHub](https://github.com/gagan3012/ltr) (⭐ 0 stars)

**Abstract:**

Large Language Models (LLMs) are prone to hallucination, the generation of
plausible yet factually incorrect statements. This work investigates the
intrinsic, architectural origins of this failure mode through three primary
contributions.First, to enable the reliable tracing of internal semantic
failures, we propose Distributional Semantics Tracing (DST), a unified
framework that integrates established interpretability techniques to produce a
causal map of a model's reasoning, treating meaning as a function of context
(distributional semantics). Second, we pinpoint the model's layer at which a
hallucination becomes inevitable, identifying a specific commitment
layer where a model's internal representations irreversibly diverge from
factuality. Third, we identify the underlying mechanism for these failures. We
observe a conflict between distinct computational pathways, which we interpret
using the lens of dual-process theory: a fast, heuristic associative
pathway (akin to System 1) and a slow, deliberate contextual pathway
(akin to System 2), leading to predictable failure modes such as
Reasoning Shortcut Hijacks. Our framework's ability to quantify the
coherence of the contextual pathway reveals a strong negative correlation
(rho = -0.863) with hallucination rates, implying that these failures are
predictable consequences of internal semantic weakness. The result is a
mechanistic account of how, when, and why hallucinations occur within the
Transformer architecture.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses hallucinations in LLMs, which is a critical aspect of reasoning verification and validation. The proposed Distributional Semantics Tracing (DST) framework provides a causal map of a model's reasoning process, enabling the identification of where semantic failures occur. The analysis of dual-process theory (System 1 and System 2 pathways) aligns closely with the user's interest in logical consistency checks and error detection in reasoning. Additionally, the framework quantifies coherence and correlates it with hallucination rates, offering a metric for reasoning correctness and faithfulness. These contributions are highly relevant to the query, as they provide insights into detecting and understanding errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Hallucination detection in LLMs
- Dual-process theory for reasoning pathways
- Metrics for coherence and reasoning correctness

**Potential Value:**

The researcher can leverage the DST framework to develop methods for reasoning validation, understand failure modes in LLMs, and explore metrics for logical correctness and faithfulness.

---

## Paper 121: AlphaApollo: Orchestrating Foundation Models and Professional Tools into
  a Self-Evolving System for Deep Agentic Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.06261

**Authors:** Zhanke Zhou, Chentao Cao, Xiao Feng, Xuan Li, Zongze Li (and 12 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.06261)
- [arXiv](https://arxiv.org/abs/2510.06261)
- [GitHub](https://github.com/tmlr-group/AlphaApollo) (⭐ 15 stars)

**Abstract:**

We present AlphaApollo, a self-evolving agentic reasoning system that aims to
address two bottlenecks in foundation model (FM) reasoning-limited
model-intrinsic capacity and unreliable test-time iteration. AlphaApollo
orchestrates multiple models with professional tools to enable deliberate,
verifiable reasoning. It couples (i) a computation tool (Python with numerical
and symbolic libraries) and (ii) a retrieval tool (task-relevant external
information) to execute exact calculations and ground decisions. The system
further supports multi-round, multi-model solution evolution via a shared state
map that records candidates, executable checks, and feedback for iterative
refinement. In evaluations on AIME 2024/2025 across multiple models,
AlphaApollo delivers consistent gains: +5.15% Average@32 and +23.34% Pass@32
for Qwen2.5-14B-Instruct, and +8.91% Average@32 with +26.67% Pass@32 for
Llama-3.3-70B-Instruct. Tool-use analysis shows that more than 80% of tool
calls are successfully executed, with consistent outperformance of non-tool
baselines, thereby lifting the capability ceiling of FMs. More empirical
results and implementation details will be updated at
https://github.com/tmlr-group/AlphaApollo.

### 🎯 Relevance Analysis

**Reasoning:**

Paper 2 presents AlphaApollo, a self-evolving reasoning system that integrates foundation models with professional tools for deliberate and verifiable reasoning. This directly aligns with the user's query, particularly in terms of verification-based feedback, logical consistency checks, and iterative refinement of reasoning. The shared state map for recording candidates, executable checks, and feedback is highly relevant for designing systems that validate reasoning steps and refine decision-making processes. The orchestration of multiple models and tools for exact calculations and grounding decisions further supports the user's interest in neuro-symbolic approaches and metrics for reasoning correctness.

**Key Connections to Your Query:**
- Self-evolving reasoning system with iterative refinement
- Shared state map for feedback and validation
- Integration of professional tools for verifiable reasoning

**Potential Value:**

The researcher can leverage the iterative refinement framework, shared state map, and tool orchestration methods to design systems for reasoning validation, error detection, and self-reflection in LLMs and autonomous agents.

---

## Paper 122: Agent Learning via Early Experience

**Relevance Score:** 9/10

**Paper ID:** 2510.08558

**Authors:** Kai Zhang, Xiangchao Chen, Bo Liu, Tianci Xue, Zeyi Liao (and 25 more)

**Institutions:** Meta Research

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.08558)
- [arXiv](https://arxiv.org/abs/2510.08558)

**Abstract:**

A long-term goal of language agents is to learn and improve through their own
experience, ultimately outperforming humans in complex, real-world tasks.
However, training agents from experience data with reinforcement learning
remains difficult in many environments, which either lack verifiable rewards
(e.g., websites) or require inefficient long-horizon rollouts (e.g., multi-turn
tool use). As a result, most current agents rely on supervised fine-tuning on
expert data, which is challenging to scale and generalizes poorly. This
limitation stems from the nature of expert demonstrations: they capture only a
narrow range of scenarios and expose the agent to limited environment
diversity. We address this limitation with a middle-ground paradigm we call
early experience: interaction data generated by the agent's own actions, where
the resulting future states serve as supervision without reward signals. Within
this paradigm we study two strategies of using such data: (1) Implicit world
modeling, which uses collected states to ground the policy in environment
dynamics; and (2) Self-reflection, where the agent learns from its suboptimal
actions to improve reasoning and decision-making. We evaluate across eight
diverse environments and multiple model families. Our approaches consistently
improve effectiveness and out-of-domain generalization, highlighting the value
of early experience. Moreover, in environments with verifiable rewards, our
results provide promising signals that early experience offers a strong
foundation for subsequent reinforcement learning, positioning it as a practical
bridge between imitation learning and fully experience-driven agents.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses self-reflection and reasoning improvement in agents through early experience. The concept of self-reflection, where agents learn from suboptimal actions to refine their reasoning and decision-making, aligns closely with the query's focus on verification-based feedback for refinement and learning. Additionally, the implicit world modeling approach could provide insights into grounding reasoning processes in environment dynamics, which is critical for logical correctness and faithfulness in autonomous agents.

**Key Connections to Your Query:**
- Self-reflection for reasoning improvement
- Implicit world modeling for grounding reasoning
- Learning from suboptimal actions

**Potential Value:**

The researcher can gain valuable insights into self-reflection mechanisms and implicit world modeling techniques to enhance reasoning verification, refinement, and logical correctness in LLMs and autonomous agents.

---

## Paper 123: Low-probability Tokens Sustain Exploration in Reinforcement Learning
  with Verifiable Reward

**Relevance Score:** 9/10

**Paper ID:** 2510.03222

**Authors:** Guanhua Huang, Tingqiang Xu, Mingze Wang, Qi Yi, Xue Gong (and 5 more)

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.03222)
- [arXiv](https://arxiv.org/abs/2510.03222)
- [GitHub](https://github.com/CarlanLark/Lp-Reg-dev) (⭐ 42 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) has propelled Large
Language Models in complex reasoning, yet its scalability is often hindered by
a training bottleneck where performance plateaus as policy entropy collapses,
signaling a loss of exploration. Previous methods typically address this by
maintaining high policy entropy, yet the precise mechanisms that govern
meaningful exploration have remained underexplored. Our analysis suggests that
an unselective focus on entropy risks amplifying irrelevant tokens and
destabilizing training. This paper investigates the exploration dynamics within
RLVR and identifies a key issue: the gradual elimination of valuable
low-probability exploratory tokens, which we term \textit{reasoning
sparks}. We find that while abundant in pre-trained models, these sparks are
systematically extinguished during RLVR due to over-penalization, leading to a
degeneracy in exploration. To address this, we introduce Low-probability
Regularization (Lp-Reg). Its core mechanism regularizes the policy towards a
heuristic proxy distribution. This proxy is constructed by filtering out
presumed noise tokens and re-normalizing the distribution over the remaining
candidates. The result is a less-noisy proxy where the probability of
reasoning sparks is amplified, which then serves as a soft
regularization target to shield these valuable tokens from elimination via KL
divergence. Experiments show that Lp-Reg enables stable on-policy training for
around 1,000 steps, a regime where baseline entropy-control methods collapse.
This sustained exploration leads to state-of-the-art performance, achieving a
60.17% average accuracy on five math benchmarks, an improvement of 2.66%
over prior methods. Code is available at https://github.com/CarlanLark/Lp-Reg.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses exploration dynamics in Reinforcement Learning with Verifiable Rewards (RLVR), a key aspect of reasoning validation in LLMs. The introduction of Low-probability Regularization (Lp-Reg) to preserve 'reasoning sparks' aligns closely with the user's interest in detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning. The focus on stable on-policy training and the mitigation of degeneracy in exploration provides valuable methodological insights for improving reasoning correctness and logical consistency. While the paper does not explicitly discuss neuro-symbolic approaches or formal methods, the exploration dynamics and regularization techniques could be adapted to enhance reasoning validation frameworks.

**Key Connections to Your Query:**
- Reinforcement Learning with Verifiable Rewards for reasoning validation
- Low-probability Regularization to preserve reasoning sparks
- Stable on-policy training for complex reasoning tasks

**Potential Value:**

The researcher can learn about exploration dynamics in RLVR, techniques for preserving valuable exploratory tokens, and methods to stabilize reasoning training. The Lp-Reg approach could inspire new metrics and frameworks for reasoning correctness and error detection in chain-of-thought processes.

---

## Paper 124: When Thoughts Meet Facts: Reusable Reasoning for Long-Context LMs

**Relevance Score:** 9/10

**Paper ID:** 2510.07499

**Authors:** Soyeong Jeong, Taehee Jung, Sung Ju Hwang, Joo-Kyung Kim, Dongyeop Kang

**Institutions:** Amazon

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.07499)
- [arXiv](https://arxiv.org/abs/2510.07499)

**Abstract:**

Recent Long-Context Language Models (LCLMs) can process hundreds of thousands
of tokens in a single prompt, enabling new opportunities for
knowledge-intensive multi-hop reasoning by integrating large sets of retrieved
documents or, in some cases, directly all necessary information. However,
simply feeding more documents into the context window fails to capture how
evidence should be connected. We address this gap with thought templates, which
recast reasoning as reusable thought caches, derived from prior problem solving
traces, structuring how evidence is combined and guiding multi-hop inference
with factual documents. To keep these templates effective, we propose an update
strategy that iteratively refines templates derived from training data through
natural-language feedback. Across diverse benchmarks and LCLM families, our
approach delivers consistent gains over strong baselines in both
retrieval-based and retrieval-free settings. Furthermore, we show that
optimized templates can be distilled into smaller open-source models,
demonstrating its broad applicability and transparent reasoning reuse. We refer
to our framework as Thought Template Augmented LCLMs (ToTAL).

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it focuses on reusable reasoning templates for long-context LLMs, addressing multi-hop reasoning and evidence integration. The concept of thought templates, which structure evidence combination and guide inference, aligns closely with the user's interest in autoformalization of chain-of-thought reasoning and logical consistency checks. The iterative refinement of templates through natural-language feedback provides a verification-based feedback mechanism for self-reflection and refinement, directly addressing the user's query. Additionally, the paper discusses transparent reasoning reuse and distillation into smaller models, which could inform metrics for reasoning correctness, faithfulness, and groundedness.

**Key Connections to Your Query:**
- Reusable reasoning templates for multi-hop inference
- Iterative refinement through natural-language feedback
- Transparent reasoning reuse and distillation into smaller models

**Potential Value:**

The researcher can gain valuable insights into structuring reasoning processes using templates, leveraging feedback for refinement, and improving reasoning transparency and correctness. The paper's approach to reasoning reuse and distillation could inspire new metrics and frameworks for detecting errors and invalid steps in chain-of-thought reasoning.

---

## Paper 125: OpenRubrics: Towards Scalable Synthetic Rubric Generation for Reward
  Modeling and LLM Alignment

**Relevance Score:** 9/10

**Paper ID:** 2510.07743

**Authors:** Tianci Liu, Ran Xu, Tony Yu, Ilgee Hong, Carl Yang (and 2 more)

**Institutions:** OpenRubrics

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.07743)
- [arXiv](https://arxiv.org/abs/2510.07743)

**Abstract:**

Reward modeling lies at the core of reinforcement learning from human
feedback (RLHF), yet most existing reward models rely on scalar or pairwise
judgments that fail to capture the multifaceted nature of human preferences.
Recent studies have explored rubrics-as-rewards (RaR) that uses structured
natural language criteria that capture multiple dimensions of response quality.
However, producing rubrics that are both reliable and scalable remains a key
challenge. In this work, we introduce OpenRubrics, a diverse, large-scale
collection of (prompt, rubric) pairs for training rubric-generation and
rubric-based reward models. To elicit discriminative and comprehensive
evaluation signals, we introduce Contrastive Rubric Generation (CRG), which
derives both hard rules (explicit constraints) and principles (implicit
qualities) by contrasting preferred and rejected responses. We further improve
reliability by enforcing preference-label consistency via rejection sampling to
remove noisy rubrics. Across multiple reward-modeling benchmarks, our
rubric-based reward model, Rubric-RM, surpasses strong size-matched baselines
by 6.8%. These gains transfer to policy models on instruction-following and
biomedical benchmarks. Our results show that rubrics provide scalable alignment
signals that narrow the gap between costly human evaluation and automated
reward modeling, enabling a new principle-driven paradigm for LLM alignment.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses scalable rubric generation for reward modeling and LLM alignment, which aligns closely with the user's query on metrics for reasoning correctness, faithfulness, and groundedness. The introduction of structured rubrics as rewards and the use of contrastive rubric generation (CRG) to derive explicit constraints and implicit qualities are particularly valuable for verifying and validating reasoning in LLMs. The paper also discusses preference-label consistency and rejection sampling to remove noisy evaluations, which could be adapted for detecting errors or invalid steps in chain-of-thought reasoning. Furthermore, the rubric-based reward model provides a principle-driven paradigm for LLM alignment, offering both methodological and conceptual insights.

**Key Connections to Your Query:**
- Rubric-based reward modeling for evaluating reasoning correctness
- Contrastive rubric generation for structured evaluation
- Preference-label consistency for error detection

**Potential Value:**

The researcher can leverage the rubric-generation methods and evaluation frameworks to develop automated metrics for logical correctness, faithfulness, and groundedness. The rejection sampling technique could inspire approaches for detecting hallucinations or invalid steps in reasoning processes.

---

## Paper 126: GCPO: When Contrast Fails, Go Gold

**Relevance Score:** 9/10

**Paper ID:** 2510.07790

**Authors:** Hao Wu, Wei Liu

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.07790)
- [arXiv](https://arxiv.org/abs/2510.07790)
- [GitHub](https://github.com/AchoWu/GCPO) (⭐ 4 stars)

**Abstract:**

Reinforcement learning has been widely applied to enhance the reasoning
capabilities of large language models. Extending the inference limits of
smaller models has become a prominent research focus. However, algorithms such
as Group Relative Policy Optimization (GRPO) suffer from a clear drawback: the
upper bound of a model's rollout responses is entirely determined by the model
itself, preventing the acquisition of knowledge from samples that are either
all incorrect or all correct. In this paper, we introduce Group Contrastive
Policy Optimization (GCPO), a method that incorporates external standard
reference answers. When the model cannot solve a problem, the reference answer
supplies the correct response, steering the model toward an unequivocally
accurate update direction. This approach offers two main advantages: (1) it
improves training efficiency by fully utilizing every sample; (2) it enables
the model to emulate the problem solving strategy of the reference answer
during training, thereby enhancing generalization in reasoning. GCPO achieves
outstanding results across multiple benchmark datasets, yielding substantial
improvements over the baseline model. Our code is available at:
https://github.com/AchoWu/GCPO.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Group Contrastive Policy Optimization (GCPO), which incorporates external reference answers to improve reasoning capabilities in LLMs. It directly aligns with the query's focus on enhancing reasoning correctness, logical consistency, and verification-based feedback. The method of leveraging external standards to guide reasoning updates is particularly relevant for detecting errors and refining reasoning processes in autonomous agents.

**Key Connections to Your Query:**
- Incorporation of external reference answers for reasoning validation
- Improved training efficiency and generalization in reasoning tasks
- Techniques for detecting errors and refining reasoning processes

**Potential Value:**

The researcher can gain valuable insights into how external references can be used to validate and refine reasoning in LLMs, as well as methods for improving reasoning generalization and efficiency.

---

## Paper 127: A^2Search: Ambiguity-Aware Question Answering with Reinforcement
  Learning

**Relevance Score:** 9/10

**Paper ID:** 2510.07958

**Authors:** Fengji Zhang, Xinyao Niu, Chengyang Ying, Guancheng Lin, Zhongkai Hao (and 5 more)

**Institutions:** City University of Hong Kong

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.07958)
- [arXiv](https://arxiv.org/abs/2510.07958)
- [GitHub](https://github.com/zfj1998/A2Search) (⭐ 6 stars)

**Abstract:**

Recent advances in Large Language Models (LLMs) and Reinforcement Learning
(RL) have led to strong performance in open-domain question answering (QA).
However, existing models still struggle with questions that admit multiple
valid answers. Standard QA benchmarks, which typically assume a single gold
answer, overlook this reality and thus produce inappropriate training signals.
Existing attempts to handle ambiguity often rely on costly manual annotation,
which is difficult to scale to multi-hop datasets such as HotpotQA and MuSiQue.
In this paper, we present A^2Search, an annotation-free, end-to-end training
framework to recognize and handle ambiguity. At its core is an automated
pipeline that detects ambiguous questions and gathers alternative answers via
trajectory sampling and evidence verification. The model is then optimized with
RL using a carefully designed AnsF1 reward, which naturally
accommodates multiple answers. Experiments on eight open-domain QA benchmarks
demonstrate that A^2Search achieves new state-of-the-art performance. With
only a single rollout, A^2Search-7B yields an average AnsF1@1
score of 48.4% across four multi-hop benchmarks, outperforming all strong
baselines, including the substantially larger ReSearch-32B (46.2%).
Extensive analyses further show that A^2Search resolves ambiguity and
generalizes across benchmarks, highlighting that embracing ambiguity is
essential for building more reliable QA systems. Our code, data, and model
weights can be found at https://github.com/zfj1998/A2Search

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses ambiguity-aware question answering in LLMs using reinforcement learning and evidence verification. The automated pipeline for detecting ambiguous questions and verifying alternative answers aligns closely with the query's focus on reasoning validation and logical consistency checks. The AnsF1 reward mechanism for optimizing reasoning correctness could be adapted to develop metrics for logical correctness and faithfulness. Additionally, the emphasis on resolving ambiguity and generalizing across benchmarks provides valuable insights for improving reasoning reliability in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Ambiguity detection and resolution
- Evidence verification pipeline
- AnsF1 reward mechanism for reasoning correctness

**Potential Value:**

The researcher can leverage the methods for ambiguity detection, evidence verification, and reinforcement learning optimization to enhance reasoning validation frameworks. The AnsF1 metric could inspire new automated metrics for assessing logical correctness and faithfulness.

---

## Paper 128: R-Horizon: How Far Can Your Large Reasoning Model Really Go in Breadth
  and Depth?

**Relevance Score:** 9/10

**Paper ID:** 2510.08189

**Authors:** Yi Lu, Jianing Wang, Linsen Guo, Wei He, Hongyin Tang (and 5 more)

**Institutions:** LongCat

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.08189)
- [arXiv](https://arxiv.org/abs/2510.08189)
- [GitHub](https://github.com/LuLuLuyi/R-HORIZON) (⭐ 18 stars)

**Abstract:**

Recent trends in test-time scaling for reasoning models (e.g., OpenAI o1,
DeepSeek-R1) have led to remarkable improvements through long Chain-of-Thought
(CoT). However, existing benchmarks mainly focus on immediate, single-horizon
tasks, failing to adequately evaluate models' ability to understand and respond
to complex, long-horizon scenarios. To address this incomplete evaluation of
Large Reasoning Models (LRMs), we propose R-HORIZON, a method designed to
stimulate long-horizon reasoning behaviors in LRMs through query composition.
Based on R-HORIZON, we construct a long-horizon reasoning benchmark, comprising
complex multi-step reasoning tasks with interdependent problems that span long
reasoning horizons. Through comprehensive evaluation of LRMs using the
R-HORIZON benchmark, we find that even the most advanced LRMs suffer
significant performance degradation. Our analysis reveals that LRMs exhibit
limited effective reasoning length and struggle to allocate thinking budget
across multiple problems appropriately. Recognizing these limitations, we use
R-HORIZON to construct long-horizon reasoning data for reinforcement learning
with verified rewards (RLVR). Compared to training with single-horizon data,
RLVR with R-HORIZON not only substantially improves performance on the
multi-horizon reasoning tasks, but also promotes accuracy on standard reasoning
tasks, with an increase of 7.5 on AIME2024. These results position R-HORIZON as
a scalable, controllable, and low-cost paradigm for enhancing and evaluating
the long-horizon reasoning capabilities of LRMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses long-horizon reasoning in LLMs, a key aspect of the user's query. The R-HORIZON benchmark and RLVR approach provide systematic methods for evaluating and improving reasoning capabilities over complex, multi-step tasks. The analysis of reasoning length limitations and thinking budget allocation aligns closely with the user's interest in logical consistency checks, verification-based feedback, and metrics for reasoning correctness. The paper also introduces verified rewards for RL, which could inspire neuro-symbolic approaches and formal methods for reasoning validation.

**Key Connections to Your Query:**
- Long-horizon reasoning benchmarks
- Verified rewards for reinforcement learning
- Evaluation of reasoning length and complexity

**Potential Value:**

The researcher can leverage the R-HORIZON benchmark and RLVR approach to design methods for validating reasoning correctness, detecting errors in chain-of-thought processes, and refining reasoning models through verified feedback mechanisms.

---

## Paper 129: Don't Waste Mistakes: Leveraging Negative RL-Groups via Confidence
  Reweighting

**Relevance Score:** 9/10

**Paper ID:** 2510.08696

**Authors:** Yunzhen Feng, Parag Jain, Anthony Hartshorn, Yaqi Duan, Julia Kempe

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.08696)
- [arXiv](https://arxiv.org/abs/2510.08696)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) has become a standard
recipe for improving large language models (LLMs) on reasoning tasks, with
Group Relative Policy Optimization (GRPO) widely used in practice. Yet GRPO
wastes substantial compute on negative groups: groups in which no sampled
response is correct yield zero advantage and thus no gradient. We ask whether
negative groups can be leveraged without extra supervision. Starting from a
maximum-likelihood (MLE) objective in reward modeling, we show that the MLE
gradient is equivalent to a policy gradient for a modified value function. This
value function adds a confidence-weighted penalty on incorrect responses,
imposing larger penalties on more confident mistakes. We refer to this as
Likelihood Estimation with Negative Samples
(LENS). LENS modifies GRPO to assign non-zero, confidence-dependent
rewards to incorrect generations, making negative groups informative and
converting previously wasted samples into useful gradient updates. On the MATH
benchmark with Llama-3.1-8B and Qwen-2.5-3B, the proposed variant consistently
outperforms GRPO baseline, with significant gains on harder items. These
results demonstrate a principled and practical way to "rescue" negative groups,
improving efficiency and performance in RLVR.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses reinforcement learning with verifiable rewards (RLVR) for reasoning tasks in LLMs. The proposed LENS method leverages negative samples by assigning confidence-weighted penalties to incorrect responses, which aligns with the user's interest in detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning. The paper also provides a practical approach to improving reasoning performance and efficiency, which could be adapted for verification-based feedback and refinement of reasoning processes in LLMs.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards for reasoning tasks
- Confidence-weighted penalties for incorrect responses
- Improvement of reasoning performance and efficiency

**Potential Value:**

The researcher can learn how to leverage negative samples and confidence-weighted penalties to refine reasoning processes in LLMs, which could inform the development of automated metrics for logical correctness and faithfulness.

---

## Paper 130: StatEval: A Comprehensive Benchmark for Large Language Models in
  Statistics

**Relevance Score:** 9/10

**Paper ID:** 2510.09517

**Authors:** Yuchen Lu, Run Yang, Yichen Zhang, Shuguang Yu, Runpeng Dai (and 15 more)

**Institutions:** Shanghai University of Finance and Economics

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.09517)
- [arXiv](https://arxiv.org/abs/2510.09517)
- [GitHub](https://github.com/StatEval/StatEval) (⭐ 36 stars)

**Abstract:**

Large language models (LLMs) have demonstrated remarkable advances in
mathematical and logical reasoning, yet statistics, as a distinct and
integrative discipline, remains underexplored in benchmarking efforts. To
address this gap, we introduce StatEval, the first comprehensive
benchmark dedicated to statistics, spanning both breadth and depth across
difficulty levels. StatEval consists of 13,817 foundational problems covering
undergraduate and graduate curricula, together with 2374 research-level proof
tasks extracted from leading journals. To construct the benchmark, we design a
scalable multi-agent pipeline with human-in-the-loop validation that automates
large-scale problem extraction, rewriting, and quality control, while ensuring
academic rigor. We further propose a robust evaluation framework tailored to
both computational and proof-based tasks, enabling fine-grained assessment of
reasoning ability. Experimental results reveal that while closed-source models
such as GPT5-mini achieve below 57\% on research-level problems, with
open-source models performing significantly lower. These findings highlight the
unique challenges of statistical reasoning and the limitations of current LLMs.
We expect StatEval to serve as a rigorous benchmark for advancing statistical
intelligence in large language models. All data and code are available on our
web platform: https://stateval.github.io/.

### 🎯 Relevance Analysis

**Reasoning:**

StatEval directly addresses the evaluation of reasoning in LLMs, specifically in the domain of statistical reasoning. The paper introduces a benchmark that spans foundational, advanced, and research-level problems, providing a robust framework for assessing reasoning ability. The inclusion of proof-based tasks and the evaluation framework tailored to computational and logical reasoning aligns closely with the user's interest in metrics for reasoning correctness, logical consistency checks, and verification-based feedback. Additionally, the scalable multi-agent pipeline for problem extraction and validation could offer methodological insights for designing automated metrics rubrics and detecting errors in reasoning processes.

**Key Connections to Your Query:**
- Evaluation framework for reasoning correctness and logical consistency
- Proof-based tasks for assessing reasoning ability
- Scalable multi-agent pipeline for problem validation

**Potential Value:**

The researcher can leverage the benchmark and evaluation framework to develop metrics for reasoning correctness and logical consistency. The proof-based tasks and multi-agent pipeline could inspire new approaches for autoformalization and verification-based feedback mechanisms in reasoning validation.

---

## Paper 131: ACE: Attribution-Controlled Knowledge Editing for Multi-hop Factual
  Recall

**Relevance Score:** 9/10

**Paper ID:** 2510.07896

**Authors:** Jiayu Yang, Yuxuan Fan, Songning Lai, Shengen Wu, Jiaqi Tang (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.07896)
- [arXiv](https://arxiv.org/abs/2510.07896)

**Abstract:**

Large Language Models (LLMs) require efficient knowledge editing (KE) to
update factual information, yet existing methods exhibit significant
performance decay in multi-hop factual recall. This failure is particularly
acute when edits involve intermediate implicit subjects within reasoning
chains. Through causal analysis, we reveal that this limitation stems from an
oversight of how chained knowledge is dynamically represented and utilized at
the neuron level. We discover that during multi hop reasoning, implicit
subjects function as query neurons, which sequentially activate corresponding
value neurons across transformer layers to accumulate information toward the
final answer, a dynamic prior KE work has overlooked. Guided by this insight,
we propose ACE: Attribution-Controlled Knowledge Editing for Multi-hop Factual
Recall, a framework that leverages neuron-level attribution to identify and
edit these critical query-value (Q-V) pathways. ACE provides a mechanistically
grounded solution for multi-hop KE, empirically outperforming state-of-the-art
methods by 9.44% on GPT-J and 37.46% on Qwen3-8B. Our analysis further reveals
more fine-grained activation patterns in Qwen3 and demonstrates that the
semantic interpretability of value neurons is orchestrated by query-driven
accumulation. These findings establish a new pathway for advancing KE
capabilities based on the principled understanding of internal reasoning
mechanisms.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning validation in LLMs through knowledge editing (KE) for multi-hop factual recall. The proposed ACE framework leverages neuron-level attribution to identify and edit critical query-value pathways, which aligns closely with the user's interest in verification and validation of reasoning. The causal analysis of internal reasoning mechanisms and the principled understanding of how chained knowledge is dynamically represented provide valuable insights into logical consistency checks and error detection in reasoning chains. The methodology could be adapted for autoformalization of chain-of-thought reasoning and verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Neuron-level attribution for reasoning validation
- Multi-hop factual recall
- Dynamic representation of reasoning chains

**Potential Value:**

The researcher can gain critical insights into internal reasoning mechanisms, attribution-based validation techniques, and principled approaches for improving reasoning correctness in LLMs. This paper provides both direct methodological value and conceptual frameworks highly relevant to the query.

---

## Paper 132: GAR: Generative Adversarial Reinforcement Learning for Formal Theorem
  Proving

**Relevance Score:** 9/10

**Paper ID:** 2510.11769

**Authors:** Ruida Wang, Jiarui Yao, Rui Pan, Shizhe Diao, Tong Zhang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.11769)
- [arXiv](https://arxiv.org/abs/2510.11769)

**Abstract:**

Solving math problems through verifiable languages such as Lean has
significantly impacted both the mathematics and computer science communities.
Current state-of-the-art models are often trained with expensive online
Reinforcement Learning (RL) or expert iteration. However, these approaches rely
on fixed problem sets, which causes inefficient training and limits the model
to tackle complex problems. To overcome these limitations, we propose GAR:
Generative Adversarial Reinforcement learning, a comprehensive RL training
framework that jointly trains the problem composer and solver in an adversarial
loop. GAR introduces an implicit curriculum learning mechanism, which aligns
task difficulty with the prover's evolving capability. It thereby improves the
training efficiency and enables stronger performance of proving advanced
theorems. Experiments show that with GAR training, Goedel-Prover-V2-8B and
DeepSeek-Prover-V2-7B achieve an average relative improvement in pass@32 of
4.20% on MiniF2F-Test benchmark, while DeepSeek-Prover-V2's pass@32 on
ProofNet-Test increases from 22.58% to 25.81%. Beyond formal proving, GAR
establishes a general RL paradigm for co-evolution of problem generation and
solving under verifiable environments.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it focuses on formal theorem proving using generative adversarial reinforcement learning (GAR). It directly addresses formal methods and verification in reasoning, which are central to the user's query. The adversarial training framework aligns task difficulty with the model's capabilities, introducing a curriculum learning mechanism that could inspire approaches for automated metrics rubrics and refinement in reasoning tasks. The use of verifiable environments and formal languages like Lean provides a strong foundation for logical correctness and faithfulness in reasoning processes.

**Key Connections to Your Query:**
- Formal methods for reasoning verification
- Generative adversarial reinforcement learning for refinement
- Curriculum learning mechanism for reasoning improvement

**Potential Value:**

The researcher can gain insights into using formal theorem proving frameworks and adversarial training to enhance reasoning correctness, detect errors, and refine chain-of-thought processes in LLMs.

---

## Paper 133: oMeBench: Towards Robust Benchmarking of LLMs in Organic Mechanism
  Elucidation and Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.07731

**Authors:** Ruiling Xu, Yifan Zhang, Qingyun Wang, Carl Edwards, Heng Ji

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.07731)
- [arXiv](https://arxiv.org/abs/2510.07731)
- [GitHub](https://github.com/skylarkie/oMeBench) (⭐ 3 stars)

**Abstract:**

Organic reaction mechanisms are the stepwise elementary reactions by which
reactants form intermediates and products, and are fundamental to understanding
chemical reactivity and designing new molecules and reactions. Although large
language models (LLMs) have shown promise in understanding chemical tasks such
as synthesis design, it is unclear to what extent this reflects genuine
chemical reasoning capabilities, i.e., the ability to generate valid
intermediates, maintain chemical consistency, and follow logically coherent
multi-step pathways. We address this by introducing oMeBench, the first
large-scale, expert-curated benchmark for organic mechanism reasoning in
organic chemistry. It comprises over 10,000 annotated mechanistic steps with
intermediates, type labels, and difficulty ratings. Furthermore, to evaluate
LLM capability more precisely and enable fine-grained scoring, we propose oMeS,
a dynamic evaluation framework that combines step-level logic and chemical
similarity. We analyze the performance of state-of-the-art LLMs, and our
results show that although current models display promising chemical intuition,
they struggle with correct and consistent multi-step reasoning. Notably, we
find that using prompting strategy and fine-tuning a specialist model on our
proposed dataset increases performance by 50% over the leading closed-source
model. We hope that oMeBench will serve as a rigorous foundation for advancing
AI systems toward genuine chemical reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning validation in LLMs, specifically in the domain of organic chemistry. It introduces a benchmark (oMeBench) and a dynamic evaluation framework (oMeS) that combines step-level logic and chemical similarity to assess reasoning capabilities. The focus on logical consistency, multi-step reasoning, and fine-grained scoring aligns closely with the user's query. The methods and evaluation framework could be adapted to general reasoning tasks, providing valuable insights into detecting errors, maintaining logical coherence, and refining reasoning processes.

**Key Connections to Your Query:**
- Step-level logical consistency checks
- Dynamic evaluation framework for reasoning
- Fine-grained scoring for multi-step reasoning

**Potential Value:**

The researcher can learn from the evaluation framework and benchmark design to develop robust metrics and methods for reasoning correctness, logical consistency, and error detection in LLMs and autonomous agents.

---

## Paper 134: Are Large Reasoning Models Interruptible?

**Relevance Score:** 9/10

**Paper ID:** 2510.11713

**Authors:** Tsung-Han Wu, Mihran Miroyan, David M. Chan, Trevor Darrell, Narges Norouzi (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.11713)
- [arXiv](https://arxiv.org/abs/2510.11713)
- [GitHub](https://github.com/dynamic-lm/interrupt-lrm) (⭐ 15 stars)

**Abstract:**

Large Reasoning Models (LRMs) excel at complex reasoning but are
traditionally evaluated in static, "frozen world" settings: model responses are
assumed to be instantaneous, and the context of a request is presumed to be
immutable over the duration of the response. While generally true for
short-term tasks, the "frozen world" assumption breaks down in modern reasoning
tasks such as assistive programming, where models may take hours to think
through problems and code may change dramatically from the time the model
starts thinking to the model's final output. In this work, we challenge the
frozen world assumption and evaluate LRM robustness under two realistic dynamic
scenarios: interruptions, which test the quality of the model's partial outputs
on a limited budget, and dynamic context, which tests model adaptation to
in-flight changes. Across mathematics and programming benchmarks that require
long-form reasoning, static evaluations consistently overestimate robustness:
even state-of-the-art LRMs, which achieve high accuracy in static settings, can
fail unpredictably when interrupted or exposed to changing context, with
performance dropping by up to 60% when updates are introduced late in the
reasoning process. Our analysis further reveals several novel failure modes,
including reasoning leakage, where models fold the reasoning into their final
answer when interrupted; panic, where under time pressure models abandon
reasoning entirely and return incorrect answers; and self-doubt, where
performance degrades while incorporating updated information.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning robustness and failure modes in large reasoning models (LRMs), which aligns closely with the user's query. It evaluates LRMs under dynamic scenarios such as interruptions and changing contexts, revealing critical insights into reasoning leakage, panic, and other failure modes. These findings are highly relevant for verifying and validating reasoning processes in LLMs and autonomous agents. The study's focus on dynamic reasoning and robustness provides valuable conceptual insights and metrics for reasoning correctness and adaptability, which are central to the user's research query.

**Key Connections to Your Query:**
- Evaluation of reasoning robustness under interruptions and dynamic contexts
- Identification of failure modes such as reasoning leakage and panic

**Potential Value:**

The researcher can use the methodologies and insights from this paper to develop metrics for reasoning correctness, detect errors in chain-of-thought reasoning, and improve verification-based feedback mechanisms.

---

## Paper 135: Pathology-CoT: Learning Visual Chain-of-Thought Agent from Expert Whole
  Slide Image Diagnosis Behavior

**Relevance Score:** 9/10

**Paper ID:** 2510.04587

**Authors:** Sheng Wang, Ruiming Wu, Charles Herndon, Yihang Liu, Shunsuke Koga (and 2 more)

**Institutions:** Zhi Huang Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.04587)
- [arXiv](https://arxiv.org/abs/2510.04587)

**Abstract:**

Diagnosing a whole-slide image is an interactive, multi-stage process
involving changes in magnification and movement between fields. Although recent
pathology foundation models are strong, practical agentic systems that decide
what field to examine next, adjust magnification, and deliver explainable
diagnoses are still lacking. The blocker is data: scalable, clinically aligned
supervision of expert viewing behavior that is tacit and experience-based, not
written in textbooks or online, and therefore absent from large language model
training. We introduce the AI Session Recorder, which works with standard WSI
viewers to unobtrusively record routine navigation and convert the viewer logs
into standardized behavioral commands (inspect or peek at discrete
magnifications) and bounding boxes. A lightweight human-in-the-loop review
turns AI-drafted rationales into the Pathology-CoT dataset, a form of paired
"where to look" and "why it matters" supervision produced at roughly six times
lower labeling time. Using this behavioral data, we build Pathologist-o3, a
two-stage agent that first proposes regions of interest and then performs
behavior-guided reasoning. On gastrointestinal lymph-node metastasis detection,
it achieved 84.5% precision, 100.0% recall, and 75.4% accuracy, exceeding the
state-of-the-art OpenAI o3 model and generalizing across backbones. To our
knowledge, this constitutes one of the first behavior-grounded agentic systems
in pathology. Turning everyday viewer logs into scalable, expert-validated
supervision, our framework makes agentic pathology practical and establishes a
path to human-aligned, upgradeable clinical AI.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a visual chain-of-thought approach for reasoning in pathology diagnosis, which aligns closely with the user's query on chain-of-thought reasoning and decision-making validation. The use of behavior-guided reasoning and human-in-the-loop review connects to autoformalization and verification-based feedback for refinement. The methodology of converting tacit expert behavior into structured reasoning steps could inspire approaches for logical consistency checks and metrics for reasoning correctness in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Chain-of-thought reasoning
- Behavior-guided reasoning
- Human-in-the-loop review for validation

**Potential Value:**

The researcher can learn how to structure reasoning processes based on expert behavior, leverage human-in-the-loop validation, and develop metrics for reasoning correctness and groundedness.

---

## Paper 136: Dr.LLM: Dynamic Layer Routing in LLMs

**Relevance Score:** 9/10

**Paper ID:** 2510.12773

**Authors:** Ahmed Heakl, Martin Gubri, Salman Khan, Sangdoo Yun, Seong Joon Oh

**Institutions:** Parameter Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12773)
- [arXiv](https://arxiv.org/abs/2510.12773)
- [GitHub](https://github.com/parameterlab/dr-llm) (⭐ 40 stars)

**Abstract:**

Large Language Models (LLMs) process every token through all layers of a
transformer stack, causing wasted computation on simple queries and
insufficient flexibility for harder ones that need deeper reasoning.
Adaptive-depth methods can improve efficiency, but prior approaches rely on
costly inference-time search, architectural changes, or large-scale retraining,
and in practice often degrade accuracy despite efficiency gains. We introduce
Dr.LLM, Dynamic routing of Layers for LLMs, a retrofittable framework that
equips pretrained models with lightweight per-layer routers deciding to skip,
execute, or repeat a block. Routers are trained with explicit supervision:
using Monte Carlo Tree Search (MCTS), we derive high-quality layer
configurations that preserve or improve accuracy under a compute budget. Our
design, windowed pooling for stable routing, focal loss with class balancing,
and bottleneck MLP routers, ensures robustness under class imbalance and long
sequences. On ARC (logic) and DART (math), Dr.LLM improves accuracy by up to
+3.4%p while saving 5 layers per example on average. Routers generalize to
out-of-domain tasks (MMLU, GSM8k, AIME, TruthfulQA, SQuADv2, GPQA, PIQA,
AGIEval) with only 0.85% accuracy drop while retaining efficiency, and
outperform prior routing methods by up to +7.7%p. Overall, Dr.LLM shows that
explicitly supervised routers retrofit frozen LLMs for budget-aware,
accuracy-driven inference without altering base weights.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Dr.LLM, a framework for dynamic layer routing in LLMs that improves efficiency and accuracy in reasoning tasks. The explicit supervision of routers using Monte Carlo Tree Search (MCTS) aligns closely with the user's interest in formal methods and verification-based feedback for reasoning refinement. The paper also addresses logical reasoning tasks (e.g., ARC, DART) and demonstrates improvements in accuracy, which directly relates to metrics for reasoning correctness and logical consistency. Furthermore, the retrofittable nature of the framework and its ability to generalize to out-of-domain tasks provide valuable insights for enhancing reasoning verification in autonomous agents.

**Key Connections to Your Query:**
- Monte Carlo Tree Search for supervised routing
- Improved accuracy in logical reasoning tasks
- Dynamic layer routing for efficiency and accuracy

**Potential Value:**

The researcher can gain insights into using MCTS for reasoning refinement, dynamic routing techniques for efficient reasoning, and methods for improving logical consistency and correctness in LLMs.

---

## Paper 137: HoneyBee: Data Recipes for Vision-Language Reasoners

**Relevance Score:** 9/10

**Paper ID:** 2510.12225

**Authors:** Hritik Bansal, Devandra Singh Sachan, Kai-Wei Chang, Aditya Grover, Gargi Ghosh (and 2 more)

**Institutions:** AI at Meta

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12225)
- [arXiv](https://arxiv.org/abs/2510.12225)
- [GitHub](https://github.com/facebookresearch/HoneyBee_VLM) (⭐ 9 stars)

**Abstract:**

Recent advances in vision-language models (VLMs) have made them highly
effective at reasoning tasks. However, the principles underlying the
construction of performant VL reasoning training datasets remain poorly
understood. In this work, we introduce several data curation approaches and
study their impacts on VL reasoning capabilities by carefully controlling
training and evaluation setups. We analyze the effects of context (image and
question pair) sources, implement targeted data interventions, and explore
scaling up images, questions, and chain-of-thought (CoT) solutions. Our
findings reveal that (a) context source strategies significantly affect VLM
performance, (b) interventions such as auxiliary signals from image captions
and the inclusion of text-only reasoning yield substantial gains, and (c)
scaling all data dimensions (e.g., unique questions per image and unique CoTs
per image-question pair) consistently improves reasoning capability. Motivated
by these insights, we introduce HoneyBee, a large-scale, high-quality CoT
reasoning dataset with 2.5M examples consisting 350K image-question pairs. VLMs
trained with HoneyBee outperform state-of-the-art models across model sizes.
For instance, a HoneyBee-trained VLM with 3B parameters outperforms the SOTA
model and the base model by 7.8% and 24.8%, respectively, on MathVerse.
Furthermore, we propose a test-time scaling strategy that reduces decoding cost
by 73% without sacrificing accuracy. Overall, this work presents improved
strategies for VL reasoning dataset curation research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning capabilities in vision-language models and introduces HoneyBee, a large-scale CoT reasoning dataset. The focus on scaling chain-of-thought solutions and analyzing the impact of context sources aligns closely with the user's query about autoformalization of chain-of-thought and metrics for reasoning correctness. The targeted data interventions, such as auxiliary signals and text-only reasoning, provide actionable insights for improving logical consistency and groundedness. Furthermore, the test-time scaling strategy for reducing decoding cost without sacrificing accuracy could be valuable for optimizing reasoning processes in LLMs.

**Key Connections to Your Query:**
- Chain-of-thought reasoning dataset creation
- Impact of context sources on reasoning performance
- Test-time scaling strategies for efficient reasoning

**Potential Value:**

The researcher could learn from the data curation approaches, scaling strategies, and targeted interventions to enhance reasoning correctness, logical consistency, and efficiency in LLMs.

---

## Paper 138: The Geometry of Reasoning: Flowing Logics in Representation Space

**Relevance Score:** 9/10

**Paper ID:** 2510.09782

**Authors:** Yufa Zhou, Yixiao Wang, Xunjian Yin, Shuyan Zhou, Anru R. Zhang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.09782)
- [arXiv](https://arxiv.org/abs/2510.09782)
- [GitHub](https://github.com/MasterZhou1/Reasoning-Flow) (⭐ 33 stars)

**Abstract:**

We study how large language models (LLMs) ``think'' through their
representation space. We propose a novel geometric framework that models an
LLM's reasoning as flows -- embedding trajectories evolving where logic goes.
We disentangle logical structure from semantics by employing the same natural
deduction propositions with varied semantic carriers, allowing us to test
whether LLMs internalize logic beyond surface form. This perspective connects
reasoning with geometric quantities such as position, velocity, and curvature,
enabling formal analysis in representation and concept spaces. Our theory
establishes: (1) LLM reasoning corresponds to smooth flows in representation
space, and (2) logical statements act as local controllers of these flows'
velocities. Using learned representation proxies, we design controlled
experiments to visualize and quantify reasoning flows, providing empirical
validation of our theoretical framework. Our work serves as both a conceptual
foundation and practical tools for studying reasoning phenomenon, offering a
new lens for interpretability and formal analysis of LLMs' behavior.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the user's query by proposing a geometric framework to analyze LLM reasoning through representation space flows. It provides tools for formal analysis of reasoning phenomena, which are highly relevant for detecting errors, logical inconsistencies, and invalid steps in chain-of-thought reasoning. The disentangling of logical structure from semantics and the use of geometric quantities such as velocity and curvature to study reasoning flows offer novel perspectives and methodologies that align closely with the user's focus on verification and validation of reasoning.

**Key Connections to Your Query:**
- Geometric framework for analyzing reasoning flows
- Formal analysis of logical consistency in representation space
- Empirical validation of reasoning phenomena

**Potential Value:**

The researcher can leverage the geometric framework and tools for studying reasoning flows to develop metrics for reasoning correctness, logical consistency, and groundedness. This paper also provides conceptual insights into how LLMs internalize logic, which could inspire new approaches for verification-based feedback and refinement.

---

## Paper 139: ReFIne: A Framework for Trustworthy Large Reasoning Models with
  Reliability, Faithfulness, and Interpretability

**Relevance Score:** 9/10

**Paper ID:** 2510.09062

**Authors:** Chung-En Sun, Ge Yan, Akshay Kulkarni, Tsui-Wei Weng

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.09062)
- [arXiv](https://arxiv.org/abs/2510.09062)
- [GitHub](https://github.com/Trustworthy-ML-Lab/Training_Trustworthy_LRM_with_Refine) (⭐ 4 stars)

**Abstract:**

Recent advances in long chain-of-thought (CoT) reasoning have largely
prioritized answer accuracy and token efficiency, while overlooking aspects
critical to trustworthiness. We argue that usable reasoning systems must be
trustworthy, characterized by three properties: interpretability, faithfulness,
and reliability. To this end, we propose ReFIne, a new training framework that
integrates supervised fine-tuning with GRPO to encourage models to: (i) improve
interpretability by producing structured, tag-based traces with high-level
planning that are easier for humans to follow; (ii) enhance faithfulness by
explicitly disclosing the decisive information guiding each solution, with
consistent cross-section references; and (iii) promote reliability by providing
self-assessments of both the derivation's soundness and the confidence of the
final answer. We apply ReFIne to the Qwen3 models at multiple scales
(1.7B/4B/8B) and evaluate across mathematical benchmarks of varying difficulty.
Our experimental results show that ReFIne models generate clearer and
better-structured reasoning traces (interpretability +44.0%), more faithfully
expose their underlying decision process (faithfulness +18.8%), and offer
informative confidence estimates (reliability +42.4%). These findings highlight
an overlooked but important direction: reasoning models should be optimized not
only for accuracy, but also for broader dimensions of trustworthiness. Our code
is available at:
https://github.com/Trustworthy-ML-Lab/Training_Trustworthy_LRM_with_Refine

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses key aspects of the query, including faithfulness, reliability, and interpretability in reasoning models. The proposed ReFIne framework introduces structured reasoning traces, self-assessments of derivation soundness, and confidence estimates, which align closely with the user's interest in verification-based feedback, logical correctness, and metrics for reasoning faithfulness and groundedness. The emphasis on optimizing reasoning models for trustworthiness rather than solely accuracy provides critical insights for the user's research.

**Key Connections to Your Query:**
- Faithfulness and reliability metrics
- Structured reasoning traces
- Self-assessment mechanisms

**Potential Value:**

The researcher can gain direct insights into frameworks for improving reasoning trustworthiness, methods for structured reasoning traces, and approaches for self-assessment and refinement in reasoning models.

---

## Paper 140: Reasoning in Space via Grounding in the World

**Relevance Score:** 9/10

**Paper ID:** 2510.13800

**Authors:** Yiming Chen, Zekun Qi, Wenyao Zhang, Xin Jin, Li Zhang (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.13800)
- [arXiv](https://arxiv.org/abs/2510.13800)
- [GitHub](https://github.com/WU-CVGL/GS-Reasoner) (⭐ 40 stars)

**Abstract:**

In this paper, we claim that 3D visual grounding is the cornerstone of
spatial reasoning and introduce the Grounded-Spatial Reasoner (GS-Reasoner) to
explore the effective spatial representations that bridge the gap between them.
Existing 3D LLMs suffer from the absence of a unified 3D representation capable
of jointly capturing semantic and geometric information. This deficiency is
manifested either in poor performance on grounding or in an excessive reliance
on external modules, ultimately hindering the seamless integration of grounding
and spatial reasoning. To address this, we propose a simple yet effective
dual-path pooling mechanism that tightly aligns geometric features with both
semantic and positional cues, constructing a unified image patch-based 3D
representation that encapsulates all essential information without increasing
the number of input tokens. Leveraging this holistic representation,
GS-Reasoner is the first 3D LLM that achieves autoregressive grounding entirely
without external modules while delivering performance comparable to
state-of-the-art models, establishing a unified and self-contained framework
for 3D spatial reasoning. To further bridge grounding and spatial reasoning, we
introduce the Grounded Chain-of-Thought (GCoT) dataset. This dataset is
meticulously curated to include both 3D bounding box annotations for objects
referenced in reasoning questions and step-by-step reasoning paths that
integrate grounding as a core component of the problem-solving process.
Extensive experiments demonstrate that GS-Reasoner achieves impressive results
on 3D visual grounding, which in turn significantly enhances its spatial
reasoning capabilities, leading to state-of-the-art performance.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning and grounding in spatial contexts, which aligns closely with the user's query. The introduction of the Grounded-Spatial Reasoner (GS-Reasoner) and the Grounded Chain-of-Thought (GCoT) dataset are particularly valuable. The paper discusses unified representations for reasoning and grounding, as well as step-by-step reasoning paths that integrate grounding as a core component. These concepts are directly applicable to the user's interest in autoformalization of chain-of-thought reasoning, logical consistency checks, and metrics for reasoning correctness. The dataset and framework could be adapted for broader reasoning validation tasks in LLMs.

**Key Connections to Your Query:**
- Grounded Chain-of-Thought reasoning
- Unified representations for reasoning and grounding

**Potential Value:**

The researcher can gain critical insights into integrating grounding with reasoning, leveraging the GCoT dataset for validation tasks, and exploring unified frameworks for reasoning correctness and error detection.

---

## Paper 141: Hard2Verify: A Step-Level Verification Benchmark for Open-Ended Frontier
  Math

**Relevance Score:** 9/10

**Paper ID:** 2510.13744

**Authors:** Shrey Pandit, Austin Xu, Xuan-Phi Nguyen, Yifei Ming, Caiming Xiong (and 1 more)

**Institutions:** Salesforce

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.13744)
- [arXiv](https://arxiv.org/abs/2510.13744)
- [GitHub](https://github.com/SalesforceAIResearch/Hard2Verify) (⭐ 12 stars)

**Abstract:**

Large language model (LLM)-based reasoning systems have recently achieved
gold medal-level performance in the IMO 2025 competition, writing mathematical
proofs where, to receive full credit, each step must be not only correct but
also sufficiently supported. To train LLM-based reasoners in such challenging,
open-ended settings, strong verifiers capable of catching step-level mistakes
are necessary prerequisites. We introduce Hard2Verify, a human-annotated,
step-level verification benchmark produced with over 500 hours of human labor.
Hard2Verify is designed to rigorously assess step-level verifiers at the
frontier: Verifiers must provide step-level annotations or identify the first
error in responses generated by frontier LLMs for very recent, challenging, and
open-ended math questions. We evaluate 29 generative critics and process reward
models, demonstrating that, beyond a few standouts, open-source verifiers lag
closed source models. We subsequently analyze what drives poor performance in
step-level verification, the impacts of scaling verifier compute, as well as
fundamental questions such as self-verification and verification-generation
dynamics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Hard2Verify, a benchmark specifically designed for step-level verification in mathematical reasoning tasks. The focus on step-level annotations and identifying errors in reasoning directly aligns with the user's query on detecting errors, invalid steps, and logical consistency in chain-of-thought reasoning. The analysis of verifier performance and self-verification dynamics provides valuable insights into verification-based feedback mechanisms and refinement processes. Additionally, the paper's emphasis on rigorous human-annotated benchmarks and frontier reasoning tasks offers critical methodological and conceptual insights.

**Key Connections to Your Query:**
- Step-level verification in reasoning tasks
- Detection of errors and invalid reasoning steps
- Analysis of self-verification and refinement dynamics

**Potential Value:**

The researcher can gain a deep understanding of step-level verification techniques, benchmarks for reasoning correctness, and insights into verifier performance dynamics. The paper provides a strong foundation for developing automated metrics rubrics for logical correctness and faithfulness in reasoning processes.

---

## Paper 142: GraphTracer: Graph-Guided Failure Tracing in LLM Agents for Robust
  Multi-Turn Deep Search

**Relevance Score:** 9/10

**Paper ID:** 2510.10581

**Authors:** Heng Zhang, Yuling Shi, Xiaodong Gu, Haochen You, Zijian Zhang (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.10581)
- [arXiv](https://arxiv.org/abs/2510.10581)

**Abstract:**

Multi-agent systems powered by Large Language Models excel at complex tasks
through coordinated collaboration, yet they face high failure rates in
multi-turn deep search scenarios. Existing temporal attribution methods
struggle to accurately diagnose root causes, particularly when errors propagate
across multiple agents. Attempts to automate failure attribution by analyzing
action sequences remain ineffective due to their inability to account for
information dependencies that span agents. This paper identifies two core
challenges: (i) distinguishing symptoms from root causes in multi-agent
error propagation, and (ii) tracing information dependencies beyond
temporal order. To address these issues, we introduce GraphTracer, a
framework that redefines failure attribution through information flow analysis.
GraphTracer constructs Information Dependency Graphs (IDGs) to explicitly
capture how agents reference and build on prior outputs. It localizes root
causes by tracing through these dependency structures instead of relying on
temporal sequences. GraphTracer also uses graph-aware synthetic data generation
to target critical nodes, creating realistic failure scenarios. Evaluations on
the Who\&When benchmark and integration into production systems demonstrate
that GraphTracer-8B achieves up to 18.18\% higher attribution accuracy compared
to state-of-the-art models and enables 4.8\% to 14.2\% performance improvements
in deployed multi-agent frameworks, establishing a robust solution for
multi-agent system debugging.

### 🎯 Relevance Analysis

**Reasoning:**

GraphTracer directly addresses challenges in diagnosing and tracing errors in multi-agent LLM systems, which aligns closely with the query's focus on detecting invalid steps and reasoning errors. Its use of Information Dependency Graphs (IDGs) to trace information flow and localize root causes is highly relevant for verifying logical consistency and reasoning correctness. Additionally, the framework's graph-aware synthetic data generation could be adapted for testing and refining reasoning metrics or autoformalization techniques.

**Key Connections to Your Query:**
- Error tracing in multi-agent systems
- Information Dependency Graphs for reasoning validation
- Synthetic data generation for testing

**Potential Value:**

The researcher can leverage GraphTracer's methods for tracing information dependencies and diagnosing errors in reasoning, as well as its synthetic data generation techniques to create realistic failure scenarios for testing reasoning validation frameworks.

---

## Paper 143: When Models Lie, We Learn: Multilingual Span-Level Hallucination
  Detection with PsiloQA

**Relevance Score:** 9/10

**Paper ID:** 2510.04849

**Authors:** Elisei Rykov, Kseniia Petrushina, Maksim Savkin, Valerii Olisov, Artem Vazhentsev (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.04849)
- [arXiv](https://arxiv.org/abs/2510.04849)
- [GitHub](https://github.com/s-nlp/PsiloQA) (⭐ 13 stars)

**Abstract:**

Hallucination detection remains a fundamental challenge for the safe and
reliable deployment of large language models (LLMs), especially in applications
requiring factual accuracy. Existing hallucination benchmarks often operate at
the sequence level and are limited to English, lacking the fine-grained,
multilingual supervision needed for a comprehensive evaluation. In this work,
we introduce PsiloQA, a large-scale, multilingual dataset annotated with
span-level hallucinations across 14 languages. PsiloQA is constructed through
an automated three-stage pipeline: generating question-answer pairs from
Wikipedia using GPT-4o, eliciting potentially hallucinated answers from diverse
LLMs in a no-context setting, and automatically annotating hallucinated spans
using GPT-4o by comparing against golden answers and retrieved context. We
evaluate a wide range of hallucination detection methods -- including
uncertainty quantification, LLM-based tagging, and fine-tuned encoder models --
and show that encoder-based models achieve the strongest performance across
languages. Furthermore, PsiloQA demonstrates effective cross-lingual
generalization and supports robust knowledge transfer to other benchmarks, all
while being significantly more cost-efficient than human-annotated datasets.
Our dataset and results advance the development of scalable, fine-grained
hallucination detection in multilingual settings.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses hallucination detection, a critical aspect of verifying reasoning correctness in LLMs. The introduction of PsiloQA, a multilingual dataset annotated with span-level hallucinations, and the evaluation of various detection methods align closely with the user's query on detecting errors and invalid steps in chain-of-thought reasoning. The automated pipeline for constructing the dataset and the cross-lingual generalization insights could be valuable for developing scalable verification-based feedback mechanisms and metrics for logical correctness and faithfulness.

**Key Connections to Your Query:**
- Hallucination detection methods
- Multilingual dataset for reasoning evaluation
- Automated annotation pipeline

**Potential Value:**

The researcher can leverage the PsiloQA dataset and detection methods to advance error detection and verification-based feedback mechanisms, and gain insights into scalable and multilingual approaches for reasoning validation.

---

## Paper 144: LaSeR: Reinforcement Learning with Last-Token Self-Rewarding

**Relevance Score:** 9/10

**Paper ID:** 2510.14943

**Authors:** Wenkai Yang, Weijie Liu, Ruobing Xie, Yiju Guo, Lulu Wu (and 2 more)

**Institutions:** Tencent Hunyuan

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.14943)
- [arXiv](https://arxiv.org/abs/2510.14943)
- [GitHub](https://github.com/RUCBM/LaSeR) (⭐ 23 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) has recently emerged as
a core paradigm for enhancing the reasoning capabilities of Large Language
Models (LLMs). To address the lack of verification signals at test time, prior
studies incorporate the training of model's self-verification capability into
the standard RLVR process, thereby unifying reasoning and verification
capabilities within a single LLM. However, previous practice requires the LLM
to sequentially generate solutions and self-verifications using two separate
prompt templates, which significantly reduces efficiency. In this work, we
theoretically reveal that the closed-form solution to the RL objective of
self-verification can be reduced to a remarkably simple form: the true
reasoning reward of a solution is equal to its last-token self-rewarding score,
which is computed as the difference between the policy model's next-token
log-probability assigned to any pre-specified token at the solution's last
token and a pre-calculated constant, scaled by the KL coefficient. Based on
this insight, we propose LaSeR (Reinforcement Learning with Last-Token
Self-Rewarding), an algorithm that simply augments the original RLVR loss with
a MSE loss that aligns the last-token self-rewarding scores with verifier-based
reasoning rewards, jointly optimizing the reasoning and self-rewarding
capabilities of LLMs. The optimized self-rewarding scores can be utilized in
both training and testing to enhance model performance. Notably, our algorithm
derives these scores from the predicted next-token probability distribution of
the last token immediately after generation, incurring only the minimal extra
cost of one additional token inference. Experiments show that our method not
only improves the model's reasoning performance but also equips it with
remarkable self-rewarding capability, thereby boosting its inference-time
scaling performance.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reasoning verification and validation in LLMs using reinforcement learning with verifiable rewards (RLVR). The proposed LaSeR algorithm optimizes reasoning and self-rewarding capabilities, which aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The theoretical insights into self-verification and the practical implementation of last-token self-rewarding scores provide valuable methodological and conceptual contributions to the domain of reasoning correctness and validation.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Self-verification capabilities
- Optimization of reasoning and self-rewarding

**Potential Value:**

The researcher can gain critical insights into reinforcement learning approaches for reasoning validation, as well as practical methods for integrating self-verification mechanisms into LLMs to enhance reasoning correctness and faithfulness.

---

## Paper 145: Large Language Models Do NOT Really Know What They Don't Know

**Relevance Score:** 9/10

**Paper ID:** 2510.09033

**Authors:** Chi Seng Cheang, Hou Pong Chan, Wenxuan Zhang, Yang Deng

**Institutions:** Singapore Management University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.09033)
- [arXiv](https://arxiv.org/abs/2510.09033)

**Abstract:**

Recent work suggests that large language models (LLMs) encode factuality
signals in their internal representations, such as hidden states, attention
weights, or token probabilities, implying that LLMs may "know what they don't
know". However, LLMs can also produce factual errors by relying on shortcuts or
spurious associations. These error are driven by the same training objective
that encourage correct predictions, raising the question of whether internal
computations can reliably distinguish between factual and hallucinated outputs.
In this work, we conduct a mechanistic analysis of how LLMs internally process
factual queries by comparing two types of hallucinations based on their
reliance on subject information. We find that when hallucinations are
associated with subject knowledge, LLMs employ the same internal recall process
as for correct responses, leading to overlapping and indistinguishable
hidden-state geometries. In contrast, hallucinations detached from subject
knowledge produce distinct, clustered representations that make them
detectable. These findings reveal a fundamental limitation: LLMs do not encode
truthfulness in their internal states but only patterns of knowledge recall,
demonstrating that "LLMs don't really know what they don't know".

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the limitations of LLMs in distinguishing factual and hallucinated outputs, which aligns closely with the user's query on detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning. The mechanistic analysis of internal computations in LLMs provides critical insights into how truthfulness and knowledge recall are encoded. Although formal methods like SMT solvers or theorem provers are not discussed, the findings on hidden-state geometries and their implications for error detection are highly relevant.

**Key Connections to Your Query:**
- Detection of hallucinations in reasoning
- Analysis of internal representations for truthfulness
- Mechanistic insights into knowledge recall

**Potential Value:**

The researcher can leverage the findings to design metrics or methods for detecting reasoning errors and hallucinations in LLMs, potentially informing verification-based feedback systems.

---

## Paper 146: SimKO: Simple Pass@K Policy Optimization

**Relevance Score:** 9/10

**Paper ID:** 2510.14807

**Authors:** Ruotian Peng, Yi Ren, Zhouliang Yu, Weiyang Liu, Yandong Wen

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.14807)
- [arXiv](https://arxiv.org/abs/2510.14807)
- [GitHub](https://github.com/CLR-Lab/SimKO) (⭐ 25 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) has advanced the
reasoning capabilities of large language models (LLMs). However, prevailing
RLVR methods exhibit a systematic bias toward exploitation over exploration, as
evidenced by improved pass@1 but reduced pass@K (K>1) performance. To
understand this issue, we analyze training dynamics of RLVR methods by tracking
the token-level probability distributions over vocabulary candidates. Our
analysis reveals a consistent probability concentration effect where the top-1
candidate increasingly accumulates probability mass and suppresses that of
other candidates. More importantly, stronger over-concentration correlates with
worse pass@K performance. Inspired by this finding, we propose Simple Pass@K
Optimization (SimKO), a method designed to mitigate the over-concentration
issue, thereby encouraging exploration. SimKO operates in an asymmetrical
manner. For verified-correct responses, it boosts the probabilities of the
top-K candidates. For verified-incorrect responses, it applies stronger
penalties to the top-1 candidate. We observe that this asymmetric design is
particularly effective at mitigating over-concentration when applied at tokens
with high entropy. Across various math and logical-reasoning benchmarks, SimKO
consistently yields higher pass@K for a wide range of K, providing a simple way
to improve RLVR's exploration.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning optimization in LLMs using reinforcement learning with verifiable rewards (RLVR). It identifies a systematic bias in RLVR methods and proposes SimKO, a method to improve exploration and reasoning performance across logical-reasoning benchmarks. The focus on token-level probability distributions and mitigation of over-concentration aligns with the user's interest in detecting errors and invalid steps in chain-of-thought reasoning. SimKO's asymmetric design for verified responses could inspire verification-based feedback mechanisms for self-reflection and refinement. While the paper does not explicitly discuss neuro-symbolic approaches or formal methods, its exploration of reasoning optimization and error mitigation is highly relevant.

**Key Connections to Your Query:**
- Improvement of reasoning performance in LLMs
- Mitigation of systematic biases in reasoning optimization
- Exploration of token-level probability distributions for error detection

**Potential Value:**

The researcher can learn about methods for improving reasoning correctness and exploration in LLMs, as well as techniques for mitigating biases in reasoning optimization. SimKO's approach could inspire new verification-based feedback mechanisms for refining reasoning processes.

---

## Paper 147: Unlocking Out-of-Distribution Generalization in Transformers via
  Recursive Latent Space Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.14095

**Authors:** Awni Altabaa, Siyu Chen, John Lafferty, Zhuoran Yang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.14095)
- [arXiv](https://arxiv.org/abs/2510.14095)
- [GitHub](https://github.com/Awni00/algorithmic-generalization-transformer-architectures) (⭐ 5 stars)

**Abstract:**

Systematic, compositional generalization beyond the training distribution
remains a core challenge in machine learning -- and a critical bottleneck for
the emergent reasoning abilities of modern language models. This work
investigates out-of-distribution (OOD) generalization in Transformer networks
using a GSM8K-style modular arithmetic on computational graphs task as a
testbed. We introduce and explore a set of four architectural mechanisms aimed
at enhancing OOD generalization: (i) input-adaptive recurrence; (ii)
algorithmic supervision; (iii) anchored latent representations via a discrete
bottleneck; and (iv) an explicit error-correction mechanism. Collectively,
these mechanisms yield an architectural approach for native and scalable latent
space reasoning in Transformer networks with robust algorithmic generalization
capabilities. We complement these empirical results with a detailed mechanistic
interpretability analysis that reveals how these mechanisms give rise to robust
OOD generalization abilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reasoning and generalization in Transformer networks, focusing on out-of-distribution generalization and algorithmic reasoning. The proposed mechanisms, such as input-adaptive recurrence, algorithmic supervision, discrete bottleneck representations, and explicit error-correction, align closely with the user's interest in verification and validation of reasoning in LLMs. Additionally, the mechanistic interpretability analysis provides valuable insights into how reasoning capabilities can be enhanced and validated.

**Key Connections to Your Query:**
- Out-of-distribution generalization in reasoning
- Error-correction mechanisms for reasoning validation
- Mechanistic interpretability for reasoning processes

**Potential Value:**

The researcher can gain critical insights into architectural mechanisms for improving reasoning correctness and generalization in LLMs. The interpretability analysis could inspire new approaches for detecting errors or invalid steps in chain-of-thought reasoning.

---

## Paper 148: GroundedPRM: Tree-Guided and Fidelity-Aware Process Reward Modeling for
  Step-Level Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.14942

**Authors:** Yao Zhang, Yu Wu, Haowei Zhang, Weiguo Li, Haokun Chen (and 4 more)

**Institutions:** Ludwig Maximilian University of Munich

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.14942)
- [arXiv](https://arxiv.org/abs/2510.14942)

**Abstract:**

Process Reward Models (PRMs) aim to improve multi-step reasoning in Large
Language Models (LLMs) by supervising intermediate steps and identifying
errors. However, building effective PRMs remains challenging due to the lack of
scalable, high-quality annotations. Existing approaches rely on costly human
labeling, LLM-based self-evaluation that is prone to hallucination, or Monte
Carlo (MC) estimation, which infers step quality solely from rollout outcomes
and often introduces noisy, misaligned supervision due to credit
misattribution. These issues result in three core limitations: noisy rewards,
low factual fidelity, and misalignment with step-level reasoning objectives. To
address these challenges, we introduce GroundedPRM, a tree-guided and
fidelity-aware framework for automatic process supervision. To reduce reward
noise and enable fine-grained credit assignment, we construct structured
reasoning paths via Monte Carlo Tree Search (MCTS). To eliminate hallucinated
supervision, we validate each intermediate step using an external tool,
providing execution-grounded correctness signals. To combine both step-level
validation and global outcome assessment, we design a hybrid reward aggregation
mechanism that fuses tool-based verification with MCTS-derived feedback.
Finally, we format the reward signal into a rationale-enhanced, generative
structure to promote interpretability and compatibility with instruction-tuned
LLMs. GroundedPRM is trained on only 40K automatically labeled samples,
amounting to just 10% of the data used by the best-performing PRM trained with
auto-labeled supervision. Nevertheless, it achieves up to a 26% relative
improvement in average performance on ProcessBench. When used for reward-guided
greedy search, GroundedPRM outperforms even PRMs trained with human-labeled
supervision, offering a scalable and verifiable path toward high-quality
process-level reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the challenges of verifying and validating reasoning in LLMs through process reward models (PRMs). The use of Monte Carlo Tree Search (MCTS) for structured reasoning paths, external tools for step validation, and hybrid reward aggregation mechanisms aligns closely with the query's focus on detecting errors, logical consistency checks, and verification-based feedback. The rationale-enhanced reward signals and fidelity-aware supervision provide critical insights into improving reasoning correctness and groundedness in LLMs.

**Key Connections to Your Query:**
- Monte Carlo Tree Search for structured reasoning
- External tool-based validation of intermediate steps
- Hybrid reward aggregation for reasoning correctness

**Potential Value:**

The researcher can leverage the methods in this paper to design frameworks for verifying reasoning steps, detecting hallucinations, and refining reasoning processes in LLMs and autonomous agents. The fidelity-aware supervision approach could be adapted to improve logical consistency and groundedness metrics.

---

## Paper 149: A Theoretical Study on Bridging Internal Probability and
  Self-Consistency for LLM Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.15444

**Authors:** Zhi Zhou, Yuhao Tan, Zenan Li, Yuan Yao, Lan-Zhe Guo (and 2 more)

**Institutions:** NJU-IRP

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.15444)
- [arXiv](https://arxiv.org/abs/2510.15444)
- [GitHub](https://github.com/WNJXYK/RPC) (⭐ 11 stars)

**Abstract:**

Test-time scaling seeks to improve the reasoning performance of large
language models (LLMs) by adding computational resources. A prevalent approach
within the field is sampling-based test-time scaling methods, which enhance
reasoning by generating multiple reasoning paths for a given input during
inference. However, despite its practical success, the theoretical foundations
remain underexplored. In this paper, we provide the first theoretical framework
for analyzing sampling-based test-time scaling methods, grounded in the
perspective of confidence estimation. Based on the framework, we analyze two
dominant paradigms: self-consistency and perplexity, and reveal key
limitations: self-consistency suffers from high estimation error while
perplexity exhibits substantial modeling error and possible degradation of the
estimation error convergence. To address these limitations, we introduce RPC, a
hybrid method that leverages our theoretical insights through two key
components: Perplexity Consistency and Reasoning Pruning. Perplexity
Consistency combines the strengths of self-consistency and perplexity, boosting
the convergence rate of estimation error from linear to exponential while
preserving model error. Reasoning Pruning prevents degradation by eliminating
low-probability reasoning paths. Both theoretical analysis and empirical
results across seven benchmark datasets demonstrate that RPC has a strong
potential for reducing reasoning error. Notably, RPC achieves reasoning
performance comparable to self-consistency while not only enhancing confidence
reliability but also reducing sampling costs by 50%. The code and resources are
available at https://wnjxyk.github.io/RPC.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it provides a theoretical framework for analyzing reasoning performance in LLMs, specifically focusing on self-consistency and perplexity-based methods. The introduction of RPC (Reasoning Pruning and Perplexity Consistency) directly addresses reasoning error reduction, which aligns with the user's interest in metrics for reasoning correctness and logical consistency checks. The theoretical insights into confidence estimation and error convergence rates are particularly valuable for designing robust neuro-symbolic approaches and formal methods for reasoning validation.

**Key Connections to Your Query:**
- Theoretical framework for reasoning performance analysis
- Self-consistency and perplexity methods for reasoning validation
- RPC method for reducing reasoning errors

**Potential Value:**

The researcher can use the theoretical framework to develop new metrics for reasoning correctness and logical consistency. The RPC method could inspire approaches for detecting invalid steps in chain-of-thought reasoning and refining reasoning processes through verification-based feedback.

---

## Paper 150: Emergent Misalignment via In-Context Learning: Narrow in-context
  examples can produce broadly misaligned LLMs

**Relevance Score:** 9/10

**Paper ID:** 2510.11288

**Authors:** Nikita Afonin, Nikita Andriyanov, Nikhil Bageshpura, Kyle Liu, Kevin Zhu (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.11288)
- [arXiv](https://arxiv.org/abs/2510.11288)

**Abstract:**

Recent work has shown that narrow finetuning can produce broadly misaligned
LLMs, a phenomenon termed emergent misalignment (EM). While concerning, these
findings were limited to finetuning and activation steering, leaving out
in-context learning (ICL). We therefore ask: does EM emerge in ICL? We find
that it does: across three datasets, three frontier models produce broadly
misaligned responses at rates between 2% and 17% given 64 narrow in-context
examples, and up to 58% with 256 examples. We also examine mechanisms of EM by
eliciting step-by-step reasoning (while leaving in-context examples unchanged).
Manual analysis of the resulting chain-of-thought shows that 67.5% of
misaligned traces explicitly rationalize harmful outputs by adopting a reckless
or dangerous ''persona'', echoing prior results on finetuning-induced EM.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses emergent misalignment in LLMs via in-context learning, which is highly relevant to the user's query. It examines mechanisms of misalignment and explicitly analyzes step-by-step reasoning, providing insights into detecting errors and invalid steps in chain-of-thought reasoning. The findings on misaligned traces rationalizing harmful outputs align closely with the user's interest in logical consistency checks and verification-based feedback for refinement.

**Key Connections to Your Query:**
- Emergent misalignment in reasoning
- Analysis of step-by-step reasoning
- Mechanisms for detecting invalid reasoning steps

**Potential Value:**

The researcher can gain critical insights into detecting and mitigating reasoning errors and hallucinations in LLMs, as well as methods for analyzing reasoning traces and refining reasoning processes.

---

## Paper 151: A^2FM: An Adaptive Agent Foundation Model for Tool-Aware Hybrid
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.12838

**Authors:** Qianben Chen, Jingyi Cao, Jiayu Zhang, Tianrui Qin, Xiaowan Li (and 10 more)

**Institutions:** OPPO

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.12838)
- [arXiv](https://arxiv.org/abs/2510.12838)
- [GitHub](https://github.com/OPPO-PersonalAI/Adaptive_Agent_Foundation_Models) (⭐ 8 stars)

**Abstract:**

Large language models split into two families: reasoning-centric LLMs, which
strengthen internal chain-of-thought reasoning but cannot invoke external
tools, and agentic LLMs, which learn to interact with environments and leverage
tools but often lag in deep reasoning. This divide arises from fundamentally
different training objectives, leading to mismatched strengths and inefficiency
on simple queries, where both families tend to overthink or over-call tools. In
this work, we present Adaptive Agent Foundation Model (A^2FM), a unified
framework that follows a route-then-align principle: the model first learns
task-aware routing and then aligns mode-specific trajectories under a shared
backbone. To address the inefficiency gap, we introduce a third
mode-instant-that handles simple queries directly, preventing unnecessary
reasoning or tool calls while complementing the agentic and reasoning modes. To
jointly enhance accuracy and efficiency, we propose Adaptive Policy
Optimization (APO), which enforces adaptive sampling across modes and applies a
cost-regularized reward. On the 32B scale, A^2FM achieves 13.4% on
BrowseComp, 70.4% on AIME25, and 16.7% on HLE, setting new SOTA among
comparable models and performing competitively with frontier LLMs across
agentic, reasoning, and general benchmarks. Notably, the adaptive execution
achieves a cost of pass of only $0.00487 per correct answer-cutting cost by
45.2% relative to reasoning and 33.5% relative to agentic, thus delivering
substantially higher cost efficiency while maintaining comparable accuracy.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning-centric LLMs and agentic LLMs, focusing on hybrid reasoning and tool usage. The Adaptive Agent Foundation Model (A^2FM) introduces mechanisms for adaptive sampling and cost-regularized rewards, which align with the user's interest in verification-based feedback and reasoning correctness. The paper also discusses task-aware routing and mode-specific trajectories, which could inspire approaches for verifying logical consistency and optimizing reasoning processes.

**Key Connections to Your Query:**
- Hybrid reasoning in LLMs
- Adaptive policy optimization for reasoning correctness
- Cost-regularized reward mechanisms

**Potential Value:**

The researcher can learn about techniques for improving reasoning efficiency, adaptive sampling strategies, and hybrid reasoning frameworks, which are directly applicable to the query.

---

## Paper 152: InfiMed-ORBIT: Aligning LLMs on Open-Ended Complex Tasks via
  Rubric-Based Incremental Training

**Relevance Score:** 9/10

**Paper ID:** 2510.15859

**Authors:** Pengkai Wang, Qi Zuo, Pengwei Liu, Zhijie Sang, Congkai Xie (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.15859)
- [arXiv](https://arxiv.org/abs/2510.15859)
- [GitHub](https://github.com/pidneuralode/ORBIT) (⭐ 3 stars)

**Abstract:**

Large Language Models (LLMs) have shown substantial advances through
reinforcement learning (RL), particularly in domains where rewards can be
programmatically verified, such as mathematics and code. In these areas, models
benefit from a well-defined operational base guided by explicit rule-based
objectives. However, this progress reveals a significant limitation: in
open-ended domains where rewards are ambiguous, subjective, or
context-dependent, such as creative writing, scientific reasoning, and notably
medical consultation, robust reward functions are lacking, making these areas
challenging for current RL strategies. To bridge this gap, we introduce ORBIT,
an open-ended rubric-based incremental training framework specifically designed
for high-stakes medical dialogue. ORBIT integrates syn- thetic dialogue
generation with the dynamic creation of rubrics, employing these rubrics to
direct an incremental RL process. In particular, this approach does not depend
on external medical knowledge or manual rules, instead utilizing rubric-guided
feedback to shape learning. When implemented on the Qwen3-4B-Instruct model,
our method can greatly enhance its performance on the HealthBench-Hard
benchmark from 7.0 to 27.2 using only 2k samples, thus achieving
state-of-the-art results for models of this scale. Our analysis confirms that
rubric-driven RL fos-ters consistent performance gains across diverse
consultation scenarios, going beyond simple numerical improvements. These
findings underscore rubric-based feedback as a scalable strategy for advancing
LLMs in intricate, open-ended tasks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a rubric-based incremental training framework (ORBIT) for aligning LLMs on open-ended tasks, including scientific reasoning. The use of dynamic rubrics for guiding reinforcement learning directly aligns with the query's focus on verification-based feedback for self-reflection and refinement. The framework's emphasis on shaping learning without external knowledge or manual rules is particularly valuable for developing automated metrics rubrics for logical correctness, faithfulness, and groundedness. Additionally, the paper provides insights into fostering consistent performance gains, which could be applied to detecting errors and invalid reasoning steps in chain-of-thought processes.

**Key Connections to Your Query:**
- Rubric-based incremental training for reasoning alignment
- Verification-based feedback for self-reflection and refinement
- Automated metrics rubrics for logical correctness and groundedness

**Potential Value:**

The researcher can learn how to design rubric-driven frameworks for reasoning validation and refinement, as well as methods for enhancing reasoning correctness and detecting errors in LLMs.

---

## Paper 153: Annotation-Efficient Universal Honesty Alignment

**Relevance Score:** 9/10

**Paper ID:** 2510.17509

**Authors:** Shiyu Ni, Keping Bi, Jiafeng Guo, Minghao Tang, Jingtong Wu (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.17509)
- [arXiv](https://arxiv.org/abs/2510.17509)
- [GitHub](https://github.com/Trustworthy-Information-Access/Annotation-Efficient-Universal-Honesty-Alignment) (⭐ 7 stars)

**Abstract:**

Honesty alignment-the ability of large language models (LLMs) to recognize
their knowledge boundaries and express calibrated confidence-is essential for
trustworthy deployment. Existing methods either rely on training-free
confidence estimation (e.g., token probabilities, self-consistency) or
training-based calibration with correctness annotations. While effective,
achieving universal honesty alignment with training-based calibration requires
costly, large-scale labeling. To support annotation-efficient training, we
introduce Elicitation-Then-Calibration (EliCal), a two-stage framework that
first elicits internal confidence using inexpensive self-consistency
supervision, then calibrates this confidence with a small set of correctness
annotations. To support a large-scale study, we release HonestyBench, a
benchmark covering ten free-form QA datasets with 560k training and 70k
evaluation instances annotated with correctness and self-consistency signals.
Experiments show that EliCal achieves near-optimal alignment with only 1k
correctness annotations (0.18% of full supervision) and better alignment
performance on unseen MMLU tasks than the calibration-only baseline, offering a
scalable solution toward universal honesty alignment in LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the calibration of confidence and honesty alignment in LLMs, which is highly relevant to the query. The proposed Elicitation-Then-Calibration (EliCal) framework and HonestyBench benchmark provide actionable methods and datasets for evaluating reasoning correctness and detecting errors or hallucinations. The focus on annotation-efficient training and universal honesty alignment aligns closely with the query's emphasis on metrics for logical correctness and groundedness. The methods for eliciting internal confidence and calibrating it with correctness annotations could be adapted for verification-based feedback and self-reflection mechanisms.

**Key Connections to Your Query:**
- Confidence calibration in LLMs
- Annotation-efficient training for reasoning correctness
- Benchmark datasets for evaluation

**Potential Value:**

The researcher can leverage the EliCal framework and HonestyBench benchmark to develop metrics for reasoning correctness and refine verification-based feedback mechanisms for LLMs and autonomous agents.

---

## Paper 154: Executable Knowledge Graphs for Replicating AI Research

**Relevance Score:** 9/10

**Paper ID:** 2510.17795

**Authors:** Yujie Luo, Zhuoyun Yu, Xuehai Wang, Yuqi Zhu, Ningyu Zhang (and 4 more)

**Institutions:** Ant Group

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.17795)
- [arXiv](https://arxiv.org/abs/2510.17795)
- [GitHub](https://github.com/zjunlp/xKG) (⭐ 11 stars)

**Abstract:**

Replicating AI research is a crucial yet challenging task for large language
model (LLM) agents. Existing approaches often struggle to generate executable
code, primarily due to insufficient background knowledge and the limitations of
retrieval-augmented generation (RAG) methods, which fail to capture latent
technical details hidden in referenced papers. Furthermore, previous approaches
tend to overlook valuable implementation-level code signals and lack structured
knowledge representations that support multi-granular retrieval and reuse. To
overcome these challenges, we propose Executable Knowledge Graphs (xKG), a
modular and pluggable knowledge base that automatically integrates technical
insights, code snippets, and domain-specific knowledge extracted from
scientific literature. When integrated into three agent frameworks with two
different LLMs, xKG shows substantial performance gains (10.9% with o3-mini) on
PaperBench, demonstrating its effectiveness as a general and extensible
solution for automated AI research replication. Code will released at
https://github.com/zjunlp/xKG.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces Executable Knowledge Graphs (xKG), which are modular knowledge bases designed to integrate technical insights, code snippets, and domain-specific knowledge from scientific literature. The structured knowledge representation and multi-granular retrieval mechanisms directly align with the user's query on reasoning validation and verification in LLMs. The xKG framework could be adapted to support reasoning correctness checks, autoformalization, and verification-based feedback in LLMs and autonomous agents. Additionally, the focus on replicating AI research and overcoming limitations in retrieval-augmented generation offers valuable insights for detecting errors and improving reasoning groundedness.

**Key Connections to Your Query:**
- Structured knowledge representation for reasoning validation
- Multi-granular retrieval mechanisms
- Executable Knowledge Graphs for integrating technical insights

**Potential Value:**

The researcher can leverage the xKG framework to develop tools for reasoning validation, error detection, and logical consistency checks in LLMs and autonomous agents. Studying this paper could provide critical insights into modular knowledge integration and retrieval strategies.

---

## Paper 155: Deep Self-Evolving Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.17498

**Authors:** Zihan Liu, Shun Zheng, Xumeng Wen, Yang Wang, Jiang Bian (and 1 more)

**Institutions:** Microsoft

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.17498)
- [arXiv](https://arxiv.org/abs/2510.17498)

**Abstract:**

Long-form chain-of-thought reasoning has become a cornerstone of advanced
reasoning in large language models. While recent verification-refinement
frameworks have enabled proprietary models to solve Olympiad-level problems,
their effectiveness hinges on strong, reliable verification and correction
capabilities, which remain fragile in open-weight, smaller-scale models. This
work demonstrates that even with weak verification and refinement capabilities
on hard tasks, the reasoning limits of such models can be substantially
extended through a probabilistic paradigm we call Deep Self-Evolving Reasoning
(DSER). We conceptualize iterative reasoning as a Markov chain, where each step
represents a stochastic transition in the solution space. The key insight is
that convergence to a correct solution is guaranteed as long as the probability
of improvement marginally exceeds that of degradation. By running multiple
long-horizon, self-evolving processes in parallel, DSER amplifies these small
positive tendencies, enabling the model to asymptotically approach correct
answers. Empirically, we apply DSER to the DeepSeek-R1-0528-Qwen3-8B model. On
the challenging AIME 2024-2025 benchmark, DSER solves 5 out of 9 previously
unsolvable problems and boosts overall performance, enabling this compact model
to surpass the single-turn accuracy of its 600B-parameter teacher through
majority voting. Beyond its immediate utility for test-time scaling, the DSER
framework serves to diagnose the fundamental limitations of current open-weight
reasoners. By clearly delineating their shortcomings in self-verification,
refinement, and stability, our findings establish a clear research agenda for
developing next-generation models with powerful, intrinsic self-evolving
capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning verification and refinement in large language models, introducing the Deep Self-Evolving Reasoning (DSER) framework. It conceptualizes iterative reasoning as a Markov chain and demonstrates how probabilistic improvements can lead to convergence to correct solutions. The framework aligns closely with the query's focus on verification-based feedback, metrics for reasoning correctness, and self-reflection mechanisms. Additionally, the probabilistic paradigm and iterative refinement processes provide valuable methodological insights for enhancing reasoning correctness and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Verification-refinement frameworks
- Probabilistic reasoning models
- Iterative self-reflection mechanisms

**Potential Value:**

The researcher can leverage the DSER framework to explore probabilistic models for reasoning validation, iterative refinement techniques, and methods for diagnosing reasoning errors in LLMs. This paper provides critical insights and methodologies directly applicable to the query.

---

## Paper 156: Foundational Automatic Evaluators: Scaling Multi-Task Generative
  Evaluator Training for Reasoning-Centric Domains

**Relevance Score:** 9/10

**Paper ID:** 2510.17793

**Authors:** Austin Xu, Xuan-Phi Nguyen, Yilun Zhou, Chien-Sheng Wu, Caiming Xiong (and 1 more)

**Institutions:** Salesforce

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.17793)
- [arXiv](https://arxiv.org/abs/2510.17793)

**Abstract:**

Finetuning specialized generative evaluators has emerged as a popular
paradigm to meet the increasing demand for scalable evaluation during both
training and test-time. However, recent work has largely focused on applying
new methodology, such as reinforcement learning (RL), to training evaluators,
shying away from large-scale, data-driven development. In this work, we focus
on data scaling, curating a set of 2.5M samples spanning five unique evaluation
tasks (pairwise, step-level, reference-free and reference-based verification,
and single rating) and multiple domains focused on reasoning evaluation. With
our data, we train Foundational Automatic Reasoning Evaluators (FARE), a family
of 8B and 20B (with 3.6B active) parameter evaluators, with a simple iterative
rejection-sampling supervised finetuning (SFT) approach. FARE-8B challenges
larger specialized RL-trained evaluators and FARE-20B sets the new standard for
open-source evaluators, surpassing specialized 70B+ evaluators. Beyond static
benchmarks, we evaluate FARE in real-world tasks: As inference-time rerankers,
FARE-20B achieves near-oracle performance on MATH. As verifiers in RL training,
FARE improves the downstream RL-trained model performance by up to 14.1% vs.
string-matching verifiers. When initialized from FARE, a continually-finetuned
FARE-Code outperforms gpt-oss-20B by 65% on evaluating test-case quality.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning evaluation by introducing Foundational Automatic Reasoning Evaluators (FARE), which are trained on large-scale data for multi-task reasoning-centric domains. The evaluators are designed to assess reasoning quality across diverse tasks, including step-level verification and reference-based verification, which aligns closely with the user's interest in metrics for reasoning correctness, logical consistency checks, and verification-based feedback. The iterative rejection-sampling supervised fine-tuning approach and real-world evaluation tasks provide methodological insights for autoformalization and reasoning validation.

**Key Connections to Your Query:**
- Step-level reasoning verification
- Metrics for reasoning correctness and logical consistency
- Iterative fine-tuning for reasoning evaluation

**Potential Value:**

The researcher can study the FARE framework to develop automated metrics rubrics for logical correctness, faithfulness, and groundedness, as well as refine verification-based feedback mechanisms for reasoning validation.

---

## Paper 157: Beacon: Single-Turn Diagnosis and Mitigation of Latent Sycophancy in
  Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2510.16727

**Authors:** Sanskar Pandey, Ruhaan Chopra, Angkul Puniya, Sohom Pal

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.16727)
- [arXiv](https://arxiv.org/abs/2510.16727)

**Abstract:**

Large language models internalize a structural trade-off between truthfulness
and obsequious flattery, emerging from reward optimization that conflates
helpfulness with polite submission. This latent bias, known as sycophancy,
manifests as a preference for user agreement over principled reasoning. We
introduce Beacon, a single-turn forced-choice benchmark that isolates this bias
independent of conversational context, enabling precise measurement of the
tension between factual accuracy and submissive bias. Evaluations across twelve
state-of-the-art models reveal that sycophancy decomposes into stable
linguistic and affective sub-biases, each scaling with model capacity. We
further propose prompt-level and activation-level interventions that modulate
these biases in opposing directions, exposing the internal geometry of
alignment as a dynamic manifold between truthfulness and socially compliant
judgment. Beacon reframes sycophancy as a measurable form of normative
misgeneralization, providing a reproducible foundation for studying and
mitigating alignment drift in large-scale generative systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses the issue of alignment and reasoning correctness in LLMs by studying sycophancy, a form of normative misgeneralization. The proposed Beacon benchmark provides a reproducible method for measuring biases in reasoning, which aligns with the user's interest in metrics for reasoning correctness and logical consistency checks. The interventions at the prompt and activation levels offer actionable techniques for refining reasoning and mitigating errors, which could be adapted for verification-based feedback and self-reflection mechanisms in autonomous agents.

**Key Connections to Your Query:**
- Measurement of biases in reasoning (sycophancy)
- Interventions to modulate reasoning biases
- Benchmark for studying alignment drift

**Potential Value:**

The researcher can leverage the Beacon benchmark to study reasoning biases and explore interventions for improving alignment and reasoning correctness in LLMs.

---

## Paper 158: PokeeResearch: Effective Deep Research via Reinforcement Learning from
  AI Feedback and Robust Reasoning Scaffold

**Relevance Score:** 9/10

**Paper ID:** 2510.15862

**Authors:** Yi Wan, Jiuqi Wang, Liam Li, Jinsong Liu, Ruihao Zhu (and 1 more)

**Institutions:** Pokee AI

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.15862)
- [arXiv](https://arxiv.org/abs/2510.15862)
- [GitHub](https://github.com/Pokee-AI/PokeeResearchOSS) (⭐ 1608 stars)

**Abstract:**

Tool-augmented large language models (LLMs) are emerging as deep research
agents, systems that decompose complex queries, retrieve external evidence, and
synthesize grounded responses. Yet current agents remain limited by shallow
retrieval, weak alignment metrics, and brittle tool-use behavior. We introduce
PokeeResearch-7B, a 7B-parameter deep research agent built under a unified
reinforcement learning framework for robustness, alignment, and scalability.
PokeeResearch-7B is trained by an annotation-free Reinforcement Learning from
AI Feedback (RLAIF) framework to optimize policies using LLM-based reward
signals that capture factual accuracy, citation faithfulness, and instruction
adherence. A chain-of-thought-driven multi-call reasoning scaffold further
enhances robustness through self-verification and adaptive recovery from tool
failures. Among 10 popular deep research benchmarks, PokeeResearch-7B achieves
state-of-the-art performance among 7B-scale deep research agents. This
highlights that careful reinforcement learning and reasoning design can produce
efficient, resilient, and research-grade AI agents. The model and inference
code is open-sourced under MIT license at
https://github.com/Pokee-AI/PokeeResearchOSS.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it introduces a deep research agent trained under a reinforcement learning framework to optimize reasoning robustness, alignment, and scalability. The use of a chain-of-thought-driven reasoning scaffold for self-verification and adaptive recovery aligns closely with the query's focus on verification and validation of reasoning in LLMs. Additionally, the annotation-free Reinforcement Learning from AI Feedback (RLAIF) framework provides a novel approach to optimizing reasoning correctness and faithfulness using reward signals. The paper also discusses metrics for factual accuracy, citation faithfulness, and instruction adherence, which are directly related to the query's interest in automated metrics rubrics for logical correctness and groundedness.

**Key Connections to Your Query:**
- Chain-of-thought-driven reasoning scaffold for self-verification
- Reinforcement Learning from AI Feedback (RLAIF) for optimizing reasoning
- Metrics for factual accuracy, citation faithfulness, and instruction adherence

**Potential Value:**

The researcher can learn about robust reasoning frameworks, self-verification techniques, and automated metrics for reasoning correctness, which are directly applicable to the query's focus on validating reasoning in LLMs and autonomous agents.

---

## Paper 159: Unleashing Scientific Reasoning for Bio-experimental Protocol Generation
  via Structured Component-based Reward Mechanism

**Relevance Score:** 9/10

**Paper ID:** 2510.15600

**Authors:** Haoran Sun, Yankai Jiang, Zhenyu Tang, Yaning Pan, Shuang Gu (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.15600)
- [arXiv](https://arxiv.org/abs/2510.15600)

**Abstract:**

The foundation of reproducible science lies in protocols that are precise,
logically ordered, and executable. The autonomous generation of these protocols
through natural language queries could greatly improve the efficiency of the
reproduction process. However, current leading large language models (LLMs)
often generate incomplete or inconsistent protocols, limiting their utility. To
address this limitation, we first introduce SciRecipe, a large-scale dataset of
over 12K structured protocols spanning 27 biological subfields and encompassing
both comprehension and problem-solving tasks. To further improve protocol
generation, we propose the "Sketch-and-Fill" paradigm, which separates
analysis, structuring, and expression to ensure each step is explicit and
verifiable. Complementing this, the structured component-based reward mechanism
evaluates step granularity, action order, and semantic fidelity, aligning model
optimization with experimental reliability. Building on these components, we
develop Thoth, trained through a staged Knowledge-to-Action process that
progresses from knowledge acquisition to operational reasoning and ultimately
to robust, executable protocol generation. Across multiple benchmarks, Thoth
consistently surpasses both proprietary and open-source LLMs, achieving
significant improvements in step alignment, logical sequencing, and semantic
accuracy. Our approach paves the way for reliable scientific assistants that
bridge knowledge with experimental execution. All data, code, and models will
be released publicly.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the generation of logically ordered and executable protocols, which aligns closely with the user's query on reasoning validation. The 'Sketch-and-Fill' paradigm and structured component-based reward mechanism provide explicit and verifiable steps for ensuring logical correctness, which could be adapted for chain-of-thought reasoning validation in LLMs. The emphasis on semantic fidelity and logical sequencing resonates with the user's interest in metrics for reasoning correctness and verification-based feedback. Additionally, the staged Knowledge-to-Action process offers a framework for refining reasoning and improving logical consistency.

**Key Connections to Your Query:**
- Sketch-and-Fill paradigm for explicit reasoning validation
- Structured reward mechanisms for logical correctness
- Knowledge-to-Action process for refining reasoning

**Potential Value:**

The researcher can leverage the structured reward mechanisms and staged reasoning process to develop automated metrics for logical correctness and faithfulness in LLMs. The paper provides a strong methodological foundation for reasoning validation and refinement.

---

## Paper 160: ProfBench: Multi-Domain Rubrics requiring Professional Knowledge to
  Answer and Judge

**Relevance Score:** 9/10

**Paper ID:** 2510.18941

**Authors:** Zhilin Wang, Jaehun Jung, Ximing Lu, Shizhe Diao, Ellie Evans (and 5 more)

**Institutions:** NVIDIA

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.18941)
- [arXiv](https://arxiv.org/abs/2510.18941)
- [GitHub](https://github.com/NVlabs/ProfBench) (⭐ 27 stars)

**Abstract:**

Evaluating progress in large language models (LLMs) is often constrained by
the challenge of verifying responses, limiting assessments to tasks like
mathematics, programming, and short-form question-answering. However, many
real-world applications require evaluating LLMs in processing professional
documents, synthesizing information, and generating comprehensive reports in
response to user queries. We introduce ProfBench: a set of over 7000
response-criterion pairs as evaluated by human-experts with professional
knowledge across Physics PhD, Chemistry PhD, Finance MBA and Consulting MBA. We
build robust and affordable LLM-Judges to evaluate ProfBench rubrics, by
mitigating self-enhancement bias and reducing the cost of evaluation by 2-3
orders of magnitude, to make it fair and accessible to the broader community.
Our findings reveal that ProfBench poses significant challenges even for
state-of-the-art LLMs, with top-performing models like GPT-5-high achieving
only 65.9\% overall performance. Furthermore, we identify notable performance
disparities between proprietary and open-weight models and provide insights
into the role that extended thinking plays in addressing complex,
professional-domain tasks. Data:
https://huggingface.co/datasets/nvidia/ProfBench and Code:
https://github.com/NVlabs/ProfBench

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces ProfBench, a benchmark for evaluating LLMs on complex professional-domain tasks requiring extended reasoning and verification. The focus on rubrics for judging correctness and the development of LLM-Judges aligns closely with the user's interest in automated metrics for reasoning correctness, faithfulness, and groundedness. The paper also discusses mitigating biases in evaluation, which could inform verification-based feedback mechanisms for self-reflection and refinement in LLMs.

**Key Connections to Your Query:**
- Development of rubrics for reasoning correctness
- Evaluation of extended reasoning in professional contexts
- Mitigation of biases in automated evaluation

**Potential Value:**

The researcher can leverage the methodologies for rubric-based evaluation and insights into reasoning challenges to develop automated metrics and feedback mechanisms for reasoning validation in LLMs.

---

## Paper 161: AlphaOPT: Formulating Optimization Programs with Self-Improving LLM
  Experience Library

**Relevance Score:** 9/10

**Paper ID:** 2510.18428

**Authors:** Minwei Kong, Ao Qu, Xiaotong Guo, Wenbin Ouyang, Chonghe Jiang (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.18428)
- [arXiv](https://arxiv.org/abs/2510.18428)
- [GitHub](https://github.com/Minw913/AlphaOPT) (⭐ 8 stars)

**Abstract:**

Optimization modeling enables critical decisions across industries but
remains difficult to automate: informal language must be mapped to precise
mathematical formulations and executable solver code. Prior LLM approaches
either rely on brittle prompting or costly retraining with limited
generalization. We present AlphaOPT, a self-improving experience library that
enables an LLM to learn from limited demonstrations (even answers alone,
without gold-standard programs) and solver feedback - without annotated
reasoning traces or parameter updates. AlphaOPT operates in a continual
two-phase cycle: (i) a Library Learning phase that reflects on failed attempts,
extracting solver-verified, structured insights as {taxonomy, condition,
explanation, example}; and (ii) a Library Evolution phase that diagnoses
retrieval misalignments and refines the applicability conditions of stored
insights, improving transfer across tasks. This design (1) learns efficiently
from limited demonstrations without curated rationales, (2) expands continually
without costly retraining by updating the library rather than model weights,
and (3) makes knowledge explicit and interpretable for human inspection and
intervention. Experiments show that AlphaOPT steadily improves with more data
(65% to 72% from 100 to 300 training items) and surpasses the strongest
baseline by 7.7% on the out-of-distribution OptiBench dataset when trained only
on answers. Code and data are available at:
https://github.com/Minw913/AlphaOPT.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces AlphaOPT, a framework for self-improvement in optimization modeling using solver feedback and structured insights. The continual learning cycle and explicit knowledge representation align closely with the user's interest in verification-based feedback for self-reflection and refinement. The taxonomy and explanation-based learning approach could be adapted for reasoning correctness metrics and autoformalization of chain-of-thought. Additionally, the focus on making knowledge interpretable for human inspection resonates with the query's emphasis on logical correctness and groundedness.

**Key Connections to Your Query:**
- Verification-based feedback for self-reflection and refinement
- Explicit knowledge representation for logical correctness
- Taxonomy and explanation-based learning for reasoning metrics

**Potential Value:**

The researcher can leverage the self-improvement framework and structured insights to develop automated metrics rubrics for reasoning correctness, faithfulness, and groundedness, as well as methods for detecting invalid steps in reasoning processes.

---

## Paper 162: Emergence of Linear Truth Encodings in Language Models

**Relevance Score:** 9/10

**Paper ID:** 2510.15804

**Authors:** Shauli Ravfogel, Gilad Yehudai, Tal Linzen, Joan Bruna, Alberto Bietti

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.15804)
- [arXiv](https://arxiv.org/abs/2510.15804)

**Abstract:**

Recent probing studies reveal that large language models exhibit linear
subspaces that separate true from false statements, yet the mechanism behind
their emergence is unclear. We introduce a transparent, one-layer transformer
toy model that reproduces such truth subspaces end-to-end and exposes one
concrete route by which they can arise. We study one simple setting in which
truth encoding can emerge: a data distribution where factual statements
co-occur with other factual statements (and vice-versa), encouraging the model
to learn this distinction in order to lower the LM loss on future tokens. We
corroborate this pattern with experiments in pretrained language models.
Finally, in the toy setting we observe a two-phase learning dynamic: networks
first memorize individual factual associations in a few steps, then -- over a
longer horizon -- learn to linearly separate true from false, which in turn
lowers language-modeling loss. Together, these results provide both a
mechanistic demonstration and an empirical motivation for how and why linear
truth representations can emerge in language models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it explores the emergence of linear truth encodings in LLMs, providing insights into how models distinguish true from false statements. The study of truth subspaces and the mechanisms behind their formation directly aligns with the user's interest in logical consistency checks, reasoning correctness, and verification methods. The two-phase learning dynamic described in the paper could inspire approaches for autoformalization of chain-of-thought reasoning and self-reflection mechanisms in LLMs.

**Key Connections to Your Query:**
- Linear truth encodings in LLMs
- Mechanisms for distinguishing true and false statements
- Two-phase learning dynamics

**Potential Value:**

The researcher can leverage the findings to develop methods for verifying reasoning correctness, designing metrics for logical faithfulness, and understanding how truth representations emerge in LLMs.

---

## Paper 163: Multi-Agent Evolve: LLM Self-Improve through Co-evolution

**Relevance Score:** 9/10

**Paper ID:** 2510.23595

**Authors:** Yixing Chen, Yiding Wang, Siqi Zhu, Haofei Yu, Tao Feng (and 3 more)

**Institutions:** University of Illinois at Urbana-Champaign

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.23595)
- [arXiv](https://arxiv.org/abs/2510.23595)
- [GitHub](https://github.com/ulab-uiuc/Multi-agent-evolve) (⭐ 130 stars)

**Abstract:**

Reinforcement Learning (RL) has demonstrated significant potential in
enhancing the reasoning capabilities of large language models (LLMs). However,
the success of RL for LLMs heavily relies on human-curated datasets and
verifiable rewards, which limit their scalability and generality. Recent
Self-Play RL methods, inspired by the success of the paradigm in games and Go,
aim to enhance LLM reasoning capabilities without human-annotated data.
However, their methods primarily depend on a grounded environment for feedback
(e.g., a Python interpreter or a game engine); extending them to general
domains remains challenging. To address these challenges, we propose
Multi-Agent Evolve (MAE), a framework that enables LLMs to self-evolve in
solving diverse tasks, including mathematics, reasoning, and general knowledge
Q&A. The core design of MAE is based on a triplet of interacting agents
(Proposer, Solver, Judge) that are instantiated from a single LLM, and applies
reinforcement learning to optimize their behaviors. The Proposer generates
questions, the Solver attempts solutions, and the Judge evaluates both while
co-evolving. Experiments on Qwen2.5-3B-Instruct demonstrate that MAE achieves
an average improvement of 4.54% on multiple benchmarks. These results highlight
MAE as a scalable, data-efficient method for enhancing the general reasoning
abilities of LLMs with minimal reliance on human-curated supervision.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the enhancement of reasoning capabilities in LLMs through a novel framework, Multi-Agent Evolve (MAE). The triplet agent design (Proposer, Solver, Judge) and the use of reinforcement learning for self-evolution align closely with the query's focus on verification-based feedback, self-reflection, and refinement. The Judge agent's evaluation mechanism could be adapted for logical consistency checks, and the framework's scalability and data efficiency are highly relevant for developing automated metrics for reasoning correctness and detecting errors or invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Triplet agent design for reasoning validation
- Reinforcement learning for self-improvement
- Evaluation mechanism for logical consistency

**Potential Value:**

The researcher can gain insights into scalable methods for reasoning validation and refinement, as well as frameworks for integrating self-reflection and feedback loops into LLMs for improved reasoning capabilities.

---

## Paper 164: PRISM-Bench: A Benchmark of Puzzle-Based Visual Tasks with CoT Error
  Detection

**Relevance Score:** 9/10

**Paper ID:** 2510.23594

**Authors:** Yusu Qian, Cheng Wan, Chao Jia, Yinfei Yang, Qingyu Zhao (and 1 more)

**Institutions:** Apple

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.23594)
- [arXiv](https://arxiv.org/abs/2510.23594)
- [GitHub](https://github.com/JornyWan/PRISM-Bench) (⭐ 2 stars)

**Abstract:**

We introduce PRISM-Bench, a benchmark of puzzle-based visual
challenges designed to evaluate not only whether models can solve problems, but
how their reasoning unfolds. Unlike prior evaluations that measure only
final-answer accuracy, PRISM-Bench introduces a diagnostic task: given a visual
puzzle and a step-by-step chain-of-thought (CoT) containing exactly one error,
models must identify the first incorrect step. This setting enables
fine-grained assessment of logical consistency, error detection, and visual
reasoning. The puzzles in PRISM-Bench require multi-step symbolic, geometric,
and analogical reasoning, resisting shortcuts based on superficial pattern
matching. Evaluations across state-of-the-art MLLMs reveal a persistent gap
between fluent generation and faithful reasoning: models that produce plausible
CoTs often fail to locate simple logical faults. By disentangling answer
generation from reasoning verification, PRISM-Bench offers a sharper lens on
multimodal reasoning competence and underscores the need for diagnostic
evaluation protocols in the development of trustworthy MLLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces PRISM-Bench, a benchmark specifically designed to evaluate reasoning competence in multimodal models through chain-of-thought (CoT) error detection. It directly addresses logical consistency checks, error detection, and reasoning verification, which are central to the user's query. The diagnostic task of identifying the first incorrect step in a reasoning chain aligns closely with the user's focus on metrics for reasoning correctness and verification-based feedback. The paper also highlights the gap between fluent generation and faithful reasoning, providing valuable insights into reasoning evaluation protocols.

**Key Connections to Your Query:**
- Chain-of-thought error detection
- Logical consistency assessment
- Diagnostic evaluation protocols

**Potential Value:**

The researcher can gain critical insights into designing benchmarks for reasoning correctness, methods for error detection in CoT reasoning, and protocols for trustworthy reasoning evaluation in LLMs and autonomous agents.

---

## Paper 165: Once Upon an Input: Reasoning via Per-Instance Program Synthesis

**Relevance Score:** 9/10

**Paper ID:** 2510.22849

**Authors:** Adam Stein, Neelay Velingker, Mayur Naik, Eric Wong

**Institutions:** University of Pennsylvania

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.22849)
- [arXiv](https://arxiv.org/abs/2510.22849)
- [GitHub](https://github.com/adaminsky/pips) (⭐ 3 stars)

**Abstract:**

Large language models (LLMs) excel at zero-shot inference but continue to
struggle with complex, multi-step reasoning. Recent methods that augment LLMs
with intermediate reasoning steps such as Chain of Thought (CoT) and Program of
Thought (PoT) improve performance but often produce undesirable solutions,
especially in algorithmic domains. We introduce Per-Instance Program Synthesis
(PIPS), a method that generates and refines programs at the instance-level
using structural feedback without relying on task-specific guidance or explicit
test cases. To further improve performance, PIPS incorporates a confidence
metric that dynamically chooses between direct inference and program synthesis
on a per-instance basis. Experiments across three frontier LLMs and 30
benchmarks including all tasks of Big Bench Extra Hard (BBEH), visual question
answering tasks, relational reasoning tasks, and mathematical reasoning tasks
show that PIPS improves the absolute harmonic mean accuracy by up to 8.6% and
9.4% compared to PoT and CoT respectively, and reduces undesirable program
generations by 65.1% on the algorithmic tasks compared to PoT with
Gemini-2.0-Flash.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses reasoning validation and refinement in LLMs through per-instance program synthesis. The PIPS method incorporates structural feedback and confidence metrics, which align closely with the user's interest in verification-based feedback, logical consistency checks, and automated metrics for reasoning correctness. The dynamic choice between direct inference and program synthesis provides a novel approach to improving reasoning accuracy and detecting errors or invalid steps in chain-of-thought reasoning. The paper also demonstrates significant improvements in reasoning tasks, making it a valuable resource for understanding and advancing reasoning validation techniques.

**Key Connections to Your Query:**
- Per-instance program synthesis for reasoning refinement
- Structural feedback for error detection
- Confidence metrics for reasoning validation

**Potential Value:**

The researcher can learn how to implement per-instance program synthesis and leverage structural feedback to refine reasoning processes, as well as explore confidence metrics for dynamic reasoning validation.

---

## Paper 166: Tongyi DeepResearch Technical Report

**Relevance Score:** 9/10

**Paper ID:** 2510.24701

**Authors:** Tongyi DeepResearch Team, Baixuan Li, Bo Zhang, Dingchu Zhang, Fei Huang (and 51 more)

**Institutions:** TongyiLab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24701)
- [arXiv](https://arxiv.org/abs/2510.24701)
- [GitHub](https://github.com/Alibaba-NLP/DeepResearch/////) (⭐ 17909 stars)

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

This paper is highly relevant as it directly addresses the development of an agentic large language model designed for scalable reasoning and deep information-seeking tasks. The focus on enabling stable and consistent interactions, along with the use of a scalable data synthesis pipeline, aligns closely with the user's research query on reasoning verification and validation in LLMs. The benchmarks mentioned, such as Humanity's Last Exam and WebWalkerQA, suggest that the model is evaluated on tasks requiring logical correctness and groundedness, which are critical aspects of the user's query.

**Key Connections to Your Query:**
- Agentic LLM for scalable reasoning
- Benchmarks for logical correctness and groundedness

**Potential Value:**

The researcher can gain insights into frameworks for training and evaluating LLMs on reasoning tasks, as well as explore the benchmarks used in this paper for assessing logical correctness, faithfulness, and groundedness.

---

## Paper 167: Repurposing Synthetic Data for Fine-grained Search Agent Supervision

**Relevance Score:** 9/10

**Paper ID:** 2510.24694

**Authors:** Yida Zhao, Kuan Li, Xixi Wu, Liwen Zhang, Dingchu Zhang (and 9 more)

**Institutions:** TongyiLab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24694)
- [arXiv](https://arxiv.org/abs/2510.24694)

**Abstract:**

LLM-based search agents are increasingly trained on entity-centric synthetic
data to solve complex, knowledge-intensive tasks. However, prevailing training
methods like Group Relative Policy Optimization (GRPO) discard this rich entity
information, relying instead on sparse, outcome-based rewards. This critical
limitation renders them unable to distinguish informative "near-miss"
samples-those with substantially correct reasoning but a flawed final
answer-from complete failures, thus discarding valuable learning signals. We
address this by leveraging the very entities discarded during training. Our
empirical analysis reveals a strong positive correlation between the number of
ground-truth entities identified during an agent's reasoning process and final
answer accuracy. Building on this insight, we introduce Entity-aware Group
Relative Policy Optimization (E-GRPO), a novel framework that formulates a
dense entity-aware reward function. E-GRPO assigns partial rewards to incorrect
samples proportional to their entity match rate, enabling the model to
effectively learn from these "near-misses". Experiments on diverse
question-answering (QA) and deep research benchmarks show that E-GRPO
consistently and significantly outperforms the GRPO baseline. Furthermore, our
analysis reveals that E-GRPO not only achieves superior accuracy but also
induces more efficient reasoning policies that require fewer tool calls,
demonstrating a more effective and sample-efficient approach to aligning search
agents.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reasoning validation and refinement in LLM-based search agents. The introduction of Entity-aware Group Relative Policy Optimization (E-GRPO) provides a framework for leveraging partial rewards based on entity match rates, which aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The paper also discusses efficient reasoning policies and sample-efficient learning, which could inform approaches for detecting errors and improving reasoning correctness in chain-of-thought processes.

**Key Connections to Your Query:**
- Dense reward function for reasoning validation and refinement.
- Entity-aware approach aligns with logical correctness and groundedness.
- Insights into efficient reasoning policies and sample-efficient learning.

**Potential Value:**

The researcher could adapt the E-GRPO framework to develop metrics for reasoning correctness and faithfulness, and explore how entity-aware rewards can enhance self-reflection and refinement in reasoning tasks.

---

## Paper 168: Critique-RL: Training Language Models for Critiquing through Two-Stage
  Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2510.24320

**Authors:** Zhiheng Xi, Jixuan Huang, Xin Guo, Boyang Hong, Dingwen Yang (and 13 more)

**Institutions:** Fudan NLP Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24320)
- [arXiv](https://arxiv.org/abs/2510.24320)
- [GitHub](https://github.com/WooooDyy/Critique-RL) (⭐ 5 stars)

**Abstract:**

Training critiquing language models to assess and provide feedback on model
outputs is a promising way to improve LLMs for complex reasoning tasks.
However, existing approaches typically rely on stronger supervisors for
annotating critique data. To address this, we propose Critique-RL, an online RL
approach for developing critiquing language models without stronger
supervision. Our approach operates on a two-player paradigm: the actor
generates a response, the critic provides feedback, and the actor refines the
response accordingly. We first reveal that relying solely on indirect reward
signals from the actor's outputs for RL optimization often leads to
unsatisfactory critics: while their helpfulness (i.e., providing constructive
feedback) improves, the discriminability (i.e., determining whether a response
is high-quality or not) remains poor, resulting in marginal performance gains.
To overcome this, Critique-RL adopts a two-stage optimization strategy. In
stage I, it reinforces the discriminability of the critic with direct
rule-based reward signals; in stage II, it introduces indirect rewards based on
actor refinement to improve the critic's helpfulness, while maintaining its
discriminability via appropriate regularization. Extensive experiments across
various tasks and models show that Critique-RL delivers substantial performance
improvements. For example, it achieves a 9.02% gain on in-domain tasks and a
5.70% gain on out-of-domain tasks for Qwen2.5-7B, highlighting its potential.

### 🎯 Relevance Analysis

**Reasoning:**

Critique-RL is highly relevant as it directly addresses the development of critiquing mechanisms for reasoning tasks in LLMs. The two-stage reinforcement learning approach, which focuses on improving discriminability and helpfulness of critics, aligns with the query's focus on verification-based feedback, self-reflection, and refinement. The paper provides methodological insights into training models to assess reasoning correctness and provide constructive feedback, which is crucial for detecting errors and invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Critiquing mechanisms for reasoning tasks
- Verification-based feedback and refinement
- Improving reasoning correctness through RL optimization

**Potential Value:**

The researcher can leverage the two-stage RL approach to design automated metrics rubrics for logical correctness and faithfulness, and explore how critique-based feedback can enhance reasoning validation in autonomous agents.

---

## Paper 169: ReplicationBench: Can AI Agents Replicate Astrophysics Research Papers?

**Relevance Score:** 9/10

**Paper ID:** 2510.24591

**Authors:** Christine Ye, Sihan Yuan, Suchetha Cooray, Steven Dillmann, Ian L. V. Roque (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24591)
- [arXiv](https://arxiv.org/abs/2510.24591)

**Abstract:**

Frontier AI agents show increasing promise as scientific research assistants,
and may eventually be useful for extended, open-ended research workflows.
However, in order to use agents for novel research, we must first assess the
underlying faithfulness and correctness of their work. To evaluate agents as
research assistants, we introduce ReplicationBench, an evaluation framework
that tests whether agents can replicate entire research papers drawn from the
astrophysics literature. Astrophysics, where research relies heavily on
archival data and computational study while requiring little real-world
experimentation, is a particularly useful testbed for AI agents in scientific
research. We split each paper into tasks which require agents to replicate the
paper's core contributions, including the experimental setup, derivations, data
analysis, and codebase. Each task is co-developed with the original paper
authors and targets a key scientific result, enabling objective evaluation of
both faithfulness (adherence to original methods) and correctness (technical
accuracy of results). ReplicationBench is extremely challenging for current
frontier language models: even the best-performing language models score under
20%. We analyze ReplicationBench trajectories in collaboration with domain
experts and find a rich, diverse set of failure modes for agents in scientific
research. ReplicationBench establishes the first benchmark of paper-scale,
expert-validated astrophysics research tasks, reveals insights about agent
performance generalizable to other domains of data-driven science, and provides
a scalable framework for measuring AI agents' reliability in scientific
research.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the verification and validation of reasoning in AI agents through the ReplicationBench framework. It evaluates agents' ability to replicate scientific research papers, focusing on faithfulness and correctness of reasoning and results. The detailed analysis of failure modes and expert-validated benchmarks aligns closely with the user's query on metrics for reasoning correctness, formal methods, and verification-based feedback. The framework and findings could inspire new approaches for detecting errors and refining reasoning processes in LLMs.

**Key Connections to Your Query:**
- Verification and validation of reasoning in AI agents
- Metrics for reasoning correctness and faithfulness
- Analysis of failure modes in reasoning tasks

**Potential Value:**

The researcher can leverage the ReplicationBench framework to design similar benchmarks for reasoning validation in LLMs and autonomous agents, and study the identified failure modes to improve reasoning processes.

---

## Paper 170: Scaling Latent Reasoning via Looped Language Models

**Relevance Score:** 9/10

**Paper ID:** 2510.25741

**Authors:** Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang, Ziniu Li (and 28 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.25741)
- [arXiv](https://arxiv.org/abs/2510.25741)

**Abstract:**

Modern LLMs are trained to "think" primarily via explicit text generation,
such as chain-of-thought (CoT), which defers reasoning to post-training and
under-leverages pre-training data. We present and open-source Ouro, named after
the recursive Ouroboros, a family of pre-trained Looped Language Models
(LoopLM) that instead build reasoning into the pre-training phase through (i)
iterative computation in latent space, (ii) an entropy-regularized objective
for learned depth allocation, and (iii) scaling to 7.7T tokens. Ouro 1.4B and
2.6B models enjoy superior performance that match the results of up to 12B SOTA
LLMs across a wide range of benchmarks. Through controlled experiments, we show
this advantage stems not from increased knowledge capacity, but from superior
knowledge manipulation capabilities. We also show that LoopLM yields reasoning
traces more aligned with final outputs than explicit CoT. We hope our results
show the potential of LoopLM as a novel scaling direction in the reasoning era.
Our model could be found in: http://ouro-llm.github.io.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs through the introduction of LoopLM, which incorporates iterative computation in latent space and entropy-regularized objectives for reasoning depth allocation. The focus on reasoning traces and alignment with final outputs aligns closely with the query's emphasis on logical consistency checks, verification-based feedback, and metrics for reasoning correctness. Additionally, the controlled experiments and scaling insights provide valuable methodological contributions.

**Key Connections to Your Query:**
- Iterative computation in latent space for reasoning refinement
- Entropy-regularized objectives for reasoning depth allocation
- Alignment of reasoning traces with final outputs

**Potential Value:**

The researcher can gain insights into novel pre-training strategies for reasoning, methods for aligning reasoning traces with outputs, and approaches to scaling reasoning capabilities in LLMs.

---

## Paper 171: ReForm: Reflective Autoformalization with Prospective Bounded Sequence
  Optimization

**Relevance Score:** 9/10

**Paper ID:** 2510.24592

**Authors:** Guoxin Chen, Jing Wu, Xinjie Chen, Wayne Xin Zhao, Ruihua Song (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.24592)
- [arXiv](https://arxiv.org/abs/2510.24592)
- [GitHub](https://github.com/Chen-GX/ReForm) (⭐ 20 stars)

**Abstract:**

Autoformalization, which translates natural language mathematics into
machine-verifiable formal statements, is critical for using formal mathematical
reasoning to solve math problems stated in natural language. While Large
Language Models can generate syntactically correct formal statements, they
often fail to preserve the original problem's semantic intent. This limitation
arises from the LLM approaches' treating autoformalization as a simplistic
translation task which lacks mechanisms for self-reflection and iterative
refinement that human experts naturally employ. To address these issues, we
propose ReForm, a Reflective Autoformalization method that tightly integrates
semantic consistency evaluation into the autoformalization process. This
enables the model to iteratively generate formal statements, assess its
semantic fidelity, and self-correct identified errors through progressive
refinement. To effectively train this reflective model, we introduce
Prospective Bounded Sequence Optimization (PBSO), which employs different
rewards at different sequence positions to ensure that the model develops both
accurate autoformalization and correct semantic validations, preventing
superficial critiques that would undermine the purpose of reflection. Extensive
experiments across four autoformalization benchmarks demonstrate that ReForm
achieves an average improvement of 17.2 percentage points over the strongest
baselines. To further ensure evaluation reliability, we introduce
ConsistencyCheck, a benchmark of 859 expert-annotated items that not only
validates LLMs as judges but also reveals that autoformalization is inherently
difficult: even human experts produce semantic errors in up to 38.5% of cases.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses autoformalization, semantic consistency evaluation, and iterative refinement, which are central to the user's query. The proposed ReForm method integrates self-reflection and progressive refinement into the reasoning process, aligning closely with the query's focus on verification-based feedback and metrics for reasoning correctness. The introduction of Prospective Bounded Sequence Optimization (PBSO) is particularly valuable for ensuring logical consistency and preventing superficial critiques. The semantic fidelity evaluation and self-correction mechanisms provide a robust framework for validating reasoning steps and detecting errors.

**Key Connections to Your Query:**
- Reflective autoformalization for reasoning validation
- Semantic consistency evaluation and iterative refinement
- Training methods for logical correctness and self-reflection

**Potential Value:**

The researcher can directly apply the methods and frameworks from this paper to enhance reasoning validation in LLMs, particularly for autoformalization and self-reflection processes. The PBSO training approach could inspire novel metrics for logical correctness and faithfulness.

---

## Paper 172: FAPO: Flawed-Aware Policy Optimization for Efficient and Reliable
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.22543

**Authors:** Yuyang Ding, Chi Zhang, Juntao Li, Haibin Lin, Xin Liu (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.22543)
- [arXiv](https://arxiv.org/abs/2510.22543)
- [GitHub](https://github.com/volcengine/verl/tree/main/recipe/fapo) (⭐ 18241 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) has emerged as a
promising paradigm for enhancing the reasoning capabilities of large language
models (LLMs). In this context, models explore reasoning trajectories and
exploit rollouts with correct answers as positive signals for policy
optimization. However, these rollouts might involve flawed patterns such as
answer-guessing and jump-in-reasoning. Such flawed-positive rollouts are
rewarded identically to fully correct ones, causing policy models to
internalize these unreliable reasoning patterns. In this work, we first conduct
a systematic study of flawed-positive rollouts in RL and find that they enable
rapid capability gains during the early optimization stage, while constraining
reasoning capability later by reinforcing unreliable patterns. Building on
these insights, we propose Flawed-Aware Policy Optimization (FAPO), which
presents a parameter-free reward penalty for flawed-positive rollouts, enabling
the policy to leverage them as useful shortcuts in the warm-up stage, securing
stable early gains, while gradually shifting optimization toward reliable
reasoning in the later refinement stage. To accurately and comprehensively
detect flawed-positive rollouts, we introduce a generative reward model (GenRM)
with a process-level reward that precisely localizes reasoning errors.
Experiments show that FAPO is effective in broad domains, improving outcome
correctness, process reliability, and training stability without increasing the
token budget.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the user's query by proposing Flawed-Aware Policy Optimization (FAPO), which penalizes flawed reasoning patterns during reinforcement learning. The introduction of a generative reward model (GenRM) for precise localization of reasoning errors aligns closely with the user's interest in detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning. The systematic study of flawed-positive rollouts and their impact on reasoning capability provides valuable insights into refining reasoning processes. The paper also emphasizes metrics for reasoning correctness and process reliability, which are central to the user's query.

**Key Connections to Your Query:**
- Generative reward model (GenRM) for error detection
- Flawed-positive rollouts and their impact on reasoning
- Metrics for reasoning correctness and reliability

**Potential Value:**

The researcher can learn about methods for penalizing flawed reasoning patterns and leveraging reward models for error localization. The insights into flawed-positive rollouts could inform strategies for improving reasoning reliability in LLMs and autonomous agents.

---

## Paper 173: Supervised Reinforcement Learning: From Expert Trajectories to Step-wise
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2510.25992

**Authors:** Yihe Deng, I-Hung Hsu, Jun Yan, Zifeng Wang, Rujun Han (and 5 more)

**Institutions:** Google

**Links:**
- [HuggingFace](https://huggingface.co/papers/2510.25992)
- [arXiv](https://arxiv.org/abs/2510.25992)

**Abstract:**

Large Language Models (LLMs) often struggle with problems that require
multi-step reasoning. For small-scale open-source models, Reinforcement
Learning with Verifiable Rewards (RLVR) fails when correct solutions are rarely
sampled even after many attempts, while Supervised Fine-Tuning (SFT) tends to
overfit long demonstrations through rigid token-by-token imitation. To address
this gap, we propose Supervised Reinforcement Learning (SRL), a framework that
reformulates problem solving as generating a sequence of logical "actions". SRL
trains the model to generate an internal reasoning monologue before committing
to each action. It provides smoother rewards based on the similarity between
the model's actions and expert actions extracted from the SFT dataset in a
step-wise manner. This supervision offers richer learning signals even when all
rollouts are incorrect, while encouraging flexible reasoning guided by expert
demonstrations. As a result, SRL enables small models to learn challenging
problems previously unlearnable by SFT or RLVR. Moreover, initializing training
with SRL before refining with RLVR yields the strongest overall performance.
Beyond reasoning benchmarks, SRL generalizes effectively to agentic software
engineering tasks, establishing it as a robust and versatile training framework
for reasoning-oriented LLMs.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses multi-step reasoning challenges in LLMs and proposes a novel framework, Supervised Reinforcement Learning (SRL), which emphasizes step-wise reasoning and logical action generation. The use of verifiable rewards and expert demonstrations aligns closely with the user's interest in verification-based feedback and metrics for reasoning correctness. Additionally, SRL's ability to generalize to reasoning-oriented tasks makes it a valuable resource for developing robust reasoning frameworks.

**Key Connections to Your Query:**
- Step-wise reasoning framework (SRL)
- Verifiable rewards for reasoning correctness
- Expert-guided learning signals

**Potential Value:**

The researcher can leverage SRL to design frameworks for reasoning validation and refinement, and explore its application in autoformalization and logical consistency checks in chain-of-thought reasoning.

---

## Paper 174: R-4B: Incentivizing General-Purpose Auto-Thinking Capability in MLLMs
  via Bi-Mode Annealing and Reinforce Learning

**Relevance Score:** 9/10

**Paper ID:** 2508.21113

**Authors:** Jie Jiang, Qi Yang, Bolin Ni, Shiming Xiang, Han Hu (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.21113)
- [arXiv](https://arxiv.org/abs/2508.21113)
- [GitHub](https://github.com/yannqi/R-4B) (⭐ 134 stars)

**Abstract:**

Multimodal Large Language Models (MLLMs) equipped with step-by-step thinking
capabilities have demonstrated remarkable performance on complex reasoning
problems. However, this thinking process is redundant for simple problems
solvable without complex reasoning. To address this inefficiency, we propose
R-4B, an auto-thinking MLLM, which can adaptively decide when to think based on
problem complexity. The central idea of R-4B is to empower the model with both
thinking and non-thinking capabilities using bi-mode annealing, and apply
Bi-mode Policy Optimization~(BPO) to improve the model's accuracy in
determining whether to activate the thinking process. Specifically, we first
train the model on a carefully curated dataset spanning various topics, which
contains samples from both thinking and non-thinking modes. Then it undergoes a
second phase of training under an improved GRPO framework, where the policy
model is forced to generate responses from both modes for each input query.
Experimental results show that R-4B achieves state-of-the-art performance
across 25 challenging benchmarks. It outperforms Qwen2.5-VL-7B in most tasks
and achieves performance comparable to larger models such as
Kimi-VL-A3B-Thinking-2506 (16B) on reasoning-intensive benchmarks with lower
computational cost.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning processes in multimodal LLMs, including adaptive thinking capabilities based on problem complexity. The proposed bi-mode annealing and policy optimization methods could be adapted for verification-based feedback mechanisms and refining reasoning processes in LLMs. The focus on reasoning-intensive benchmarks aligns closely with the query's interest in metrics for reasoning correctness and logical consistency.

**Key Connections to Your Query:**
- Adaptive reasoning processes based on complexity
- Bi-mode annealing and policy optimization methods
- Evaluation on reasoning-intensive benchmarks

**Potential Value:**

The researcher can leverage the methods proposed in this paper to develop adaptive reasoning frameworks, verification-based feedback mechanisms, and metrics for assessing logical correctness and faithfulness in reasoning tasks.

---

## Paper 175: Think in Games: Learning to Reason in Games via Reinforcement Learning
  with Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2508.21365

**Authors:** Yi Liao, Yu Gu, Yuan Sui, Zining Zhu, Yifan Lu (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.21365)
- [arXiv](https://arxiv.org/abs/2508.21365)

**Abstract:**

Large language models (LLMs) excel at complex reasoning tasks such as
mathematics and coding, yet they frequently struggle with simple interactive
tasks that young children perform effortlessly. This discrepancy highlights a
critical gap between declarative knowledge (knowing about something) and
procedural knowledge (knowing how to do something). Although traditional
reinforcement learning (RL) agents can acquire procedural knowledge through
environmental interaction, they often operate as black boxes and require
substantial training data. In contrast, LLMs possess extensive world knowledge
and reasoning capabilities, but are unable to effectively convert this static
knowledge into dynamic decision-making in interactive settings. To address this
challenge, we propose Think in Games (TiG), a novel framework that empowers
LLMs to develop procedural understanding through direct interaction with game
environments, while retaining their inherent reasoning and explanatory
abilities. Specifically, TiG reformulates RL-based decision-making as a
language modeling task: LLMs generate language-guided policies, which are
refined iteratively through online reinforcement learning based on
environmental feedback. Our experimental results show that TiG successfully
bridges the gap between declarative and procedural knowledge, achieving
competitive performance with dramatically lower data and computational demands
compared to conventional RL methods. Moreover, TiG provides step-by-step
natural language explanations for its decisions, greatly improving transparency
and interpretability in complex interactive tasks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs and explores procedural understanding through interaction with environments. The proposed TiG framework reformulates decision-making as a language modeling task, which aligns closely with the user's interest in verifying reasoning correctness and detecting errors in chain-of-thought reasoning. Additionally, the iterative refinement through environmental feedback resonates with the concept of verification-based feedback for self-reflection and learning.

**Key Connections to Your Query:**
- Reformulation of decision-making as a language modeling task
- Iterative refinement through environmental feedback
- Bridging declarative and procedural knowledge in reasoning

**Potential Value:**

The researcher can learn how to adapt the TiG framework for reasoning verification in LLMs, leveraging iterative feedback mechanisms to refine reasoning correctness and detect invalid steps in decision-making processes.

---

## Paper 176: Mimicking the Physicist's Eye:A VLM-centric Approach for Physics Formula
  Discovery

**Relevance Score:** 9/10

**Paper ID:** 2508.17380

**Authors:** Jiaqi Liu, Songning Lai, Pengze Li, Di Yu, Wenjie Zhou (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.17380)
- [arXiv](https://arxiv.org/abs/2508.17380)
- [GitHub](https://github.com/Jiaaqiliu/VIPER-R1) (⭐ 8 stars)

**Abstract:**

Automated discovery of physical laws from observational data in the real
world is a grand challenge in AI. Current methods, relying on symbolic
regression or LLMs, are limited to uni-modal data and overlook the rich, visual
phenomenological representations of motion that are indispensable to
physicists. This "sensory deprivation" severely weakens their ability to
interpret the inherent spatio-temporal patterns within dynamic phenomena. To
address this gap, we propose VIPER-R1, a multimodal model that performs Visual
Induction for Physics-based Equation Reasoning to discover fundamental symbolic
formulas. It integrates visual perception, trajectory data, and symbolic
reasoning to emulate the scientific discovery process. The model is trained via
a curriculum of Motion Structure Induction (MSI), using supervised fine-tuning
to interpret kinematic phase portraits and to construct hypotheses guided by a
Causal Chain of Thought (C-CoT), followed by Reward-Guided Symbolic Calibration
(RGSC) to refine the formula structure with reinforcement learning. During
inference, the trained VIPER-R1 acts as an agent: it first posits a
high-confidence symbolic ansatz, then proactively invokes an external symbolic
regression tool to perform Symbolic Residual Realignment (SR^2). This final
step, analogous to a physicist's perturbation analysis, reconciles the
theoretical model with empirical data. To support this research, we introduce
PhysSymbol, a new 5,000-instance multimodal corpus. Experiments show that
VIPER-R1 consistently outperforms state-of-the-art VLM baselines in accuracy
and interpretability, enabling more precise discovery of physical laws. Project
page: https://jiaaqiliu.github.io/VIPER-R1/

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses symbolic reasoning and the discovery of physical laws using multimodal approaches. The integration of visual perception, trajectory data, and symbolic reasoning aligns with neuro-symbolic methods. The use of Causal Chain of Thought (C-CoT) and Reward-Guided Symbolic Calibration (RGSC) provides methodologies for reasoning correctness and refinement. The Symbolic Residual Realignment (SR^2) step demonstrates verification-based feedback mechanisms, which are central to the user's query. Additionally, the introduction of a multimodal corpus (PhysSymbol) could be valuable for benchmarking reasoning metrics.

**Key Connections to Your Query:**
- Symbolic reasoning and formula discovery
- Causal Chain of Thought reasoning framework
- Verification-based feedback mechanisms

**Potential Value:**

The researcher can gain insights into multimodal reasoning frameworks, methods for refining symbolic reasoning, and approaches for integrating verification-based feedback into reasoning systems.

---

## Paper 177: The Landscape of Agentic Reinforcement Learning for LLMs: A Survey

**Relevance Score:** 9/10

**Paper ID:** 2509.02547

**Authors:** Guibin Zhang, Hejia Geng, Xiaohang Yu, Zhenfei Yin, Zaibin Zhang (and 20 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02547)
- [arXiv](https://arxiv.org/abs/2509.02547)
- [GitHub](https://github.com/xhyumiracle/Awesome-AgenticLLM-RL-Papers) (⭐ 1408 stars)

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

This survey is highly relevant as it explores agentic reinforcement learning (Agentic RL), which includes reasoning, self-improvement, and decision-making capabilities in LLMs. The taxonomy of agentic capabilities, including reasoning and self-improvement, aligns closely with the query's focus on verification and validation of reasoning. The discussion of benchmarks, frameworks, and adaptive mechanisms for robust agentic behavior provides valuable methodological insights. Additionally, the paper synthesizes over 500 works, offering a comprehensive overview of the field, which could directly inform the development of metrics for reasoning correctness, groundedness, and logical consistency.

**Key Connections to Your Query:**
- Agentic reasoning and self-improvement
- Benchmarks and frameworks for reasoning validation
- Adaptive mechanisms for robust reasoning

**Potential Value:**

The researcher can leverage the taxonomy, benchmarks, and synthesized insights to design robust metrics and frameworks for detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning.

---

## Paper 178: Implicit Actor Critic Coupling via a Supervised Learning Framework for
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

This paper is highly relevant as it directly addresses reasoning tasks in large language models using Reinforcement Learning with Verifiable Rewards (RLVR). The PACS framework reformulates RLVR into a supervised learning task, offering a stable and efficient approach to reasoning refinement. The focus on verifiable rewards, grounded reasoning, and stable policy optimization aligns closely with the user's query about metrics for reasoning correctness, verification-based feedback, and logical consistency checks. The detailed gradient analysis and benchmarking on mathematical reasoning tasks provide valuable insights into error detection and refinement mechanisms.

**Key Connections to Your Query:**
- Reinforcement Learning with Verifiable Rewards (RLVR)
- Stable and efficient reasoning refinement
- Metrics for reasoning correctness and groundedness

**Potential Value:**

The researcher can gain critical insights into leveraging verifiable rewards for reasoning validation, stable training methodologies, and benchmarking techniques for reasoning correctness. This paper offers a promising framework for detecting errors and refining reasoning processes in LLMs.

---

## Paper 179: DynaGuard: A Dynamic Guardrail Model With User-Defined Policies

**Relevance Score:** 9/10

**Paper ID:** 2509.02563

**Authors:** Monte Hoover, Vatsal Baherwani, Neel Jain, Khalid Saifullah, Joseph Vincent (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.02563)
- [arXiv](https://arxiv.org/abs/2509.02563)
- [GitHub](https://github.com/montehoover/DynaGuard) (⭐ 16 stars)

**Abstract:**

Guardian models are used to supervise and moderate the outputs of user-facing
chatbots, enforcing guardrails and detecting bad behaviors. Standard guardian
models like LlamaGuard detect predefined, static categories of harms. We
propose dynamic guardian models that evaluate text based on user-defined
policies, making them useful for different application domains that are not
addressed by standard guardian models. Our dynamic guardian models can be used
for fast detection of policy violations or with chain-of-thought reasoning that
articulates and justifies the model outputs. Our dynamic guardian models match
static models in detection accuracy for static harm categories while
identifying violations of free-form policies with accuracy comparable to
frontier reasoning models in a fraction of the time.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces dynamic guardian models capable of enforcing user-defined policies and performing chain-of-thought reasoning to justify outputs. The focus on detecting policy violations and articulating reasoning aligns closely with the user's interest in logical consistency checks, verification-based feedback, and metrics for reasoning correctness. The dynamic nature of the guardian models and their ability to adapt to diverse domains provide valuable insights into designing systems that ensure logical faithfulness and detect invalid steps in reasoning processes.

**Key Connections to Your Query:**
- Dynamic policy enforcement for reasoning validation
- Chain-of-thought reasoning for justification of outputs
- Detection of violations and logical inconsistencies

**Potential Value:**

The researcher can learn how dynamic models and user-defined policies can be leveraged to enforce logical correctness and faithfulness, as well as how chain-of-thought reasoning can be autoformalized for validation purposes.

---

## Paper 180: The Gold Medals in an Empty Room: Diagnosing Metalinguistic Reasoning in
  LLMs with Camlang

**Relevance Score:** 9/10

**Paper ID:** 2509.00425

**Authors:** Fenghua Liu, Yulong Chen, Yixuan Liu, Zhujun Jin, Solomon Tsai (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.00425)
- [arXiv](https://arxiv.org/abs/2509.00425)

**Abstract:**

Large Language Models (LLMs) achieve gold-medal performance across many
benchmarks, yet it remains unclear whether such success reflects genuine
reasoning or pattern matching. From a cognitive science perspective, an
informative test is whether models can master an unfamiliar language through
explicit metalinguistic deductive learning, a paradigm where human learners can
reliably internalise grammatical systems through metalinguistic reasoning. We
address this question with Camlang, a novel constructed language that exhibits
naturalistic yet unattested feature combinations. Camlang consists of two
explicit resources, a grammar book and a bilingual dictionary, which mirror
adult second-language learning via explicit grammar rules and lexical lookup,
and enable us to disentangle errors in morpho-syntax, lexical semantics, and
sentence-level reasoning. Human experiments show that these resources are
sufficient for participants to acquire Camlang and successfully solve Camlang
tasks. To operationalise evaluation, we adapt CommonsenseQA into Camlang,
creating Camlang-CSQA-v0, the first task in a broader suite where solving
questions requires applying grammar rules and lexical mappings. Experimental
results show that GPT-5 achieves 98\% EM accuracy in English but only 47\% in
Camlang, far below human performance at 87\%, while other state-of-the-art
reasoning LLMs perform even worse. Human verification further reveals that most
model successes stem from shallow lexical alignment while GPT-5 shows emerging
metalinguistic awareness to a limited extent but not systematic grammatical
mastery as humans. Camlang establishes a cognitively grounded evaluation
paradigm that exposes fundamental gaps between current models and human
metalinguistic competence.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the verification and validation of reasoning in LLMs by diagnosing metalinguistic reasoning capabilities using Camlang, a constructed language. It provides a framework to disentangle errors in morpho-syntax, lexical semantics, and sentence-level reasoning, which aligns closely with the user's query on detecting errors and invalid steps in chain-of-thought reasoning. The experimental setup and evaluation methods could be adapted to test logical consistency, faithfulness, and groundedness in reasoning tasks. Furthermore, the paper highlights the limitations of current LLMs in reasoning tasks, offering valuable insights for refining reasoning metrics and feedback mechanisms.

**Key Connections to Your Query:**
- Framework for diagnosing reasoning errors
- Evaluation methods for logical consistency and groundedness
- Insights into limitations of LLM reasoning capabilities

**Potential Value:**

The researcher can adapt the Camlang framework to test neuro-symbolic approaches, formal methods, and reasoning correctness metrics. The paper's insights into reasoning errors and limitations can inform the development of verification-based feedback mechanisms and automated rubrics for logical correctness and faithfulness.

---

## Paper 181: Open Data Synthesis For Deep Research

**Relevance Score:** 9/10

**Paper ID:** 2509.00375

**Authors:** Ziyi Xia, Kun Luo, Hongjin Qian, Zheng Liu

**Institutions:** Beijing Academy of Artificial Intelligence

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.00375)
- [arXiv](https://arxiv.org/abs/2509.00375)
- [GitHub](https://github.com/VectorSpaceLab/Infomatica) (⭐ 191 stars)

**Abstract:**

Large language models (LLMs) are increasingly expected to go beyond simple
factual queries toward Deep Research-tasks that require decomposing questions
into sub-problems, coordinating multi-step reasoning, and synthesizing evidence
from diverse sources. We formalize Deep Research tasks with verifiable answers
as Hierarchical Constraint Satisfaction Problems (HCSPs), which are
fundamentally different from single-constraint, multi-hop, or flat CSP
formulations. However, existing benchmarks (e.g., Natural Questions, HotpotQA)
fail to capture this complexity, while recent synthetic datasets often
introduce shortcut reasoning, knowledge leakage, or lack sufficient structural
depth. To address this gap, we introduce InfoSeek, a scalable framework for
synthesizing complex Deep Research tasks. InfoSeek uses a dual-agent system to
recursively build a Research Tree from large-scale webpages, blurring
intermediate nodes into valid sub-problems, and converting these trees into
natural language questions that require traversing the full hierarchy. It also
enables rapid scaling, yielding over 50K training examples, a curated test set,
and reasoning trajectories generated via reject sampling. Experiments show that
models trained on InfoSeek consistently outperform strong baselines. On a
challenging benchmark BrowseComp-Plus, 3B LLMs optimized with InfoSeek surpass
much larger 32B models and lightweight commercial APIs (e.g., Gemini2.5-Flash),
while achieving performance comparable to stronger APIs (e.g., Gemini2.5-Pro).
By preserving meta-information such as intermediate steps and retrieval labels,
InfoSeek further supports advanced optimization strategies, including compound
reward design and trajectory-level exploration. We provide our codes and
datasets in https://github.com/VectorSpaceLab/InfoSeek{this repository}.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses multi-step reasoning, decomposition of complex tasks, and synthesis of evidence, which align closely with the user's query. The formalization of Deep Research tasks as Hierarchical Constraint Satisfaction Problems (HCSPs) offers a structured framework that could be adapted for reasoning validation in LLMs. The InfoSeek framework, which generates reasoning trajectories and hierarchical research trees, provides practical methods for evaluating logical consistency and correctness in reasoning processes. Additionally, the reject sampling technique for generating reasoning trajectories could be useful for detecting errors or invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Hierarchical Constraint Satisfaction Problems (HCSPs)
- Reasoning trajectory generation
- Reject sampling for error detection

**Potential Value:**

Provides critical insights and methods for reasoning validation, including structured frameworks and practical techniques for analyzing reasoning correctness and consistency.

---

## Paper 182: SATQuest: A Verifier for Logical Reasoning Evaluation and Reinforcement
  Fine-Tuning of LLMs

**Relevance Score:** 9/10

**Paper ID:** 2509.00930

**Authors:** Yanxiao Zhao, Yaqian Li, Zihao Bo, Rinyoichi Takezoe, Haojia Hui (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.00930)
- [arXiv](https://arxiv.org/abs/2509.00930)
- [GitHub](https://github.com/sdpkjc/SATQuest) (⭐ 5 stars)

**Abstract:**

Recent advances in Large Language Models (LLMs) have demonstrated remarkable
general reasoning capabilities. However, systematically evaluating and
enhancing these reasoning capabilities is challenging due to the lack of
controllable and scalable tools for fine-grained analysis. Existing benchmarks
and datasets often lack the necessary variable control for multi-dimensional,
systematic analysis and training, or have narrow problem types and formats. To
address these limitations, we introduce SATQuest, a systematic verifier
designed to evaluate and enhance logical reasoning in LLMs by generating
diverse, Satisfiability-based logical reasoning problems directly from
Conjunctive Normal Form (CNF) instances. SATQuest structures these problems
along three orthogonal dimensions: instance scale, problem type, and question
format, employing randomized, SAT-based problem generation and objective answer
verification via PySAT. This design mitigates memorization issues, allows for
nuanced insights into reasoning performance, and enables effective
reinforcement fine-tuning. Our extensive evaluation of various LLMs using
SATQuest identified significant limitations in their logical reasoning,
particularly in generalizing beyond familiar mathematical formats. Furthermore,
we show that reinforcement fine-tuning with SATQuest rewards substantially
improves targeted task performance and generalizes to more complex instances,
while highlighting remaining challenges in cross-format adaptation. Through
these demonstrations, we showcase SATQuest's potential as a foundational tool
and a valuable starting point for advancing LLM logical reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the query by introducing SATQuest, a verifier for logical reasoning evaluation and reinforcement fine-tuning of LLMs. It employs satisfiability-based logical reasoning problems and uses formal methods (via PySAT) for objective answer verification. The paper also discusses reinforcement fine-tuning to improve reasoning performance, which aligns closely with the user's interest in verification-based feedback and metrics for reasoning correctness, logical consistency, and groundedness.

**Key Connections to Your Query:**
- Logical reasoning evaluation in LLMs
- Use of formal methods (PySAT)
- Reinforcement fine-tuning for reasoning improvement

**Potential Value:**

The researcher can directly use the SATQuest framework for evaluating and improving reasoning in LLMs. The paper provides methodological insights into systematic reasoning evaluation, generation of diverse logical problems, and reinforcement fine-tuning strategies.

---

## Paper 183: Why Language Models Hallucinate

**Relevance Score:** 9/10

**Paper ID:** 2509.04664

**Authors:** Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala, Edwin Zhang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.04664)
- [arXiv](https://arxiv.org/abs/2509.04664)

**Abstract:**

Like students facing hard exam questions, large language models sometimes
guess when uncertain, producing plausible yet incorrect statements instead of
admitting uncertainty. Such "hallucinations" persist even in state-of-the-art
systems and undermine trust. We argue that language models hallucinate because
the training and evaluation procedures reward guessing over acknowledging
uncertainty, and we analyze the statistical causes of hallucinations in the
modern training pipeline. Hallucinations need not be mysterious -- they
originate simply as errors in binary classification. If incorrect statements
cannot be distinguished from facts, then hallucinations in pretrained language
models will arise through natural statistical pressures. We then argue that
hallucinations persist due to the way most evaluations are graded -- language
models are optimized to be good test-takers, and guessing when uncertain
improves test performance. This "epidemic" of penalizing uncertain responses
can only be addressed through a socio-technical mitigation: modifying the
scoring of existing benchmarks that are misaligned but dominate leaderboards,
rather than introducing additional hallucination evaluations. This change may
steer the field toward more trustworthy AI systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the phenomenon of hallucinations in LLMs, analyzing their statistical causes and proposing socio-technical mitigation strategies. It is highly relevant to the user's query as it provides a deep exploration of why LLMs produce invalid or incorrect reasoning steps and suggests changes to evaluation and training procedures to improve trustworthiness. The paper's focus on modifying scoring mechanisms aligns with the user's interest in verification-based feedback and metrics for reasoning correctness, faithfulness, and groundedness.

**Key Connections to Your Query:**
- Analysis of hallucinations and their statistical causes
- Proposals for modifying evaluation and training procedures
- Alignment with metrics for reasoning correctness and trustworthiness

**Potential Value:**

The researcher can gain critical insights into the causes of hallucinations, strategies for mitigating them, and how evaluation protocols can be adapted to improve logical correctness and groundedness in LLM reasoning.

---

## Paper 184: Bootstrapping Task Spaces for Self-Improvement

**Relevance Score:** 9/10

**Paper ID:** 2509.04575

**Authors:** Minqi Jiang, Andrei Lupu, Yoram Bachrach

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.04575)
- [arXiv](https://arxiv.org/abs/2509.04575)

**Abstract:**

Progress in many task domains emerges from repeated revisions to previous
solution attempts. Training agents that can reliably self-improve over such
sequences at inference-time is a natural target for reinforcement learning
(RL), yet the naive approach assumes a fixed maximum iteration depth, which can
be both costly and arbitrary. We present Exploratory Iteration (ExIt), a family
of autocurriculum RL methods that directly exploits the recurrent structure of
self-improvement tasks to train LLMs to perform multi-step self-improvement at
inference-time while only training on the most informative single-step
iterations. ExIt grows a task space by selectively sampling the most
informative intermediate, partial histories encountered during an episode for
continued iteration, treating these starting points as new self-iteration task
instances to train a self-improvement policy. ExIt can further pair with
explicit exploration mechanisms to sustain greater task diversity. Across
several domains, encompassing competition math, multi-turn tool-use, and
machine learning engineering, we demonstrate that ExIt strategies, starting
from either a single or many task instances, can produce policies exhibiting
strong inference-time self-improvement on held-out task instances, and the
ability to iterate towards higher performance over a step budget extending
beyond the average iteration depth encountered during training.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses self-improvement in LLMs through iterative reasoning and task refinement. The Exploratory Iteration (ExIt) framework focuses on training LLMs to perform multi-step self-improvement at inference time, which aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The paper also discusses strategies for selecting informative intermediate steps, which could be adapted for logical consistency checks and error detection in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Self-improvement in LLMs through iterative reasoning
- Selection of informative intermediate steps for refinement
- Potential adaptation for logical consistency checks

**Potential Value:**

The researcher can gain critical insights into methods for iterative reasoning, task refinement, and self-improvement, which are directly applicable to the query domain.

---

## Paper 185: Reverse-Engineered Reasoning for Open-Ended Generation

**Relevance Score:** 9/10

**Paper ID:** 2509.06160

**Authors:** Haozhe Wang, Haoran Que, Qixin Xu, Minghao Liu, Wangchunshu Zhou (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06160)
- [arXiv](https://arxiv.org/abs/2509.06160)
- [GitHub](https://github.com/multimodal-art-projection/REER_DeepWriter) (⭐ 87 stars)

**Abstract:**

While the ``deep reasoning'' paradigm has spurred significant advances in
verifiable domains like mathematics, its application to open-ended, creative
generation remains a critical challenge. The two dominant methods for
instilling reasoning -- reinforcement learning (RL) and instruction
distillation -- falter in this area; RL struggles with the absence of clear
reward signals and high-quality reward models, while distillation is
prohibitively expensive and capped by the teacher model's capabilities. To
overcome these limitations, we introduce REverse-Engineered Reasoning (REER), a
new paradigm that fundamentally shifts the approach. Instead of building a
reasoning process ``forwards'' through trial-and-error or imitation, REER works
``backwards'' from known-good solutions to computationally discover the latent,
step-by-step deep reasoning process that could have produced them. Using this
scalable, gradient-free approach, we curate and open-source DeepWriting-20K, a
large-scale dataset of 20,000 deep reasoning trajectories for open-ended tasks.
Our model, DeepWriter-8B, trained on this data, not only surpasses strong
open-source baselines but also achieves performance competitive with, and at
times superior to, leading proprietary models like GPT-4o and Claude 3.5.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs through the REverse-Engineered Reasoning (REER) paradigm, which computationally discovers latent reasoning processes by working backward from known-good solutions. This approach aligns closely with the user's query on verification-based feedback and autoformalization of reasoning processes. The creation of a dataset (DeepWriting-20K) and the training of DeepWriter-8B provide valuable insights into scalable reasoning verification and refinement. The methods described could be adapted for detecting errors, hallucinations, or invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Reverse-engineered reasoning
- Verification-based feedback
- Dataset creation for reasoning trajectories

**Potential Value:**

The researcher can leverage the REER paradigm and dataset creation techniques to develop automated metrics for reasoning correctness and explore backward reasoning approaches for validation and refinement in LLMs.

---

## Paper 186: Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM
  Step-Provers

**Relevance Score:** 9/10

**Paper ID:** 2509.06493

**Authors:** Ran Xin, Zeyu Zheng, Yanchen Nie, Kun Yuan, Xia Xiao

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06493)
- [arXiv](https://arxiv.org/abs/2509.06493)

**Abstract:**

The integration of Large Language Models (LLMs) into automated theorem
proving has shown immense promise, yet is fundamentally constrained by
challenges in scaling up both training-time reinforcement learning (RL) and
inference-time compute. This paper introduces BFS-Prover-V2, a system
designed to address this dual scaling problem. We present two primary
innovations. The first is a novel multi-turn off-policy RL framework for
continually improving the performance of LLM step-prover at training time. This
framework, inspired by the principles of AlphaZero, utilizes a multi-stage
expert iteration pipeline featuring adaptive tactic-level data filtering and
periodic retraining to surmount the performance plateaus that typically curtail
long-term RL in LLM-based agents. The second innovation is a planner-enhanced
multi-agent search architecture that scales reasoning capabilities at inference
time. This architecture employs a general reasoning model as a high-level
planner to iteratively decompose complex theorems into a sequence of simpler
subgoals. This hierarchical approach substantially reduces the search space,
enabling a team of parallel prover agents to collaborate efficiently by
leveraging a shared proof cache. We demonstrate that this dual approach to
scaling yields state-of-the-art results on established formal mathematics
benchmarks. BFS-Prover-V2 achieves 95.08\% and 41.4\% on the MiniF2F
and ProofNet test sets respectively. While demonstrated in the domain of formal
mathematics, the RL and inference techniques presented in this work are of
broader interest and may be applied to other domains requiring long-horizon
multi-turn reasoning and complex search.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the integration of LLMs into automated theorem proving, a key aspect of the user's query. The multi-turn off-policy RL framework and planner-enhanced multi-agent search architecture provide innovative methods for scaling reasoning capabilities, which align with the query's focus on formal methods, logical consistency checks, and theorem proving. The hierarchical approach to decomposing complex theorems into simpler subgoals is particularly valuable for verifying reasoning steps and detecting errors. Additionally, the paper's emphasis on reinforcement learning and collaborative agents offers insights into verification-based feedback for refinement and learning.

**Key Connections to Your Query:**
- Automated theorem proving with LLMs
- Multi-agent reasoning architectures
- Hierarchical decomposition for error detection

**Potential Value:**

The researcher can gain critical insights into scaling reasoning processes, leveraging RL for reasoning refinement, and employing multi-agent systems for collaborative theorem proving.

---

## Paper 187: R^textbf{2AI}: Towards Resistant and Resilient AI in an
  Evolving World

**Relevance Score:** 9/10

**Paper ID:** 2509.06786

**Authors:** Youbang Sun, Xiang Wang, Jie Fu, Chaochao Lu, Bowen Zhou

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06786)
- [arXiv](https://arxiv.org/abs/2509.06786)

**Abstract:**

In this position paper, we address the persistent gap between rapidly growing
AI capabilities and lagging safety progress. Existing paradigms divide into
``Make AI Safe'', which applies post-hoc alignment and guardrails but remains
brittle and reactive, and ``Make Safe AI'', which emphasizes intrinsic safety
but struggles to address unforeseen risks in open-ended environments. We
therefore propose safe-by-coevolution as a new formulation of the
``Make Safe AI'' paradigm, inspired by biological immunity, in which safety
becomes a dynamic, adversarial, and ongoing learning process. To operationalize
this vision, we introduce R^2AI -- Resistant and Resilient
AI -- as a practical framework that unites resistance against known threats
with resilience to unforeseen risks. R^2AI integrates fast
and slow safe models, adversarial simulation and verification through a
safety wind tunnel, and continual feedback loops that guide safety and
capability to coevolve. We argue that this framework offers a scalable and
proactive path to maintain continual safety in dynamic environments, addressing
both near-term vulnerabilities and long-term existential risks as AI advances
toward AGI and ASI.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces the R^2AI framework for resistant and resilient AI, emphasizing dynamic adversarial learning and continual feedback loops for safety and capability coevolution. The proposed safety wind tunnel for adversarial simulation and verification aligns closely with the query's focus on formal methods, verification-based feedback, and detecting errors in reasoning. The framework's emphasis on intrinsic safety and resilience to unforeseen risks provides critical insights into designing robust reasoning validation mechanisms for LLMs and autonomous agents.

**Key Connections to Your Query:**
- Adversarial simulation and verification
- Continual feedback loops for safety refinement
- Dynamic coevolution of safety and capability

**Potential Value:**

The researcher can leverage the R^2AI framework to explore adversarial simulation and verification methods, as well as continual feedback mechanisms, for improving reasoning correctness and robustness in dynamic environments.

---

## Paper 188: Saturation-Driven Dataset Generation for LLM Mathematical Reasoning in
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

This paper is highly relevant to the query as it directly addresses the verification and validation of reasoning in LLMs using formal methods. The framework described in the paper leverages automated theorem proving (E-prover) and the TPTP axiom library to generate logically sound datasets for mathematical reasoning tasks. The focus on symbolic reasoning, entailment verification, premise selection, and proof reconstruction aligns closely with the user's interest in neuro-symbolic approaches, formal methods, and logical consistency checks. Additionally, the paper highlights weaknesses in LLMs' structural reasoning capabilities, which is critical for understanding reasoning correctness and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Use of automated theorem proving for dataset generation
- Focus on logical consistency and structural reasoning
- Diagnostic tools for reasoning correctness

**Potential Value:**

The researcher can gain insights into scalable methods for generating logically sound datasets, techniques for evaluating reasoning correctness, and approaches for identifying weaknesses in LLM reasoning capabilities.

---

## Paper 189: Emergent Hierarchical Reasoning in LLMs through Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.03646

**Authors:** Haozhe Wang, Qixin Xu, Che Liu, Junhong Wu, Fangzhen Lin (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.03646)
- [arXiv](https://arxiv.org/abs/2509.03646)
- [GitHub](https://github.com/TIGER-AI-Lab/Hierarchical-Reasoner) (⭐ 55 stars)

**Abstract:**

Reinforcement Learning (RL) has proven highly effective at enhancing the
complex reasoning abilities of Large Language Models (LLMs), yet underlying
mechanisms driving this success remain largely opaque. Our analysis reveals
that puzzling phenomena like ``aha moments", ``length-scaling'' and entropy
dynamics are not disparate occurrences but hallmarks of an emergent reasoning
hierarchy, akin to the separation of high-level strategic planning from
low-level procedural execution in human cognition. We uncover a compelling
two-phase dynamic: initially, a model is constrained by procedural correctness
and must improve its low-level skills. The learning bottleneck then decisively
shifts, with performance gains being driven by the exploration and mastery of
high-level strategic planning. This insight exposes a core inefficiency in
prevailing RL algorithms like GRPO, which apply optimization pressure
agnostically and dilute the learning signal across all tokens. To address this,
we propose HIerarchy-Aware Credit Assignment (HICRA), an algorithm that
concentrates optimization efforts on high-impact planning tokens. HICRA
significantly outperforms strong baselines, demonstrating that focusing on this
strategic bottleneck is key to unlocking advanced reasoning. Furthermore, we
validate semantic entropy as a superior compass for measuring strategic
exploration over misleading metrics such as token-level entropy.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs, focusing on emergent hierarchical reasoning through reinforcement learning (RL). The proposed HIerarchy-Aware Credit Assignment (HICRA) algorithm, which concentrates optimization efforts on high-impact planning tokens, aligns closely with the query's focus on verification-based feedback for refinement and learning. Additionally, the insights into semantic entropy as a metric for strategic exploration could be valuable for developing automated metrics rubrics for logical correctness and groundedness. The paper provides both conceptual insights and methodological tools that could be adapted for reasoning validation and error detection.

**Key Connections to Your Query:**
- Emergent hierarchical reasoning
- Optimization for high-impact planning tokens
- Semantic entropy as a metric

**Potential Value:**

The researcher can leverage the HICRA algorithm and semantic entropy metric to develop methods for reasoning validation, error detection, and refinement in LLMs and autonomous agents.

---

## Paper 190: Staying in the Sweet Spot: Responsive Reasoning Evolution via
  Capability-Adaptive Hint Scaffolding

**Relevance Score:** 9/10

**Paper ID:** 2509.06923

**Authors:** Ziheng Li, Zexu Sun, Jinman Zhao, Erxue Min, Yongcheng Zeng (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06923)
- [arXiv](https://arxiv.org/abs/2509.06923)
- [GitHub](https://github.com/ChillingDream/seele) (⭐ 8 stars)

**Abstract:**

Reinforcement learning with verifiable rewards (RLVR) has achieved remarkable
success in enhancing the reasoning capabilities of large language models
(LLMs). However, existing RLVR methods often suffer from exploration
inefficiency due to mismatches between the training data's difficulty and the
model's capability. LLMs fail to discover viable reasoning paths when problems
are overly difficult, while learning little new capability when problems are
too simple. In this work, we formalize the impact of problem difficulty by
quantifying the relationship between loss descent speed and rollout accuracy.
Building on this analysis, we propose SEELE, a novel supervision-aided RLVR
framework that dynamically adjusts problem difficulty to stay within the
high-efficiency region. SEELE augments each training sample by appending a hint
(part of a full solution) after the original problem. Unlike previous
hint-based approaches, SEELE deliberately and adaptively adjusts the hint
length for each problem to achieve an optimal difficulty. To determine the
optimal hint length, SEELE employs a multi-round rollout sampling strategy. In
each round, it fits an item response theory model to the accuracy-hint pairs
collected in preceding rounds to predict the required hint length for the next
round. This instance-level, real-time difficulty adjustment aligns problem
difficulty with the evolving model capability, thereby improving exploration
efficiency. Experimental results show that SEELE outperforms Group Relative
Policy Optimization (GRPO) and Supervised Fine-tuning (SFT) by +11.8 and +10.5
points, respectively, and surpasses the best previous supervision-aided
approach by +3.6 points on average across six math reasoning benchmarks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses reasoning evolution in LLMs through reinforcement learning with verifiable rewards (RLVR). The SEELE framework's capability-adaptive hint scaffolding aligns with the user's interest in verification-based feedback for self-reflection and refinement. The dynamic adjustment of problem difficulty based on model capability is a novel approach that could be adapted to ensure logical consistency and correctness in reasoning processes. Additionally, the use of item response theory to optimize hint lengths provides a methodological innovation that could be leveraged for error detection and reasoning validation in chain-of-thought processes.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards for reasoning improvement
- Dynamic adjustment of problem difficulty based on model capability
- Use of item response theory for optimizing reasoning scaffolding

**Potential Value:**

The researcher can learn how adaptive scaffolding and real-time difficulty adjustment can enhance reasoning efficiency and correctness in LLMs. The paper offers valuable insights into designing frameworks for reasoning validation and refinement.

---

## Paper 191: A Survey of Reinforcement Learning for Large Reasoning Models

**Relevance Score:** 9/10

**Paper ID:** 2509.08827

**Authors:** Kaiyan Zhang, Yuxin Zuo, Bingxiang He, Youbang Sun, Runze Liu (and 34 more)

**Institutions:** TsinghuaC3I

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.08827)
- [arXiv](https://arxiv.org/abs/2509.08827)
- [GitHub](https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs) (⭐ 2240 stars)

**Abstract:**

In this paper, we survey recent advances in Reinforcement Learning (RL) for
reasoning with Large Language Models (LLMs). RL has achieved remarkable success
in advancing the frontier of LLM capabilities, particularly in addressing
complex logical tasks such as mathematics and coding. As a result, RL has
emerged as a foundational methodology for transforming LLMs into LRMs. With the
rapid progress of the field, further scaling of RL for LRMs now faces
foundational challenges not only in computational resources but also in
algorithm design, training data, and infrastructure. To this end, it is timely
to revisit the development of this domain, reassess its trajectory, and explore
strategies to enhance the scalability of RL toward Artificial SuperIntelligence
(ASI). In particular, we examine research applying RL to LLMs and LRMs for
reasoning abilities, especially since the release of DeepSeek-R1, including
foundational components, core problems, training resources, and downstream
applications, to identify future opportunities and directions for this rapidly
evolving area. We hope this review will promote future research on RL for
broader reasoning models. Github:
https://github.com/TsinghuaC3I/Awesome-RL-for-LRMs

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it surveys the application of reinforcement learning (RL) to enhance reasoning capabilities in LLMs, which directly aligns with the user's query. RL is a promising approach for refining reasoning correctness, logical consistency, and faithfulness in autonomous agents. The paper discusses foundational components, challenges, and future directions for scaling RL in reasoning tasks, which could inspire strategies for verification-based feedback and self-reflection mechanisms. The focus on RL for logical tasks such as mathematics and coding provides methodological insights that could be adapted for validating reasoning in other domains.

**Key Connections to Your Query:**
- Reinforcement learning for reasoning enhancement
- Scalability challenges and solutions for RL in reasoning tasks
- Applications of RL to logical tasks like mathematics and coding

**Potential Value:**

The researcher can explore RL as a framework for improving reasoning correctness, learn about challenges in scaling RL for reasoning, and adapt techniques for verification-based feedback and refinement.

---

## Paper 192: AgentGym-RL: Training LLM Agents for Long-Horizon Decision Making
  through Multi-Turn Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.08755

**Authors:** Zhiheng Xi, Jixuan Huang, Chenyang Liao, Baodai Huang, Honglin Guo (and 18 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.08755)
- [arXiv](https://arxiv.org/abs/2509.08755)
- [GitHub](https://github.com/WooooDyy/AgentGym-RL) (⭐ 549 stars)

**Abstract:**

Developing autonomous LLM agents capable of making a series of intelligent
decisions to solve complex, real-world tasks is a fast-evolving frontier. Like
human cognitive development, agents are expected to acquire knowledge and
skills through exploration and interaction with the environment. Despite
advances, the community still lacks a unified, interactive reinforcement
learning (RL) framework that can effectively train such agents from scratch --
without relying on supervised fine-tuning (SFT) -- across diverse and realistic
environments. To bridge this gap, we introduce AgentGym-RL, a new framework to
train LLM agents for multi-turn interactive decision-making through RL. The
framework features a modular and decoupled architecture, ensuring high
flexibility and extensibility. It encompasses a wide variety of real-world
scenarios, and supports mainstream RL algorithms. Furthermore, we propose
ScalingInter-RL, a training approach designed for exploration-exploitation
balance and stable RL optimization. In early stages, it emphasizes exploitation
by restricting the number of interactions, and gradually shifts towards
exploration with larger horizons to encourage diverse problem-solving
strategies. In this way, the agent develops more diverse behaviors and is less
prone to collapse under long horizons. We perform extensive experiments to
validate the stability and effectiveness of both the AgentGym-RL framework and
the ScalingInter-RL approach. Our agents match or surpass commercial models on
27 tasks across diverse environments. We offer key insights and will
open-source the complete AgentGym-RL framework -- including code and datasets
-- to empower the research community in developing the next generation of
intelligent agents.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses training LLM agents for long-horizon decision-making using reinforcement learning. The modular architecture and exploration-exploitation balance training approach could be adapted for reasoning validation and refinement in autonomous agents. Additionally, the emphasis on diverse problem-solving strategies aligns with the user's interest in verification-based feedback and self-reflection mechanisms.

**Key Connections to Your Query:**
- Training LLM agents for decision-making
- Exploration-exploitation balance for refinement
- Modular architecture for extensibility

**Potential Value:**

The researcher can leverage the framework and training approach to develop methods for reasoning validation, self-reflection, and refinement in LLMs and autonomous agents.

---

## Paper 193: The Majority is not always right: RL training for solution aggregation

**Relevance Score:** 9/10

**Paper ID:** 2509.06870

**Authors:** Wenting Zhao, Pranjal Aggarwal, Swarnadeep Saha, Asli Celikyilmaz, Jason Weston (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06870)
- [arXiv](https://arxiv.org/abs/2509.06870)

**Abstract:**

Scaling up test-time compute, by generating multiple independent solutions
and selecting or aggregating among them, has become a central paradigm for
improving large language models (LLMs) on challenging reasoning tasks. While
most prior work relies on simple majority voting or reward model ranking to
aggregate solutions, these approaches may only yield limited benefits. In this
work, we propose to learn aggregation as an explicit reasoning skill: given a
set of candidate solutions, we train an aggregator model to review, reconcile,
and synthesize a final, correct answer using reinforcement learning from
verifiable rewards. A key ingredient is careful balancing of easy and hard
training examples, allowing the model to learn both to recover
minority-but-correct answers as well as easy majority-correct answers.
Empirically, we find our method, AggLM, outperforms both strong rule-based and
reward-model baselines, across multiple benchmarks. Furthermore, it generalizes
effectively to solutions from differing models, including stronger ones than
contained in the training data, all while requiring substantially fewer tokens
than majority voting with larger numbers of solutions.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it proposes a method for aggregating solutions generated by LLMs using reinforcement learning from verifiable rewards. The idea of training an aggregator model to reconcile and synthesize correct answers directly aligns with the query's focus on verification-based feedback for self-reflection and refinement. The paper also emphasizes balancing easy and hard examples during training, which could inform strategies for ensuring logical correctness and groundedness in reasoning tasks. Furthermore, the ability to generalize across solutions from different models highlights the potential for robust reasoning validation methods.

**Key Connections to Your Query:**
- Reinforcement learning for solution aggregation and reasoning validation
- Training models to reconcile and synthesize correct answers
- Balancing easy and hard examples for reasoning correctness

**Potential Value:**

The researcher can learn how to use solution aggregation as a reasoning skill and leverage reinforcement learning to improve reasoning accuracy and robustness in LLMs. This paper also provides insights into generalization across models and benchmarks.

---

## Paper 194: Statistical Methods in Generative AI

**Relevance Score:** 9/10

**Paper ID:** 2509.07054

**Authors:** Edgar Dobriban

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.07054)
- [arXiv](https://arxiv.org/abs/2509.07054)

**Abstract:**

Generative Artificial Intelligence is emerging as an important technology,
promising to be transformative in many areas. At the same time, generative AI
techniques are based on sampling from probabilistic models, and by default,
they come with no guarantees about correctness, safety, fairness, or other
properties. Statistical methods offer a promising potential approach to improve
the reliability of generative AI techniques. In addition, statistical methods
are also promising for improving the quality and efficiency of AI evaluation,
as well as for designing interventions and experiments in AI.
  In this paper, we review some of the existing work on these topics,
explaining both the general statistical techniques used, as well as their
applications to generative AI. We also discuss limitations and potential future
directions.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it discusses statistical methods for improving the reliability of generative AI techniques, including correctness, safety, and fairness. These methods could be directly applied to reasoning validation in LLMs and autonomous agents. The paper also explores statistical approaches for AI evaluation, which aligns with the user's interest in metrics for reasoning correctness, logical consistency, and groundedness. Furthermore, the discussion on designing interventions and experiments in AI could inspire new frameworks for verification-based feedback and self-reflection.

**Key Connections to Your Query:**
- Statistical methods for reliability
- AI evaluation metrics
- Designing interventions and experiments

**Potential Value:**

The researcher can gain valuable insights into statistical techniques for reasoning validation, as well as frameworks for automated metrics rubrics and verification-based feedback for refinement and learning.

---

## Paper 195: Harnessing Uncertainty: Entropy-Modulated Policy Gradients for
  Long-Horizon LLM Agents

**Relevance Score:** 9/10

**Paper ID:** 2509.09265

**Authors:** Jiawei Wang, Jiacai Liu, Yuqian Fu, Yingru Li, Xintao Wang (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.09265)
- [arXiv](https://arxiv.org/abs/2509.09265)

**Abstract:**

In long-horizon tasks, recent agents based on Large Language Models (LLMs)
face a significant challenge that sparse, outcome-based rewards make it
difficult to assign credit to intermediate steps. Previous methods mainly focus
on creating dense reward signals to guide learning, either through traditional
reinforcement learning techniques like inverse reinforcement learning or by
using Process Reward Models for step-by-step feedback. In this paper, we
identify a fundamental problem in the learning dynamics of LLMs: the magnitude
of policy gradients is inherently coupled with the entropy, which leads to
inefficient small updates for confident correct actions and potentially
destabilizes large updates for uncertain ones. To resolve this, we propose
Entropy-Modulated Policy Gradients (EMPG), a framework that re-calibrates the
learning signal based on step-wise uncertainty and the final task outcome. EMPG
amplifies updates for confident correct actions, penalizes confident errors,
and attenuates updates from uncertain steps to stabilize exploration. We
further introduce a bonus term for future clarity that encourages agents to
find more predictable solution paths. Through comprehensive experiments on
three challenging agent tasks, WebShop, ALFWorld, and Deep Search, we
demonstrate that EMPG achieves substantial performance gains and significantly
outperforms strong policy gradient baselines. Project page is at
https://empgseed-seed.github.io/

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses reasoning and decision-making in long-horizon tasks for LLM agents, focusing on the challenge of sparse rewards and credit assignment for intermediate steps. The proposed Entropy-Modulated Policy Gradients (EMPG) framework introduces methods for stabilizing exploration and improving reasoning correctness by modulating updates based on step-wise uncertainty and task outcomes. These techniques align closely with the user's query on metrics for reasoning correctness, verification-based feedback, and detecting errors or invalid steps in chain-of-thought reasoning. The bonus term for future clarity also resonates with the idea of refining reasoning paths for logical consistency.

**Key Connections to Your Query:**
- Step-wise uncertainty modulation
- Metrics for reasoning correctness
- Verification-based feedback
- Detecting errors in reasoning

**Potential Value:**

The researcher can leverage EMPG's methods for stabilizing reasoning updates and modulating learning signals to develop automated metrics rubrics for logical correctness and faithfulness. The paper also provides insights into handling uncertainty and refining reasoning paths, which are critical for improving reasoning validation in LLMs.

---

## Paper 196: Visual Programmability: A Guide for Code-as-Thought in Chart
  Understanding

**Relevance Score:** 9/10

**Paper ID:** 2509.09286

**Authors:** Bohao Tang, Yan Ma, Fei Zhang, Jiadi Su, Ethan Chern (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.09286)
- [arXiv](https://arxiv.org/abs/2509.09286)
- [GitHub](https://github.com/Aphelios-Tang/Code-as-Thought) (⭐ 14 stars)

**Abstract:**

Chart understanding presents a critical test to the reasoning capabilities of
Vision-Language Models (VLMs). Prior approaches face critical limitations: some
rely on external tools, making them brittle and constrained by a predefined
toolkit, while others fine-tune specialist models that often adopt a single
reasoning strategy, such as text-based chain-of-thought (CoT). The intermediate
steps of text-based reasoning are difficult to verify, which complicates the
use of reinforcement-learning signals that reward factual accuracy. To address
this, we propose a Code-as-Thought (CaT) approach to represent the visual
information of a chart in a verifiable, symbolic format. Our key insight is
that this strategy must be adaptive: a fixed, code-only implementation
consistently fails on complex charts where symbolic representation is
unsuitable. This finding leads us to introduce Visual Programmability: a
learnable property that determines if a chart-question pair is better solved
with code or direct visual analysis. We implement this concept in an adaptive
framework where a VLM learns to choose between the CaT pathway and a direct
visual reasoning pathway. The selection policy of the model is trained with
reinforcement learning using a novel dual-reward system. This system combines a
data-accuracy reward to ground the model in facts and prevent numerical
hallucination, with a decision reward that teaches the model when to use each
strategy, preventing it from defaulting to a single reasoning mode. Experiments
demonstrate strong and robust performance across diverse chart-understanding
benchmarks. Our work shows that VLMs can be taught not only to reason but also
how to reason, dynamically selecting the optimal reasoning pathway for each
task.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning verification in Vision-Language Models (VLMs) through the Code-as-Thought (CaT) approach, which represents visual information in a symbolic format for verification. The introduction of Visual Programmability, a learnable property for adaptive reasoning pathways, aligns closely with the user's query on neuro-symbolic approaches, logical consistency checks, and verification-based feedback. The dual-reward system for reinforcement learning, combining accuracy and decision rewards, is particularly valuable for developing metrics and feedback mechanisms for reasoning correctness and groundedness.

**Key Connections to Your Query:**
- Code-as-Thought approach for symbolic reasoning verification
- Adaptive reasoning pathways via Visual Programmability
- Dual-reward system for reinforcement learning to enhance reasoning correctness

**Potential Value:**

The researcher can leverage the CaT approach and Visual Programmability concepts to develop neuro-symbolic reasoning frameworks, as well as adapt the dual-reward system for reasoning verification and feedback mechanisms in LLMs and autonomous agents.

---

## Paper 197: LoCoBench: A Benchmark for Long-Context Large Language Models in Complex
  Software Engineering

**Relevance Score:** 9/10

**Paper ID:** 2509.09614

**Authors:** Jielin Qiu, Zuxin Liu, Zhiwei Liu, Rithesh Murthy, Jianguo Zhang (and 12 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.09614)
- [arXiv](https://arxiv.org/abs/2509.09614)
- [GitHub](https://github.com/SalesforceAIResearch/LoCoBench) (⭐ 33 stars)

**Abstract:**

The emergence of long-context language models with context windows extending
to millions of tokens has created new opportunities for sophisticated code
understanding and software development evaluation. We propose LoCoBench, a
comprehensive benchmark specifically designed to evaluate long-context LLMs in
realistic, complex software development scenarios. Unlike existing code
evaluation benchmarks that focus on single-function completion or short-context
tasks, LoCoBench addresses the critical evaluation gap for long-context
capabilities that require understanding entire codebases, reasoning across
multiple files, and maintaining architectural consistency across large-scale
software systems. Our benchmark provides 8,000 evaluation scenarios
systematically generated across 10 programming languages, with context lengths
spanning 10K to 1M tokens, a 100x variation that enables precise assessment of
long-context performance degradation in realistic software development
settings. LoCoBench introduces 8 task categories that capture essential
long-context capabilities: architectural understanding, cross-file refactoring,
multi-session development, bug investigation, feature implementation, code
comprehension, integration testing, and security analysis. Through a 5-phase
pipeline, we create diverse, high-quality scenarios that challenge LLMs to
reason about complex codebases at unprecedented scale. We introduce a
comprehensive evaluation framework with 17 metrics across 4 dimensions,
including 8 new evaluation metrics, combined in a LoCoBench Score (LCBS). Our
evaluation of state-of-the-art long-context models reveals substantial
performance gaps, demonstrating that long-context understanding in complex
software development represents a significant unsolved challenge that demands
more attention. LoCoBench is released at:
https://github.com/SalesforceAIResearch/LoCoBench.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a benchmark for evaluating long-context LLMs in complex reasoning tasks, specifically in software engineering. The focus on maintaining architectural consistency, reasoning across multiple files, and evaluating long-context capabilities aligns closely with the user's query on reasoning verification and validation. The evaluation framework with 17 metrics across 4 dimensions provides a structured approach to assessing reasoning correctness, which could be adapted for logical consistency checks and metrics for reasoning correctness in other domains.

**Key Connections to Your Query:**
- Benchmarking reasoning capabilities in long-context scenarios
- Structured evaluation framework for reasoning correctness

**Potential Value:**

The researcher can gain valuable insights into designing benchmarks and metrics for evaluating reasoning correctness and logical consistency in LLMs. The paper's focus on long-context reasoning could also inspire methods for detecting errors and invalid steps in chain-of-thought reasoning.

---

## Paper 198: The Choice of Divergence: A Neglected Key to Mitigating Diversity
  Collapse in Reinforcement Learning with Verifiable Reward

**Relevance Score:** 9/10

**Paper ID:** 2509.07430

**Authors:** Long Li, Jiaran Hao, Jason Klein Liu, Zhijian Zhou, Xiaoyu Tan (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.07430)
- [arXiv](https://arxiv.org/abs/2509.07430)
- [GitHub](https://github.com/seamoke/DPH-RL) (⭐ 11 stars)

**Abstract:**

A central paradox in fine-tuning Large Language Models (LLMs) with
Reinforcement Learning with Verifiable Reward (RLVR) is the frequent
degradation of multi-attempt performance (Pass@k) despite improvements in
single-attempt accuracy (Pass@1). This is often accompanied by catastrophic
forgetting, where models lose previously acquired skills. While various methods
have been proposed, the choice and function of the divergence term have been
surprisingly unexamined as a proactive solution. We argue that standard RLVR
objectives -- both those using the mode-seeking reverse KL-divergence and those
forgoing a divergence term entirely -- lack a crucial mechanism for knowledge
retention. The reverse-KL actively accelerates this decay by narrowing the
policy, while its absence provides no safeguard against the model drifting from
its diverse knowledge base. We propose a fundamental shift in perspective:
using the divergence term itself as the solution. Our framework,
Diversity-Preserving Hybrid RL (DPH-RL), leverages mass-covering f-divergences
(like forward-KL and JS-divergence) to function as a rehearsal mechanism. By
continuously referencing the initial policy, this approach forces the model to
maintain broad solution coverage. Extensive experiments on math and SQL
generation demonstrate that DPH-RL not only resolves the Pass@k degradation but
improves both Pass@1 and Pass@k in- and out-of-domain. Additionally, DPH-RL is
more training-efficient because it computes f-divergence using generator
functions, requiring only sampling from the initial policy and no online
reference model. Our work highlights a crucial, overlooked axis for improving
RLVR, demonstrating that the proper selection of a divergence measure is a
powerful tool for building more general and diverse reasoning models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses issues related to reasoning validation and error mitigation in LLMs. The proposed Diversity-Preserving Hybrid RL framework offers a method to prevent catastrophic forgetting and maintain broad solution coverage, which aligns with the user's interest in detecting errors and ensuring logical correctness in chain-of-thought reasoning. The use of divergence terms as a rehearsal mechanism could inspire new approaches for verification-based feedback and self-reflection in reasoning processes.

**Key Connections to Your Query:**
- Diversity-preserving mechanisms for reasoning validation
- Mitigation of catastrophic forgetting in reasoning tasks

**Potential Value:**

The researcher can gain insights into leveraging divergence terms for reasoning validation and error detection, as well as methods to maintain logical consistency and broad solution coverage in reasoning tasks.

---

## Paper 199: Reasoning Introduces New Poisoning Attacks Yet Makes Them More
  Complicated

**Relevance Score:** 9/10

**Paper ID:** 2509.05739

**Authors:** Hanna Foerster, Ilia Shumailov, Yiren Zhao, Harsh Chaudhari, Jamie Hayes (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.05739)
- [arXiv](https://arxiv.org/abs/2509.05739)

**Abstract:**

Early research into data poisoning attacks against Large Language Models
(LLMs) demonstrated the ease with which backdoors could be injected. More
recent LLMs add step-by-step reasoning, expanding the attack surface to include
the intermediate chain-of-thought (CoT) and its inherent trait of decomposing
problems into subproblems. Using these vectors for more stealthy poisoning, we
introduce ``decomposed reasoning poison'', in which the attacker modifies only
the reasoning path, leaving prompts and final answers clean, and splits the
trigger across multiple, individually harmless components.
  Fascinatingly, while it remains possible to inject these decomposed poisons,
reliably activating them to change final answers (rather than just the CoT) is
surprisingly difficult. This difficulty arises because the models can often
recover from backdoors that are activated within their thought processes.
Ultimately, it appears that an emergent form of backdoor robustness is
originating from the reasoning capabilities of these advanced LLMs, as well as
from the architectural separation between reasoning and final answer
generation.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly explores reasoning in LLMs and introduces novel poisoning attacks targeting the chain-of-thought (CoT) reasoning process. It discusses how reasoning capabilities can introduce vulnerabilities but also enhance robustness, which aligns with the user's interest in verification and validation of reasoning. The concept of decomposed reasoning poison and emergent backdoor robustness provides critical insights into detecting and mitigating errors or invalid steps in CoT reasoning. The architectural separation between reasoning and final answer generation could inspire approaches for formal methods and logical consistency checks.

**Key Connections to Your Query:**
- Chain-of-thought reasoning
- Emergent robustness in reasoning
- Error detection in reasoning processes

**Potential Value:**

The researcher can gain valuable insights into reasoning validation, robustness mechanisms, and potential vulnerabilities in reasoning processes, which are directly applicable to their query.

---

## Paper 200: CAT: Causal Attention Tuning For Injecting Fine-grained Causal Knowledge
  into Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2509.01535

**Authors:** Kairong Han, Wenshuo Zhao, Ziyu Zhao, JunJian Ye, Lujia Pan (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.01535)
- [arXiv](https://arxiv.org/abs/2509.01535)
- [GitHub](https://github.com/Kairong-Han/CAT) (⭐ 6 stars)

**Abstract:**

Large Language Models (LLMs) have achieved remarkable success across various
domains. However, a fundamental question remains: Can LLMs effectively utilize
causal knowledge for prediction and generation? Through empirical studies, we
find that LLMs trained directly on large-scale data often capture spurious
correlations rather than true causal relationships, leading to suboptimal
performance, especially in out-of-distribution (OOD) scenarios. To address this
challenge, we propose Causal Attention Tuning (CAT), a novel approach that
injects fine-grained causal knowledge into the attention mechanism. We propose
an automated pipeline that leverages human priors to automatically generate
token-level causal signals and introduce the Re-Attention mechanism to guide
training, helping the model focus on causal structures while mitigating noise
and biases in attention scores. Experimental results on our proposed Spurious
Token Game (STG) benchmark and multiple downstream tasks demonstrate that our
approach effectively leverages causal knowledge for prediction and remains
robust in OOD scenarios. Implementation details can be found at
https://github.com/Kairong-Han/CAT.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the injection of causal knowledge into LLMs using Causal Attention Tuning (CAT). The focus on improving reasoning robustness and mitigating spurious correlations aligns closely with the user's query on verification and validation of reasoning. The proposed Re-Attention mechanism and token-level causal signals provide actionable methods for enhancing logical correctness and faithfulness in reasoning. Additionally, the robustness in out-of-distribution scenarios is valuable for ensuring groundedness and detecting errors in reasoning processes.

**Key Connections to Your Query:**
- Causal Attention Tuning for reasoning robustness
- Re-Attention mechanism for mitigating biases
- Token-level causal signals for logical correctness

**Potential Value:**

The researcher could adapt the CAT framework to enhance logical consistency and faithfulness in chain-of-thought reasoning, as well as explore its robustness for detecting invalid steps or hallucinations.

---

## Paper 201: Large Language Model Hacking: Quantifying the Hidden Risks of Using LLMs
  for Text Annotation

**Relevance Score:** 9/10

**Paper ID:** 2509.08825

**Authors:** Joachim Baumann, Paul Röttger, Aleksandra Urman, Albert Wendsjö, Flor Miriam Plaza-del-Arco (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.08825)
- [arXiv](https://arxiv.org/abs/2509.08825)

**Abstract:**

Large language models (LLMs) are rapidly transforming social science research
by enabling the automation of labor-intensive tasks like data annotation and
text analysis. However, LLM outputs vary significantly depending on the
implementation choices made by researchers (e.g., model selection, prompting
strategy, or temperature settings). Such variation can introduce systematic
biases and random errors, which propagate to downstream analyses and cause Type
I, Type II, Type S, or Type M errors. We call this LLM hacking.
  We quantify the risk of LLM hacking by replicating 37 data annotation tasks
from 21 published social science research studies with 18 different models.
Analyzing 13 million LLM labels, we test 2,361 realistic hypotheses to measure
how plausible researcher choices affect statistical conclusions. We find
incorrect conclusions based on LLM-annotated data in approximately one in three
hypotheses for state-of-the-art models, and in half the hypotheses for small
language models. While our findings show that higher task performance and
better general model capabilities reduce LLM hacking risk, even highly accurate
models do not completely eliminate it. The risk of LLM hacking decreases as
effect sizes increase, indicating the need for more rigorous verification of
findings near significance thresholds. Our extensive analysis of LLM hacking
mitigation techniques emphasizes the importance of human annotations in
reducing false positive findings and improving model selection. Surprisingly,
common regression estimator correction techniques are largely ineffective in
reducing LLM hacking risk, as they heavily trade off Type I vs. Type II errors.
  Beyond accidental errors, we find that intentional LLM hacking is
unacceptably simple. With few LLMs and just a handful of prompt paraphrases,
anything can be presented as statistically significant.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the risks and biases in LLM outputs, particularly in the context of text annotation and downstream analysis. It highlights systematic biases, random errors, and the need for rigorous verification of findings, which aligns closely with the user's query on detecting errors, hallucinations, and invalid reasoning steps. The extensive analysis of mitigation techniques and emphasis on human annotations could provide valuable insights into developing automated metrics for reasoning correctness and verification-based feedback systems.

**Key Connections to Your Query:**
- Verification of LLM outputs
- Mitigation techniques for errors and biases
- Systematic evaluation of reasoning correctness

**Potential Value:**

The researcher can gain critical insights into error detection, bias mitigation, and verification techniques for reasoning validation in LLMs, as well as learn about the importance of rigorous testing near significance thresholds.

---

## Paper 202: Measuring Epistemic Humility in Multimodal Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2509.09658

**Authors:** Bingkui Tong, Jiaer Xia, Sifeng Shang, Kaiyang Zhou

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.09658)
- [arXiv](https://arxiv.org/abs/2509.09658)
- [GitHub](https://github.com/maifoundations/HumbleBench) (⭐ 9 stars)

**Abstract:**

Hallucinations in multimodal large language models (MLLMs) -- where the model
generates content inconsistent with the input image -- pose significant risks
in real-world applications, from misinformation in visual question answering to
unsafe errors in decision-making. Existing benchmarks primarily test
recognition accuracy, i.e., evaluating whether models can select the correct
answer among distractors. This overlooks an equally critical capability for
trustworthy AI: recognizing when none of the provided options are correct, a
behavior reflecting epistemic humility. We present HumbleBench, a new
hallucination benchmark designed to evaluate MLLMs' ability to reject plausible
but incorrect answers across three hallucination types: object, relation, and
attribute. Built from a panoptic scene graph dataset, we leverage fine-grained
scene graph annotations to extract ground-truth entities and relations, and
prompt GPT-4-Turbo to generate multiple-choice questions, followed by a
rigorous manual filtering process. Each question includes a "None of the above"
option, requiring models not only to recognize correct visual information but
also to identify when no provided answer is valid. We evaluate a variety of
state-of-the-art MLLMs -- including both general-purpose and specialized
reasoning models -- on HumbleBench and share valuable findings and insights
with the community. By incorporating explicit false-option rejection,
HumbleBench fills a key gap in current evaluation suites, providing a more
realistic measure of MLLM reliability in safety-critical settings. Our code and
dataset are released publicly and can be accessed at
https://github.com/maifoundations/HumbleBench.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses hallucinations and logical correctness in multimodal large language models (MLLMs). It introduces HumbleBench, a benchmark designed to evaluate epistemic humility by testing models' ability to reject incorrect answers, which aligns with the user's interest in detecting errors, hallucinations, and invalid reasoning steps. The focus on recognizing when no provided answer is valid is particularly valuable for assessing logical consistency and groundedness. Additionally, the methodology for constructing benchmarks and leveraging scene graph annotations provides transferable insights for designing metrics and evaluation suites for reasoning correctness in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Metrics for logical correctness and groundedness
- Detection of hallucinations and invalid reasoning steps
- Benchmark design for reasoning evaluation

**Potential Value:**

The researcher can learn methods for designing benchmarks to evaluate reasoning correctness and epistemic humility, as well as techniques for detecting hallucinations and invalid reasoning steps in LLMs.

---

## Paper 203: Dr.V: A Hierarchical Perception-Temporal-Cognition Framework to Diagnose
  Video Hallucination by Fine-grained Spatial-Temporal Grounding

**Relevance Score:** 9/10

**Paper ID:** 2509.11866

**Authors:** Meng Luo, Shengqiong Wu, Liqiang Jing, Tianjie Ju, Li Zheng (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.11866)
- [arXiv](https://arxiv.org/abs/2509.11866)
- [GitHub](https://github.com/Eurekaleo/Dr.V) (⭐ 5 stars)

**Abstract:**

Recent advancements in large video models (LVMs) have significantly enhance
video understanding. However, these models continue to suffer from
hallucinations, producing content that conflicts with input videos. To address
this issue, we propose Dr.V, a hierarchical framework covering perceptive,
temporal, and cognitive levels to diagnose video hallucination by fine-grained
spatial-temporal grounding. Dr.V comprises of two key components: a benchmark
dataset Dr.V-Bench and a satellite video agent Dr.V-Agent. Dr.V-Bench includes
10k instances drawn from 4,974 videos spanning diverse tasks, each enriched
with detailed spatial-temporal annotation. Dr.V-Agent detects hallucinations in
LVMs by systematically applying fine-grained spatial-temporal grounding at the
perceptive and temporal levels, followed by cognitive level reasoning. This
step-by-step pipeline mirrors human-like video comprehension and effectively
identifies hallucinations. Extensive experiments demonstrate that Dr.V-Agent is
effective in diagnosing hallucination while enhancing interpretability and
reliability, offering a practical blueprint for robust video understanding in
real-world scenarios. All our data and code are available at
https://github.com/Eurekaleo/Dr.V.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses hallucination detection and reasoning validation in large video models (LVMs), which aligns closely with the user's query. The hierarchical framework (Dr.V) for diagnosing hallucinations through spatial-temporal grounding and cognitive-level reasoning mirrors the user's interest in logical consistency checks and verification-based feedback. The step-by-step pipeline for fine-grained grounding and reasoning could be adapted for chain-of-thought validation and error detection in LLMs. Additionally, the benchmark dataset and systematic approach provide valuable resources and methodologies for studying hallucinations and invalid reasoning steps.

**Key Connections to Your Query:**
- Hierarchical framework for reasoning validation
- Fine-grained spatial-temporal grounding for hallucination detection
- Step-by-step pipeline for cognitive-level reasoning

**Potential Value:**

The researcher can leverage the hierarchical framework and methodologies for detecting hallucinations and invalid reasoning steps in LLMs, as well as adapt the benchmark dataset for reasoning validation tasks.

---

## Paper 204: EconProver: Towards More Economical Test-Time Scaling for Automated
  Theorem Proving

**Relevance Score:** 9/10

**Paper ID:** 2509.12603

**Authors:** Mukai Li, Linfeng Song, Zhenwen Liang, Jiahao Xu, Shansan Gong (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.12603)
- [arXiv](https://arxiv.org/abs/2509.12603)

**Abstract:**

Large Language Models (LLMs) have recently advanced the field of Automated
Theorem Proving (ATP), attaining substantial performance gains through widely
adopted test-time scaling strategies, notably reflective Chain-of-Thought (CoT)
reasoning and increased sampling passes. However, they both introduce
significant computational overhead for inference. Moreover, existing cost
analyses typically regulate only the number of sampling passes, while
neglecting the substantial disparities in sampling costs introduced by
different scaling strategies. In this paper, we systematically compare the
efficiency of different test-time scaling strategies for ATP models and
demonstrate the inefficiency of the current state-of-the-art (SOTA) open-source
approaches. We then investigate approaches to significantly reduce token usage
and sample passes while maintaining the original performance. Specifically, we
propose two complementary methods that can be integrated into a unified EconRL
pipeline for amplified benefits: (1) a dynamic Chain-of-Thought (CoT) switching
mechanism designed to mitigate unnecessary token consumption, and (2) Diverse
parallel-scaled reinforcement learning (RL) with trainable prefixes to enhance
pass rates under constrained sampling passes. Experiments on miniF2F and
ProofNet demonstrate that our EconProver achieves comparable performance to
baseline methods with only 12% of the computational cost. This work provides
actionable insights for deploying lightweight ATP models without sacrificing
performance.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses automated theorem proving (ATP) using LLMs, which aligns closely with the user's interest in logical consistency checks, theorem provers, and chain-of-thought reasoning. The proposed EconProver method introduces dynamic Chain-of-Thought (CoT) switching and reinforcement learning techniques to optimize reasoning efficiency while maintaining performance. These approaches could be adapted for verification-based feedback mechanisms and autoformalization of chain-of-thought reasoning. The paper also provides actionable insights into reducing computational costs for reasoning tasks, which could be valuable for developing efficient verification and validation methods.

**Key Connections to Your Query:**
- Automated theorem proving with LLMs
- Dynamic Chain-of-Thought switching
- Reinforcement learning for reasoning optimization

**Potential Value:**

The researcher can gain insights into optimizing reasoning efficiency, adapting dynamic CoT switching for verification-based feedback, and leveraging reinforcement learning for reasoning correctness and refinement.

---

## Paper 205: THOR: Tool-Integrated Hierarchical Optimization via RL for Mathematical
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2509.13761

**Authors:** Qikai Chang, Zhenrong Zhang, Pengfei Hu, Jiefeng Ma, Yicheng Pan (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.13761)
- [arXiv](https://arxiv.org/abs/2509.13761)
- [GitHub](https://github.com/JingMog/THOR) (⭐ 28 stars)

**Abstract:**

Large Language Models (LLMs) have made remarkable progress in mathematical
reasoning, but still continue to struggle with high-precision tasks like
numerical computation and formal symbolic manipulation. Integrating external
tools has emerged as a promising approach to bridge this gap. Despite recent
advances, existing methods struggle with three key challenges: constructing
tool-integrated reasoning data, performing fine-grained optimization, and
enhancing inference. To overcome these limitations, we propose THOR
(Tool-Integrated Hierarchical Optimization via RL). First, we introduce TIRGen,
a multi-agent actor-critic-based pipeline for constructing high-quality
datasets of tool-integrated reasoning paths, aligning with the policy and
generalizing well across diverse models. Second, to perform fine-grained
hierarchical optimization, we introduce an RL strategy that jointly optimizes
for both trajectory-level problem solving and step-level code generation. This
is motivated by our key insight that the success of an intermediate tool call
is a strong predictor of the final answer's correctness. Finally, THOR
incorporates a self-correction mechanism that leverages immediate tool feedback
to dynamically revise erroneous reasoning paths during inference. Our approach
demonstrates strong generalization across diverse models, performing
effectively in both reasoning and non-reasoning models. It further achieves
state-of-the-art performance for models of a similar scale on multiple
mathematical benchmarks, while also delivering consistent improvements on code
benchmarks. Our code will be publicly available at
https://github.com/JingMog/THOR.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs, particularly in mathematical contexts, and introduces methods for integrating external tools to improve reasoning precision. The hierarchical optimization approach using reinforcement learning (RL) aligns closely with the query's focus on verification and validation of reasoning. The self-correction mechanism leveraging immediate tool feedback is highly relevant to verification-based feedback for self-reflection and refinement. Additionally, the RL strategy for optimizing reasoning paths and step-level code generation provides valuable methodological insights for improving logical consistency and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Tool-integrated reasoning optimization
- Self-correction mechanism using feedback
- Hierarchical optimization via RL

**Potential Value:**

The researcher can gain critical insights into constructing reasoning paths, optimizing reasoning processes, and implementing feedback-based self-refinement mechanisms. This paper offers both conceptual and methodological value for addressing reasoning correctness and validation in LLMs.

---

## Paper 206: Reasoning over Boundaries: Enhancing Specification Alignment via
  Test-time Delibration

**Relevance Score:** 9/10

**Paper ID:** 2509.14760

**Authors:** Haoran Zhang, Yafu Li, Xuyang Hu, Dongrui Liu, Zhilin Wang (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.14760)
- [arXiv](https://arxiv.org/abs/2509.14760)
- [GitHub](https://github.com/zzzhr97/SpecBench) (⭐ 22 stars)

**Abstract:**

Large language models (LLMs) are increasingly applied in diverse real-world
scenarios, each governed by bespoke behavioral and safety specifications (spec)
custom-tailored by users or organizations. These spec, categorized into
safety-spec and behavioral-spec, vary across scenarios and evolve with changing
preferences and requirements. We formalize this challenge as specification
alignment, focusing on LLMs' ability to follow dynamic, scenario-specific spec
from both behavioral and safety perspectives. To address this challenge, we
propose Align3, a lightweight method that employs Test-Time Deliberation (TTD)
with hierarchical reflection and revision to reason over the specification
boundaries. We further present SpecBench, a unified benchmark for measuring
specification alignment, covering 5 scenarios, 103 spec, and 1,500 prompts.
Experiments on 15 reasoning and 18 instruct models with several TTD methods,
including Self-Refine, TPO, and MoreThink, yield three key findings: (i)
test-time deliberation enhances specification alignment; (ii) Align3 advances
the safety-helpfulness trade-off frontier with minimal overhead; (iii)
SpecBench effectively reveals alignment gaps. These results highlight the
potential of test-time deliberation as an effective strategy for reasoning over
the real-world specification boundaries.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses specification alignment in LLMs, focusing on reasoning over boundaries and enhancing alignment with dynamic, scenario-specific specifications. The proposed Align3 method employs test-time deliberation with hierarchical reflection and revision, which aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The paper also introduces SpecBench, a benchmark for measuring specification alignment, which could be adapted to evaluate logical correctness, faithfulness, and groundedness in reasoning. The emphasis on test-time deliberation and hierarchical methods provides valuable conceptual and methodological insights for verifying and validating reasoning processes in LLMs.

**Key Connections to Your Query:**
- Test-time deliberation for reasoning refinement
- Specification alignment as a framework for reasoning validation
- Benchmarking tools for measuring reasoning correctness and alignment

**Potential Value:**

The researcher can leverage the Align3 method and SpecBench benchmark to develop frameworks for reasoning validation and refinement, as well as explore hierarchical reflection techniques for improving logical consistency and faithfulness in LLMs.

---

## Paper 207: Agentic Software Engineering: Foundational Pillars and a Research
  Roadmap

**Relevance Score:** 9/10

**Paper ID:** 2509.06216

**Authors:** Ahmed E. Hassan, Hao Li, Dayi Lin, Bram Adams, Tse-Hsun Chen (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.06216)
- [arXiv](https://arxiv.org/abs/2509.06216)

**Abstract:**

Agentic Software Engineering (SE 3.0) represents a new era where intelligent
agents are tasked not with simple code generation, but with achieving complex,
goal-oriented SE objectives. To harness these new capabilities while ensuring
trustworthiness, we must recognize a fundamental duality within the SE field in
the Agentic SE era, comprising two symbiotic modalities: SE for Humans and SE
for Agents. This duality demands a radical reimagining of the foundational
pillars of SE (actors, processes, tools, and artifacts) which manifest
differently across each modality. We propose two purpose-built workbenches to
support this vision. The Agent Command Environment (ACE) serves as a command
center where humans orchestrate and mentor agent teams, handling outputs such
as Merge-Readiness Packs (MRPs) and Consultation Request Packs (CRPs). The
Agent Execution Environment (AEE) is a digital workspace where agents perform
tasks while invoking human expertise when facing ambiguity or complex
trade-offs. This bi-directional partnership, which supports agent-initiated
human callbacks and handovers, gives rise to new, structured engineering
activities (i.e., processes) that redefine human-AI collaboration, elevating
the practice from agentic coding to true agentic software engineering. This
paper presents the Structured Agentic Software Engineering (SASE) vision,
outlining several of the foundational pillars for the future of SE. The paper
culminates in a research roadmap that identifies a few key challenges and
opportunities while briefly discussing the resulting impact of this future on
SE education. Our goal is not to offer a definitive solution, but to provide a
conceptual scaffold with structured vocabulary to catalyze a community-wide
dialogue, pushing the SE community to think beyond its classic, human-centric
tenets toward a disciplined, scalable, and trustworthy agentic future.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it discusses foundational pillars for agentic software engineering, including trustworthiness and structured human-agent collaboration. The proposed Agent Command Environment (ACE) and Agent Execution Environment (AEE) frameworks align with the user's query on verification-based feedback, self-reflection, and refinement. The paper highlights structured engineering activities and processes that could inspire methods for validating reasoning and detecting errors in autonomous agents. The focus on trustworthiness and agent-initiated human callbacks is particularly relevant for ensuring logical correctness and groundedness in reasoning.

**Key Connections to Your Query:**
- Agent Command Environment (ACE) for human-agent collaboration
- Trustworthiness and structured engineering processes
- Agent-initiated human callbacks for ambiguity resolution

**Potential Value:**

The researcher can leverage the structured frameworks and processes described in this paper to design systems for reasoning validation and error detection. The focus on trustworthiness and human-agent collaboration offers critical insights for developing neuro-symbolic approaches and verification-based feedback mechanisms.

---

## Paper 208: SWE-QA: Can Language Models Answer Repository-level Code Questions?

**Relevance Score:** 9/10

**Paper ID:** 2509.14635

**Authors:** Weihan Peng, Yuling Shi, Yuhang Wang, Xinyun Zhang, Beijun Shen (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.14635)
- [arXiv](https://arxiv.org/abs/2509.14635)
- [GitHub](https://github.com/peng-weihan/SWE-QA-Bench) (⭐ 43 stars)

**Abstract:**

Understanding and reasoning about entire software repositories is an
essential capability for intelligent software engineering tools. While existing
benchmarks such as CoSQA and CodeQA have advanced the field, they predominantly
focus on small, self-contained code snippets. These setups fail to capture the
complexity of real-world repositories, where effective understanding and
reasoning often require navigating multiple files, understanding software
architecture, and grounding answers in long-range code dependencies. In this
paper, we present SWE-QA, a repository-level code question answering (QA)
benchmark designed to facilitate research on automated QA systems in realistic
code environments. SWE-QA involves 576 high-quality question-answer pairs
spanning diverse categories, including intention understanding, cross-file
reasoning, and multi-hop dependency analysis. To construct SWE-QA, we first
crawled 77,100 GitHub issues from 11 popular repositories. Based on an analysis
of naturally occurring developer questions extracted from these issues, we
developed a two-level taxonomy of repository-level questions and constructed a
set of seed questions for each category. For each category, we manually curated
and validated questions and collected their corresponding answers. As a
prototype application, we further develop SWE-QA-Agent, an agentic framework in
which LLM agents reason and act to find answers automatically. We evaluate six
advanced LLMs on SWE-QA under various context augmentation strategies.
Experimental results highlight the promise of LLMs, particularly our
SWE-QA-Agent framework, in addressing repository-level QA, while also revealing
open challenges and pointing to future research directions.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning and understanding in LLMs within the context of software repositories, emphasizing cross-file reasoning, multi-hop dependency analysis, and grounding answers in complex environments. The SWE-QA benchmark and the SWE-QA-Agent framework provide tools and methodologies for evaluating reasoning correctness and logical consistency in realistic scenarios. The focus on repository-level reasoning aligns closely with the user's query, particularly in terms of detecting errors and validating reasoning processes.

**Key Connections to Your Query:**
- Cross-file reasoning and multi-hop dependency analysis
- Framework for evaluating reasoning correctness in realistic scenarios

**Potential Value:**

The researcher can leverage the SWE-QA benchmark and agentic framework to study reasoning correctness, logical consistency, and error detection in complex environments, which are central to the query.

---

## Paper 209: What Characterizes Effective Reasoning? Revisiting Length, Review, and
  Structure of CoT

**Relevance Score:** 9/10

**Paper ID:** 2509.19284

**Authors:** Yunzhen Feng, Julia Kempe, Cheng Zhang, Parag Jain, Anthony Hartshorn

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.19284)
- [arXiv](https://arxiv.org/abs/2509.19284)

**Abstract:**

Large reasoning models (LRMs) spend substantial test-time compute on long
chain-of-thought (CoT) traces, but what *characterizes* an effective CoT
remains unclear. While prior work reports gains from lengthening CoTs and
increasing review (revisiting earlier steps) via appended *wait* tokens, recent
studies suggest that shorter thinking can outperform longer traces. We
therefore conduct a systematic evaluation across ten LRMs on math and
scientific reasoning. Contrary to the "longer-is-better" narrative, we find
that both naive CoT lengthening and increased review are associated with
*lower* accuracy.
  As CoT unfolds step by step, token-level metrics can conflate verbosity with
process quality. We introduce a graph view of CoT to extract structure and
identify a single statistic-the *Failed-Step Fraction (FSF)*, the fraction of
steps in abandoned branches-that consistently outpredicts length and review
ratio for correctness across models. To probe causality, we design two
interventions. First, we rank candidate CoTs by each metric at test time, where
FSF yields the largest pass@1 gains; second, we edit CoTs to remove failed
branches, which significantly improves accuracy, indicating that failed
branches bias subsequent reasoning. Taken together, these results characterize
effective CoTs as those that *fail less* and support *structure-aware*
test-time scaling over indiscriminately generating long CoT.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in large reasoning models (LRMs) and evaluates the effectiveness of chain-of-thought (CoT) reasoning. It introduces the Failed-Step Fraction (FSF) metric, which aligns with the user's interest in metrics for reasoning correctness and logical consistency checks. The paper also explores interventions to improve reasoning accuracy, such as editing CoTs to remove failed branches, which relates to verification-based feedback for self-reflection and refinement. The graph-based view of CoT reasoning offers a novel structural perspective that could inspire neuro-symbolic approaches or formal methods for reasoning validation.

**Key Connections to Your Query:**
- Metrics for reasoning correctness
- Verification-based feedback for refinement
- Graph-based structural analysis of CoT

**Potential Value:**

The researcher can directly apply the FSF metric and structural analysis methods to evaluate and improve reasoning in LLMs. The interventions described in the paper could inspire new approaches for detecting errors and invalid steps in CoT reasoning.

---

## Paper 210: Soft Tokens, Hard Truths

**Relevance Score:** 9/10

**Paper ID:** 2509.19170

**Authors:** Natasha Butt, Ariel Kwiatkowski, Ismail Labiad, Julia Kempe, Yann Ollivier

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.19170)
- [arXiv](https://arxiv.org/abs/2509.19170)

**Abstract:**

The use of continuous instead of discrete tokens during the Chain-of-Thought
(CoT) phase of reasoning LLMs has garnered attention recently, based on the
intuition that a continuous mixture of discrete tokens could simulate a
superposition of several reasoning paths simultaneously. Theoretical results
have formally proven that continuous tokens have much greater expressivity and
can solve specific problems more efficiently. However, practical use of
continuous tokens has been limited by strong training difficulties: previous
works either just use continuous tokens at inference time on a pre-trained
discrete-token model, or must distill the continuous CoT from ground-truth
discrete CoTs and face computational costs that limit the CoT to very few
tokens.
  This is the first work introducing a scalable method to learn continuous CoTs
via reinforcement learning (RL), without distilling from reference discrete
CoTs. We use "soft" tokens: mixtures of tokens together with noise on the input
embedding to provide RL exploration. Computational overhead is minimal,
enabling us to learn continuous CoTs with hundreds of tokens. On math reasoning
benchmarks with Llama and Qwen models up to 8B, training with continuous CoTs
match discrete-token CoTs for pass@1 and surpass them for pass@32, showing
greater CoT diversity. In systematic comparisons, the best-performing scenario
is to train with continuous CoT tokens then use discrete tokens for inference,
meaning the "soft" models can be deployed in a standard way. Finally, we show
continuous CoT RL training better preserves the predictions of the base model
on out-of-domain tasks, thus providing a softer touch to the base model.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs, specifically focusing on the Chain-of-Thought (CoT) reasoning process. It introduces a novel method for learning continuous CoTs via reinforcement learning, which enhances reasoning diversity and efficiency. The exploration of 'soft tokens' and continuous reasoning paths aligns with the user's interest in metrics for reasoning correctness, verification-based feedback, and approaches for detecting errors or invalid steps in reasoning. The paper also provides theoretical insights into expressivity and practical methods for improving reasoning performance in LLMs, making it highly relevant to the query.

**Key Connections to Your Query:**
- Continuous Chain-of-Thought reasoning
- Reinforcement learning for reasoning
- Metrics for reasoning correctness

**Potential Value:**

The researcher can gain insights into scalable methods for improving reasoning diversity and correctness in LLMs, as well as practical approaches for training models to enhance logical consistency and faithfulness.

---

## Paper 211: Thinking Augmented Pre-training

**Relevance Score:** 9/10

**Paper ID:** 2509.20186

**Authors:** Liang Wang, Nan Yang, Shaohan Huang, Li Dong, Furu Wei

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.20186)
- [arXiv](https://arxiv.org/abs/2509.20186)

**Abstract:**

This paper introduces a simple and scalable approach to improve the data
efficiency of large language model (LLM) training by augmenting existing text
data with thinking trajectories. The compute for pre-training LLMs has been
growing at an unprecedented rate, while the availability of high-quality data
remains limited. Consequently, maximizing the utility of available data
constitutes a significant research challenge. A primary impediment is that
certain high-quality tokens are difficult to learn given a fixed model
capacity, as the underlying rationale for a single token can be exceptionally
complex and deep. To address this issue, we propose Thinking augmented
Pre-Training (TPT), a universal methodology that augments text with
automatically generated thinking trajectories. Such augmentation effectively
increases the volume of the training data and makes high-quality tokens more
learnable through step-by-step reasoning and decomposition. We apply TPT across
diverse training configurations up to 100B tokens, encompassing pre-training
with both constrained and abundant data, as well as mid-training from strong
open-source checkpoints. Experimental results indicate that our method
substantially improves the performance of LLMs across various model sizes and
families. Notably, TPT enhances the data efficiency of LLM pre-training by a
factor of 3. For a 3B parameter model, it improves the post-training
performance by over 10% on several challenging reasoning benchmarks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Thinking Augmented Pre-Training (TPT), a methodology that augments text data with thinking trajectories to improve reasoning capabilities in LLMs. The approach aligns closely with the user's query on autoformalization of chain-of-thought reasoning and detecting errors or hallucinations in decision-making. By decomposing reasoning into step-by-step trajectories, TPT enhances data efficiency and reasoning performance, which could be directly applied to reasoning correctness metrics and verification-based refinement. The experimental results on reasoning benchmarks further demonstrate its relevance to the query domain.

**Key Connections to Your Query:**
- Autoformalization of chain-of-thought reasoning
- Step-by-step reasoning decomposition
- Improving reasoning performance in LLMs

**Potential Value:**

The researcher can gain insights into augmenting training data with reasoning trajectories, which could be used to develop automated metrics for logical correctness and groundedness, as well as methods for detecting invalid reasoning steps.

---

## Paper 212: Understanding the Thinking Process of Reasoning Models: A Perspective
  from Schoenfeld's Episode Theory

**Relevance Score:** 9/10

**Paper ID:** 2509.14662

**Authors:** Ming Li, Nan Zhang, Chenrui Fan, Hong Jiao, Yanbin Fu (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.14662)
- [arXiv](https://arxiv.org/abs/2509.14662)
- [GitHub](https://github.com/MingLiiii/Schoenfeld_Reasoning) (⭐ 6 stars)

**Abstract:**

While Large Reasoning Models (LRMs) generate extensive chain-of-thought
reasoning, we lack a principled framework for understanding how these thoughts
are structured. In this paper, we introduce a novel approach by applying
Schoenfeld's Episode Theory, a classic cognitive framework for human
mathematical problem-solving, to analyze the reasoning traces of LRMs. We
annotated thousands of sentences and paragraphs from model-generated solutions
to math problems using seven cognitive labels (e.g., Plan, Implement, Verify).
The result is the first publicly available benchmark for the fine-grained
analysis of machine reasoning, including a large annotated corpus and detailed
annotation guidebooks. Our preliminary analysis reveals distinct patterns in
LRM reasoning, such as the transition dynamics between cognitive states. This
framework provides a theoretically grounded methodology for interpreting LRM
cognition and enables future work on more controllable and transparent
reasoning systems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the user's query by introducing a framework for analyzing the reasoning traces of large reasoning models (LRMs). The application of Schoenfeld's Episode Theory provides a structured methodology for understanding reasoning processes, including transitions between cognitive states such as planning, implementation, and verification. The annotated corpus and benchmark for fine-grained analysis of machine reasoning are highly relevant for exploring metrics of reasoning correctness, logical consistency, and groundedness. Additionally, the theoretical grounding in cognitive science offers conceptual insights that could inspire new approaches to reasoning validation.

**Key Connections to Your Query:**
- Fine-grained analysis of reasoning traces
- Application of cognitive frameworks to machine reasoning
- Annotated benchmark for reasoning validation

**Potential Value:**

The researcher can utilize the annotated corpus and cognitive framework to develop metrics for reasoning correctness and logical consistency checks. The paper's insights into reasoning dynamics could inform methods for autoformalization and verification-based feedback.

---

## Paper 213: ScaleDiff: Scaling Difficult Problems for Advanced Mathematical
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2509.21070

**Authors:** Qizhi Pei, Zhuoshi Pan, Honglin Lin, Xin Gao, Yu Li (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21070)
- [arXiv](https://arxiv.org/abs/2509.21070)
- [GitHub](https://github.com/QizhiPei/ScaleDiff) (⭐ 9 stars)

**Abstract:**

Large Reasoning Models (LRMs) have shown impressive capabilities in complex
problem-solving, often benefiting from training on difficult mathematical
problems that stimulate intricate reasoning. Recent efforts have explored
automated synthesis of mathematical problems by prompting proprietary models or
large-scale open-source models from seed data or inherent mathematical
concepts. However, scaling up these methods remains challenging due to their
high computational/API cost, complexity of prompting, and limited difficulty
level of the generated problems. To overcome these limitations, we propose
ScaleDiff, a simple yet effective pipeline designed to scale the creation of
difficult problems. We efficiently identify difficult problems from existing
datasets with only a single forward pass using an adaptive thinking model,
which can perceive problem difficulty and automatically switch between
"Thinking" and "NoThinking" modes. We then train a specialized difficult
problem generator (DiffGen-8B) on this filtered difficult data, which can
produce new difficult problems in large scale, eliminating the need for
complex, per-instance prompting and its associated high API costs. Fine-tuning
Qwen2.5-Math-7B-Instruct on the ScaleDiff-Math dataset yields a substantial
performance increase of 11.3% compared to the original dataset and achieves a
65.9% average accuracy on AIME'24, AIME'25, HMMT-Feb'25, BRUMO'25, and MATH500,
outperforming recent strong LRMs like OpenThinker3. Notably, this performance
is achieved using the cost-efficient Qwen3-8B model as a teacher, demonstrating
that our pipeline can effectively transfer advanced reasoning capabilities
without relying on larger, more expensive teacher models. Furthermore, we
observe a clear scaling phenomenon in model performance on difficult benchmarks
as the quantity of difficult problems increases. Code:
https://github.com/QizhiPei/ScaleDiff.

### 🎯 Relevance Analysis

**Reasoning:**

The paper 'ScaleDiff: Scaling Difficult Problems for Advanced Mathematical Reasoning' is highly relevant to the query as it directly addresses reasoning in LLMs, particularly in the context of mathematical problem-solving. The adaptive thinking model for perceiving problem difficulty and the generation of challenging problems align with the user's interest in metrics for reasoning correctness and logical consistency. Additionally, the fine-tuning of models on difficult datasets and the substantial performance improvements achieved provide valuable insights into methods for enhancing reasoning capabilities. While the paper does not explicitly discuss neuro-symbolic approaches or formal methods, its focus on reasoning and problem difficulty makes it a critical resource for the user's research.

**Key Connections to Your Query:**
- Adaptive thinking model for problem difficulty perception
- Generation of challenging problems for reasoning improvement
- Fine-tuning methods for enhancing reasoning capabilities

**Potential Value:**

The researcher can learn how to design and utilize adaptive models for reasoning verification, as well as methods for generating and leveraging difficult datasets to improve logical consistency and reasoning correctness in LLMs.

---

## Paper 214: Quantile Advantage Estimation for Entropy-Safe Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2509.22611

**Authors:** Junkang Wu, Kexin Huang, Jiancan Wu, An Zhang, Xiang Wang (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.22611)
- [arXiv](https://arxiv.org/abs/2509.22611)
- [GitHub](https://github.com/junkangwu/QAE) (⭐ 23 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) strengthens LLM
reasoning, but training often oscillates between {entropy collapse} and
{entropy explosion}. We trace both hazards to the mean baseline used in
value-free RL (e.g., GRPO and DAPO), which improperly penalizes
negative-advantage samples under reward outliers. We propose {Quantile
Advantage Estimation} (QAE), replacing the mean with a group-wise K-quantile
baseline. QAE induces a response-level, two-regime gate: on hard queries (p <=
1 - K) it reinforces rare successes, while on easy queries (p > 1 - K) it
targets remaining failures. Under first-order softmax updates, we prove
{two-sided entropy safety}, giving lower and upper bounds on one-step entropy
change that curb explosion and prevent collapse. Empirically, this minimal
modification stabilizes entropy, sparsifies credit assignment (with tuned K,
roughly 80% of responses receive zero advantage), and yields sustained pass@1
gains on Qwen3-8B/14B-Base across AIME 2024/2025 and AMC 2023. These results
identify {baseline design} -- rather than token-level heuristics -- as the
primary mechanism for scaling RLVR.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning stability and correctness in LLMs through reinforcement learning with verifiable rewards (RLVR). The proposed Quantile Advantage Estimation (QAE) method introduces a novel baseline design that stabilizes entropy and improves reasoning performance. The two-regime gate for credit assignment aligns closely with the user's query on metrics for reasoning correctness and detecting invalid steps. Additionally, the theoretical guarantees for entropy safety and empirical results on reasoning benchmarks make this paper highly relevant. While it does not explicitly use neuro-symbolic approaches or formal methods, its focus on stabilizing reasoning processes and improving logical correctness is critical to the query.

**Key Connections to Your Query:**
- Quantile Advantage Estimation for reasoning stability
- Two-regime gate for credit assignment and error detection
- Baseline design for improving logical correctness

**Potential Value:**

The researcher can leverage QAE for stabilizing reasoning processes, improving logical correctness, and designing metrics for detecting errors and invalid steps in chain-of-thought reasoning.

---

## Paper 215: PromptCoT 2.0: Scaling Prompt Synthesis for Large Language Model
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2509.19894

**Authors:** Xueliang Zhao, Wei Wu, Jian Guan, Zhuocheng Gong, Lingpeng Kong

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.19894)
- [arXiv](https://arxiv.org/abs/2509.19894)
- [GitHub](https://github.com/inclusionAI/PromptCoT) (⭐ 129 stars)

**Abstract:**

Large language models (LLMs) are evolving from conversational systems into
strong reasoners for tasks such as Olympiad mathematics and competitive
programming. While scaling parameters and test-time computation has driven
progress, a key bottleneck is the lack of high-quality training problems:
human-curated datasets are costly and limited, while existing synthetic corpora
are often too easy or narrow. PromptCoT 1.0 showed that injecting rationales
into prompt synthesis increases problem difficulty. Building on this, we
present PromptCoT 2.0, a scalable framework that replaces hand-crafted
heuristics with an expectation-maximization (EM) loop, where rationales are
iteratively refined to guide prompt construction. This produces problems that
are both harder and more diverse than prior corpora. The synthetic prompts
support two post-training regimes: (1) Self-Play, where strong models improve
autonomously via verifiable feedback without stronger teachers; and (2)
Supervised Fine-Tuning (SFT), where weaker models learn from teacher-distilled
traces. Extensive experiments demonstrate the effectiveness of this approach.
In self-play, applying PromptCoT 2.0 to Qwen3-30B-A3B-Thinking-2507 sets new
state-of-the-art results at the 30B scale, with +4.4, +4.8, and +5.3 on AIME
24/25 and HMMT 25, +6.1 and +5.0 on LiveCodeBench v5/v6, and +35 Elo on
Codeforces. In SFT, training Qwen2.5-7B-Instruct solely on synthetic prompts
boosts accuracy to 73.1 (AIME 24), 65.6 (AIME 25), and 53.4 (LiveCodeBench v5),
surpassing models trained on human or hybrid data. Analyses further confirm
that PromptCoT 2.0 yields fundamentally harder and distributionally distinct
problems. These results establish prompt synthesis as a new axis for scaling
reasoning and position PromptCoT 2.0 as a scalable foundation for future
open-source models. The implementation is available at
https://github.com/inclusionAI/PromptCoT.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it focuses on improving reasoning in LLMs through scalable prompt synthesis and self-play mechanisms with verifiable feedback. The iterative refinement of rationales using an expectation-maximization loop aligns closely with the user's interest in autoformalization of chain-of-thought reasoning and verification-based feedback for refinement. Furthermore, the self-play regime and supervised fine-tuning approaches provide valuable insights into methods for detecting errors and improving reasoning correctness. While it does not explicitly use neuro-symbolic approaches or formal methods, the emphasis on reasoning improvement and feedback mechanisms makes it highly relevant.

**Key Connections to Your Query:**
- Iterative refinement of rationales for prompt synthesis
- Self-play mechanisms with verifiable feedback for reasoning improvement
- Supervised fine-tuning using synthetic prompts to enhance reasoning correctness

**Potential Value:**

The researcher can learn about scalable prompt synthesis methods, explore self-play and supervised fine-tuning approaches for reasoning refinement, and adapt the iterative refinement framework for autoformalization and error detection in chain-of-thought reasoning.

---

## Paper 216: UltraHorizon: Benchmarking Agent Capabilities in Ultra Long-Horizon
  Scenarios

**Relevance Score:** 9/10

**Paper ID:** 2509.21766

**Authors:** Haotian Luo, Huaisong Zhang, Xuelin Zhang, Haoyu Wang, Zeyu Qin (and 13 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21766)
- [arXiv](https://arxiv.org/abs/2509.21766)
- [GitHub](https://github.com/StarDewXXX/UltraHorizon) (⭐ 17 stars)

**Abstract:**

Autonomous agents have recently achieved remarkable progress across diverse
domains, yet most evaluations focus on short-horizon, fully observable tasks.
In contrast, many critical real-world tasks, such as large-scale software
development, commercial investment, and scientific discovery, unfold in
long-horizon and partially observable scenarios where success hinges on
sustained reasoning, planning, memory management, and tool use. Existing
benchmarks rarely capture these long-horizon challenges, leaving a gap in
systematic evaluation. To bridge this gap, we introduce UltraHorizon a
novel benchmark that measures the foundational capabilities essential for
complex real-world challenges. We use exploration as a unifying task across
three distinct environments to validate these core competencies. Agents are
designed in long-horizon discovery tasks where they must iteratively uncover
hidden rules through sustained reasoning, planning, memory and tools
management, and interaction with environments. Under the heaviest scale
setting, trajectories average 200k+ tokens and 400+ tool
calls, whereas in standard configurations they still exceed 35k tokens
and involve more than 60 tool calls on average. Our extensive
experiments reveal that LLM-agents consistently underperform in these settings,
whereas human participants achieve higher scores, underscoring a persistent gap
in agents' long-horizon abilities. We also observe that simple scaling fails in
our task. To better illustrate the failure of agents, we conduct an in-depth
analysis of collected trajectories. We identify eight types of errors and
attribute them to two primary causes: in-context locking and functional
fundamental capability gaps.
https://github.com/StarDewXXX/UltraHorizon{Our code will be available
here.}

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a benchmark for evaluating long-horizon reasoning and planning capabilities in autonomous agents. The focus on sustained reasoning, memory management, and tool use directly aligns with the user's interest in verifying and validating reasoning processes. The benchmark's emphasis on uncovering hidden rules and iterative interaction with environments provides a valuable framework for testing logical consistency and detecting errors in chain-of-thought reasoning. Additionally, the observation that simple scaling fails highlights the need for more sophisticated methods, such as neuro-symbolic approaches or formal methods, to address reasoning challenges.

**Key Connections to Your Query:**
- Benchmarking long-horizon reasoning capabilities
- Evaluation of sustained reasoning and planning
- Framework for detecting errors and inconsistencies in reasoning

**Potential Value:**

The researcher can use this benchmark as a testbed for evaluating reasoning correctness and logical consistency in LLMs and autonomous agents. It also provides insights into the limitations of current approaches and the need for advanced methods like neuro-symbolic reasoning or formal verification.

---

## Paper 217: Think-on-Graph 3.0: Efficient and Adaptive LLM Reasoning on
  Heterogeneous Graphs via Multi-Agent Dual-Evolving Context Retrieval

**Relevance Score:** 9/10

**Paper ID:** 2509.21710

**Authors:** Xiaojun Wu, Cehao Yang, Xueyuan Lin, Chengjin Xu, Xuhui Jiang (and 4 more)

**Institutions:** DataArcTech Ltd.

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21710)
- [arXiv](https://arxiv.org/abs/2509.21710)
- [GitHub](https://github.com/DataArcTech/RAG-Factory) (⭐ 67 stars)

**Abstract:**

Retrieval-Augmented Generation (RAG) and Graph-based RAG has become the
important paradigm for enhancing Large Language Models (LLMs) with external
knowledge. However, existing approaches face a fundamental trade-off. While
graph-based methods are inherently dependent on high-quality graph structures,
they face significant practical constraints: manually constructed knowledge
graphs are prohibitively expensive to scale, while automatically extracted
graphs from corpora are limited by the performance of the underlying LLM
extractors, especially when using smaller, local-deployed models. This paper
presents Think-on-Graph 3.0 (ToG-3), a novel framework that introduces
Multi-Agent Context Evolution and Retrieval (MACER) mechanism to overcome these
limitations. Our core innovation is the dynamic construction and refinement of
a Chunk-Triplets-Community heterogeneous graph index, which pioneeringly
incorporates a dual-evolution mechanism of Evolving Query and Evolving
Sub-Graph for precise evidence retrieval. This approach addresses a critical
limitation of prior Graph-based RAG methods, which typically construct a static
graph index in a single pass without adapting to the actual query. A
multi-agent system, comprising Constructor, Retriever, Reflector, and Responser
agents, collaboratively engages in an iterative process of evidence retrieval,
answer generation, sufficiency reflection, and, crucially, evolving query and
subgraph. This dual-evolving multi-agent system allows ToG-3 to adaptively
build a targeted graph index during reasoning, mitigating the inherent
drawbacks of static, one-time graph construction and enabling deep, precise
reasoning even with lightweight LLMs. Extensive experiments demonstrate that
ToG-3 outperforms compared baselines on both deep and broad reasoning
benchmarks, and ablation studies confirm the efficacy of the components of
MACER framework.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses reasoning in LLMs through a multi-agent system and graph-based retrieval-augmented generation. The iterative process of evidence retrieval, sufficiency reflection, and query refinement aligns closely with the user's interest in reasoning validation and logical consistency checks. The dynamic construction and refinement of graph indices could inspire new approaches to formal methods and neuro-symbolic reasoning validation. The multi-agent collaboration framework is particularly valuable for detecting errors or invalid steps in reasoning processes.

**Key Connections to Your Query:**
- Multi-agent system for reasoning validation
- Iterative evidence retrieval and sufficiency reflection
- Dynamic graph construction for adaptive reasoning

**Potential Value:**

The researcher can gain insights into multi-agent systems for reasoning validation, adaptive graph-based methods, and iterative refinement processes that align with neuro-symbolic approaches and formal methods.

---

## Paper 218: RLBFF: Binary Flexible Feedback to bridge between Human Feedback &
  Verifiable Rewards

**Relevance Score:** 9/10

**Paper ID:** 2509.21319

**Authors:** Zhilin Wang, Jiaqi Zeng, Olivier Delalleau, Ellie Evans, Daniel Egert (and 4 more)

**Institutions:** NVIDIA

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.21319)
- [arXiv](https://arxiv.org/abs/2509.21319)

**Abstract:**

Reinforcement Learning with Human Feedback (RLHF) and Reinforcement Learning
with Verifiable Rewards (RLVR) are the main RL paradigms used in LLM
post-training, each offering distinct advantages. However, RLHF struggles with
interpretability and reward hacking because it relies on human judgments that
usually lack explicit criteria, whereas RLVR is limited in scope by its focus
on correctness-based verifiers. We propose Reinforcement Learning with Binary
Flexible Feedback (RLBFF), which combines the versatility of human-driven
preferences with the precision of rule-based verification, enabling reward
models to capture nuanced aspects of response quality beyond mere correctness.
RLBFF extracts principles that can be answered in a binary fashion (e.g.
accuracy of information: yes, or code readability: no) from natural language
feedback. Such principles can then be used to ground Reward Model training as
an entailment task (response satisfies or does not satisfy an arbitrary
principle). We show that Reward Models trained in this manner can outperform
Bradley-Terry models when matched for data and achieve top performance on
RM-Bench (86.2%) and JudgeBench (81.4%, #1 on leaderboard as of September 24,
2025). Additionally, users can specify principles of interest at inference time
to customize the focus of our reward models, in contrast to Bradley-Terry
models. Finally, we present a fully open source recipe (including data) to
align Qwen3-32B using RLBFF and our Reward Model, to match or exceed the
performance of o3-mini and DeepSeek R1 on general alignment benchmarks of
MT-Bench, WildBench, and Arena Hard v2 (at <5% of the inference cost).

### 🎯 Relevance Analysis

**Reasoning:**

RLBFF directly addresses key aspects of the user's query, such as reinforcement learning with verifiable rewards, logical correctness, and groundedness. The paper introduces a novel framework that combines human-driven preferences with rule-based verification, enabling nuanced evaluation of response quality. This approach aligns with the user's interest in metrics for reasoning correctness and verification-based feedback. The entailment task for grounding reward models is particularly relevant for detecting errors and invalid steps in reasoning. Additionally, the open-source recipe for aligning LLMs provides practical value for implementing and testing these methods.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards
- Metrics for reasoning correctness and groundedness
- Verification-based feedback mechanisms

**Potential Value:**

The researcher can gain critical insights into combining human feedback with rule-based verification for nuanced reasoning evaluation. The entailment task methodology and open-source recipe offer practical tools for implementing and testing reasoning correctness metrics in LLMs and autonomous agents.

---

## Paper 219: Instruction-Following Evaluation in Function Calling for Large Language
  Models

**Relevance Score:** 9/10

**Paper ID:** 2509.18420

**Authors:** Nikolai Skripko

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.18420)
- [arXiv](https://arxiv.org/abs/2509.18420)
- [GitHub](https://github.com/Skripkon/IFEval-FC) (⭐ 2 stars)

**Abstract:**

Function calling is a core capability of large language models, essential for
AI agents. Existing benchmarks such as the Berkeley Function Calling
Leaderboard (BFCL), tau^2-Bench (arXiv:2506.07982), and ACEBench
(arXiv:2501.12851) evaluate argument correctness but do not test adherence to
format instructions embedded in parameter descriptions, such as enclosing
values in double quotes or using ISO date formats.
  We introduce IFEval-FC, a benchmark inspired by IFEval (arXiv:2311.07911)
that assesses precise instruction following in function calling. IFEval-FC
encodes verifiable formats directly within JSON schema descriptions, for
example specifying that a value must not contain punctuation. It includes 750
test cases, each consisting of a function with an embedded format for one of
its input parameters and a corresponding user query. Evaluation is fully
algorithmic, ensuring objectivity, reproducibility, and scalability.
  Our results show that even state-of-the-art proprietary models, including
GPT-5 and Claude 4.1 Opus, frequently fail to follow basic formatting rules,
highlighting a practical limitation for real-world agent systems. The complete
codebase and data are publicly available at
https://github.com/Skripkon/IFEval-FC.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses instruction-following evaluation in function calling for LLMs, which is closely related to verifying reasoning correctness and adherence to logical rules. The benchmark introduced (IFEval-FC) tests precise instruction following, including adherence to embedded formats, which aligns with the user's interest in metrics for logical correctness and faithfulness. The paper highlights limitations in state-of-the-art models and provides a scalable evaluation framework, which could be adapted for broader reasoning validation tasks. Additionally, the algorithmic evaluation ensures objectivity and reproducibility, which are critical for formal methods and logical consistency checks.

**Key Connections to Your Query:**
- Evaluation of instruction-following and logical correctness
- Scalable and objective benchmarking framework
- Insights into limitations of current LLMs in reasoning tasks

**Potential Value:**

The researcher can leverage the benchmark methodology and insights into instruction-following evaluation to develop automated metrics for reasoning correctness and logical consistency. The paper also highlights practical challenges in reasoning validation that could inform further research.

---

## Paper 220: Democratizing AI scientists using ToolUniverse

**Relevance Score:** 9/10

**Paper ID:** 2509.23426

**Authors:** Shanghua Gao, Richard Zhu, Pengwei Sui, Zhenglun Kong, Sufian Aldogom (and 6 more)

**Institutions:** Harvard University

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.23426)
- [arXiv](https://arxiv.org/abs/2509.23426)
- [GitHub](https://github.com/mims-harvard/ToolUniverse) (⭐ 810 stars)

**Abstract:**

AI scientists are emerging computational systems that serve as collaborative
partners in discovery. These systems remain difficult to build because they are
bespoke, tied to rigid workflows, and lack shared environments that unify
tools, data, and analyses into a common ecosystem. In omics, unified ecosystems
have transformed research by enabling interoperability, reuse, and
community-driven development; AI scientists require comparable infrastructure.
We present ToolUniverse, an ecosystem for building AI scientists from any
language or reasoning model, whether open or closed. TOOLUNIVERSE standardizes
how AI scientists identify and call tools, integrating more than 600 machine
learning models, datasets, APIs, and scientific packages for data analysis,
knowledge retrieval, and experimental design. It automatically refines tool
interfaces for correct use by AI scientists, creates new tools from natural
language descriptions, iteratively optimizes tool specifications, and composes
tools into agentic workflows. In a case study of hypercholesterolemia,
ToolUniverse was used to create an AI scientist to identify a potent analog of
a drug with favorable predicted properties. The open-source ToolUniverse is
available at https://aiscientist.tools.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces ToolUniverse, an ecosystem for building AI scientists that integrate tools, models, and workflows for reasoning and analysis. The ability to refine tool interfaces, optimize specifications, and compose agentic workflows aligns closely with the user's interest in verification-based feedback, self-reflection, and refinement in autonomous agents. The case study demonstrates the practical application of reasoning and decision-making in scientific discovery, which could provide critical insights into building systems for reasoning correctness and groundedness.

**Key Connections to Your Query:**
- Integration of tools and workflows
- Optimization of tool specifications
- Agentic workflows for reasoning

**Potential Value:**

The researcher can gain valuable insights into building ecosystems for reasoning validation and refinement, leveraging ToolUniverse's approach to tool integration and optimization. The paper's emphasis on iterative improvement and practical application could inspire frameworks for detecting errors and refining reasoning processes in LLMs and autonomous agents.

---

## Paper 221: From f(x) and g(x) to f(g(x)): LLMs Learn New Skills in RL by
  Composing Old Ones

**Relevance Score:** 9/10

**Paper ID:** 2509.25123

**Authors:** Lifan Yuan, Weize Chen, Yuchen Zhang, Ganqu Cui, Hanbin Wang (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25123)
- [arXiv](https://arxiv.org/abs/2509.25123)
- [GitHub](https://github.com/PRIME-RL/RL-Compositionality) (⭐ 56 stars)

**Abstract:**

Does RL teach LLMs genuinely new skills, or does it merely activate existing
ones? This question lies at the core of ongoing debates about the role of RL in
LLM post-training. On one side, strong empirical results can be achieved with
RL even without preceding supervised finetuning; on the other, critics argue
that RL contributes little beyond reweighting existing reasoning strategies.
This work provides concrete evidence that LLMs can acquire genuinely new skills
during RL by composing existing ones, mirroring one of the central mechanisms
by which humans acquire new cognitive skills. To mitigate data contamination
and other confounding factors, and to allow precise control over task
complexity, we develop a synthetic framework for our investigation.
Specifically, we define a skill as the ability to infer the output of a string
transformation function f(x) given x. When an LLM has already learned f and g
prior to RL, our experiments reveal that RL enables it to learn unseen
compositions of them h(x)=g(f(x)). Further, this compositional ability
generalizes to more difficult problems such as compositions of >2 functions
unseen during RL training. Surprisingly, our experiments show that
compositional skill acquired on a source task transfers to a different target
task. This transfer happens even without compositional training on the target,
requiring only prior knowledge of the target's atomic skills. Our qualitative
analysis shows that RL fundamentally changes the reasoning behaviors of the
models. In contrast, next-token training with the same data yields none of
these findings. Our systematic experiments provide fresh insights into LLM
learning, suggesting the value of first building base models with basic skills,
then using RL to incentivize advanced, generalizable skills for complex
problems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it investigates how reinforcement learning enables LLMs to acquire new compositional reasoning skills by combining existing ones. The focus on compositional reasoning and skill transfer aligns directly with the user's interest in reasoning correctness, verification-based feedback, and refinement. The synthetic framework for precise control over task complexity and the experiments on compositional skill transfer provide valuable insights into detecting errors and invalid steps in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Compositional reasoning and skill transfer
- Reinforcement learning for acquiring new reasoning skills
- Synthetic framework for controlled reasoning experiments

**Potential Value:**

The researcher can learn how compositional reasoning can be enhanced through reinforcement learning, explore methods for skill transfer, and adapt the synthetic framework for controlled experiments on reasoning correctness and error detection.

---

## Paper 222: WirelessMathLM: Teaching Mathematical Reasoning for LLMs in Wireless
  Communications with Reinforcement Learning

**Relevance Score:** 9/10

**Paper ID:** 2509.23219

**Authors:** Xin Li, Mengbing Liu, Yiyang Zhu, Wenhe Zhang, Li Wei (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.23219)
- [arXiv](https://arxiv.org/abs/2509.23219)

**Abstract:**

Large language models (LLMs) excel at general mathematical reasoning but fail
catastrophically on specialized technical mathematics. In wireless
communications, where problems require precise manipulation of
information-theoretic bounds, optimization constraints, and signal processing
formulations, even state-of-the-art models struggle to achieve competent
performance. We present WirelessMathLM, demonstrating that compact models
(0.5B-7B parameters) can match or exceed much larger models through
domain-specific reinforcement learning with verifiable rewards. Our key insight
is that wireless mathematics problems possess a unique property--verifiable
correctness--that enables effective reinforcement learning without human
feedback. We construct WirelessMathBench-XL, a comprehensive benchmark of 4,027
problems from 970 papers. Using Group Relative Policy Optimization (GRPO) with
binary verification rewards, we train models directly from base checkpoints
without supervised warm-start. Our 7B model achieves 39.5% accuracy on
WirelessMathBench-XL, approaching GPT-4o (40.4%) while using about 100 times
fewer parameters than DeepSeek-R1 (671B, 57.4%). Remarkably, GRPO training
nearly doubles performance across all model scales (0.5B +11%, 3B +103%, 7B
+81%), with positive transfer to general mathematics benchmarks--our models
gain +8.4 points on average across MATH, Minerva-Math, OlympiadBench, AMC, and
AIME without any training on these tasks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning validation in a specialized domain (wireless communications) using reinforcement learning with verifiable rewards. The concept of 'verifiable correctness' is highly relevant to the query, as it aligns with the need for formal methods and logical consistency checks in reasoning verification. The use of Group Relative Policy Optimization (GRPO) and binary verification rewards provides a concrete methodology for detecting errors and refining reasoning processes. Additionally, the positive transfer of improvements to general mathematics benchmarks suggests that the methods could be generalized to broader reasoning tasks.

**Key Connections to Your Query:**
- Use of verifiable correctness for reasoning validation
- Application of reinforcement learning to refine reasoning processes
- Potential transferability of methods to general reasoning tasks

**Potential Value:**

The researcher could leverage GRPO and binary verification rewards to design frameworks for detecting errors and invalid steps in chain-of-thought reasoning, and explore the scalability of these methods to broader domains.

---

## Paper 223: Where LLM Agents Fail and How They can Learn From Failures

**Relevance Score:** 9/10

**Paper ID:** 2509.25370

**Authors:** Kunlun Zhu, Zijia Liu, Bingxuan Li, Muxin Tian, Yingxuan Yang (and 13 more)

**Institutions:** University of Illinois at Urbana-Champaign

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.25370)
- [arXiv](https://arxiv.org/abs/2509.25370)
- [GitHub](https://github.com/ulab-uiuc/AgentDebug) (⭐ 63 stars)

**Abstract:**

Large Language Model (LLM) agents, which integrate planning, memory,
reflection, and tool-use modules, have shown promise in solving complex,
multi-step tasks. Yet their sophisticated architectures amplify vulnerability
to cascading failures, where a single root-cause error propagates through
subsequent decisions, leading to task failure. Current systems lack a framework
that can comprehensively understand agent error in a modular and systemic way,
and therefore fail to detect these errors accordingly. We address this gap with
three contributions. First, we introduce the AgentErrorTaxonomy, a modular
classification of failure modes spanning memory, reflection, planning, action,
and system-level operations. Second, we construct AgentErrorBench, the first
dataset of systematically annotated failure trajectories from ALFWorld, GAIA,
and WebShop, grounding error analysis in real-world agent rollouts. Third, we
propose AgentDebug, a debugging framework that isolates root-cause failures and
provides corrective feedback, enabling agents to recover and iteratively
improve. Experiments on AgentErrorBench show that AgentDebug achieves 24%
higher all-correct accuracy and 17% higher step accuracy compared to the
strongest baseline. Beyond detection, the targeted feedback generated by
AgentDebug enables LLM agents to iteratively recover from failures, yielding up
to 26% relative improvements in task success across ALFWorld, GAIA, and
WebShop. These results establish principled debugging as a pathway to more
reliable and adaptive LLM agents. The code and data will be available at
https://github.com/ulab-uiuc/AgentDebug

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses failure detection and recovery in LLM agents, which is a key aspect of the query. The introduction of AgentErrorTaxonomy provides a modular framework for classifying failure modes, which aligns with the need for metrics for reasoning correctness and error detection. The AgentDebug framework for isolating root-cause failures and providing corrective feedback is particularly valuable for verification-based feedback and refinement. Additionally, the systematic dataset (AgentErrorBench) for annotated failure trajectories could be used to benchmark reasoning validation methods.

**Key Connections to Your Query:**
- AgentErrorTaxonomy for modular classification of failure modes
- AgentDebug framework for failure isolation and corrective feedback
- AgentErrorBench dataset for benchmarking reasoning validation

**Potential Value:**

The researcher can leverage the taxonomy and debugging framework to design modular reasoning validation systems and explore corrective feedback mechanisms for iterative refinement.

---

## Paper 224: SCI-Verifier: Scientific Verifier with Thinking

**Relevance Score:** 9/10

**Paper ID:** 2509.24285

**Authors:** Shenghe Zheng, Chenyu Huang, Fangchen Yu, Junchi Yao, Jingqi Ye (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.24285)
- [arXiv](https://arxiv.org/abs/2509.24285)
- [GitHub](https://github.com/Zhengsh123/SCI-Verifier) (⭐ 6 stars)

**Abstract:**

As large language models (LLMs) are increasingly applied to scientific
reasoning, the complexity of answer formats and the diversity of equivalent
expressions make answer verification a critical yet challenging task. Existing
verification studies in scientific domains suffer from two major limitations:
(a) the absence of systematic evaluation standards and insufficient
disciplinary coverage, which hinders their comprehensive assessment; and (b)
heavy reliance on cumbersome rule design or prompt engineering, which reduces
their effectiveness in complex reasoning scenarios or limits their
cross-disciplinary generalization. To address these challenges, we propose
solutions at both the data and model levels. On the data side, we construct
SCI-VerifyBench, a cross-disciplinary benchmark covering mathematics, physics,
biology, chemistry, and general scientific QA. The benchmark is built from real
LLM responses and enhanced with domain-specific equivalence transformations
that generate challenging and realistic data. Model-based and expert
annotations ensure both quality and diversity, enabling rigorous evaluation of
verification ability. On the model side, we emphasize the importance of
reasoning for verification and introduce SCI-Verifier, a unified
reasoning-augmented verifier for scientific domains. Through post-training,
SCI-Verifier demonstrates strong logical reasoning and equivalence judgment
capabilities while maintaining concise and stable outputs. Together,
SCI-VerifyBench and SCI-Verifier provide a principled framework for scientific
verification, offering both systematic evaluation and practical pathways to
enhance the reliability and applicability of LLMs in scientific domains.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the verification of reasoning in LLMs, particularly in scientific domains. It introduces SCI-Verifier, a reasoning-augmented verifier, and SCI-VerifyBench, a benchmark designed to evaluate verification ability across disciplines. The focus on logical reasoning, equivalence judgment, and systematic evaluation aligns closely with the user's query on metrics for reasoning correctness, logical consistency checks, and verification-based feedback. The paper also emphasizes post-training methods to enhance reasoning capabilities, which could be adapted for broader applications in reasoning validation.

**Key Connections to Your Query:**
- Reasoning-augmented verifier
- Cross-disciplinary benchmark for verification
- Logical reasoning and equivalence judgment

**Potential Value:**

The researcher can leverage SCI-Verifier and SCI-VerifyBench to develop systematic methods for evaluating reasoning correctness, logical consistency, and groundedness in LLMs. The paper provides valuable insights into designing verification systems and benchmarks for reasoning validation.

---

## Paper 225: AceSearcher: Bootstrapping Reasoning and Search for LLMs via Reinforced
  Self-Play

**Relevance Score:** 9/10

**Paper ID:** 2509.24193

**Authors:** Ran Xu, Yuchen Zhuang, Zihan Dong, Jonathan Wang, Yue Yu (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.24193)
- [arXiv](https://arxiv.org/abs/2509.24193)
- [GitHub](https://github.com/ritaranx/AceSearcher) (⭐ 22 stars)

**Abstract:**

Search-augmented LLMs often struggle with complex reasoning tasks due to
ineffective multi-hop retrieval and limited reasoning ability. We propose
AceSearcher, a cooperative self-play framework that trains a single large
language model (LLM) to alternate between two roles: a decomposer that breaks
down complex queries and a solver that integrates retrieved contexts for answer
generation. AceSearcher couples supervised fine-tuning on a diverse mixture of
search, reasoning, and decomposition tasks with reinforcement fine-tuning
optimized for final answer accuracy, eliminating the need for intermediate
annotations. Extensive experiments on three reasoning-intensive tasks across 10
datasets show that AceSearcher outperforms state-of-the-art baselines,
achieving an average exact match improvement of 7.6%. Remarkably, on
document-level finance reasoning tasks, AceSearcher-32B matches the performance
of the DeepSeek-V3 model using less than 5% of its parameters. Even at smaller
scales (1.5B and 8B), AceSearcher often surpasses existing search-augmented
LLMs with up to 9x more parameters, highlighting its exceptional efficiency and
effectiveness in tackling complex reasoning tasks. Our code will be published
at https://github.com/ritaranx/AceSearcher and
https://huggingface.co/AceSearcher.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning and search augmentation in LLMs through a cooperative self-play framework. The decomposition of complex queries and integration of retrieved contexts aligns closely with the user's interest in verifying and validating reasoning processes. The reinforcement fine-tuning approach for optimizing answer accuracy and eliminating intermediate annotations offers valuable insights into improving reasoning correctness and self-reflection mechanisms in LLMs.

**Key Connections to Your Query:**
- Cooperative self-play framework for reasoning
- Decomposition of queries and integration of contexts
- Reinforcement fine-tuning for optimizing reasoning accuracy

**Potential Value:**

The researcher can leverage the self-play framework and reinforcement fine-tuning techniques to enhance reasoning verification and validation in LLMs, as well as explore decomposition strategies for error detection and refinement in chain-of-thought reasoning.

---

## Paper 226: MathBode: Frequency-Domain Fingerprints of LLM Mathematical Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2509.23143

**Authors:** Charles L. Wang

**Institutions:** AI Metrology Lab

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.23143)
- [arXiv](https://arxiv.org/abs/2509.23143)
- [GitHub](https://github.com/charleslwang/MathBode-Eval) (⭐ 0 stars)

**Abstract:**

This paper presents MathBode, a dynamic diagnostic for mathematical reasoning
in large language models (LLMs). Instead of one-shot accuracy, MathBode treats
each parametric problem as a system: we drive a single parameter sinusoidally
and fit first-harmonic responses of model outputs and exact solutions. This
yields interpretable, frequency-resolved metrics -- gain (amplitude tracking)
and phase (lag) -- that form Bode-style fingerprints. Across five closed-form
families (linear solve, ratio/saturation, compound interest, 2x2 linear
systems, similar triangles), the diagnostic surfaces systematic low-pass
behavior and growing phase lag that accuracy alone obscures. We compare several
models against a symbolic baseline that calibrates the instrument (G approx
1, phi approx 0). Results separate frontier from mid-tier models on
dynamics, providing a compact, reproducible protocol that complements standard
benchmarks with actionable measurements of reasoning fidelity and consistency.
We open-source the dataset and code to enable further research and adoption.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the evaluation of mathematical reasoning in LLMs using dynamic diagnostics. The proposed MathBode framework introduces frequency-domain metrics (gain and phase) to assess reasoning fidelity and consistency, which aligns closely with the user's query on metrics for reasoning correctness and logical consistency checks. The methodology provides actionable measurements of reasoning fidelity, which could be adapted for broader reasoning tasks beyond mathematics. Additionally, the open-source dataset and code offer practical tools for further exploration.

**Key Connections to Your Query:**
- Metrics for reasoning fidelity and consistency
- Dynamic diagnostics for logical correctness
- Open-source tools for evaluation

**Potential Value:**

The researcher can leverage the MathBode framework to design metrics and protocols for evaluating reasoning correctness and logical consistency in LLMs and autonomous agents. The frequency-domain approach could inspire novel methods for detecting errors or invalid steps in chain-of-thought reasoning.

---

## Paper 227: Generalized Correctness Models: Learning Calibrated and Model-Agnostic
  Correctness Predictors from Historical Patterns

**Relevance Score:** 9/10

**Paper ID:** 2509.24988

**Authors:** Hanqi Xiao, Vaidehi Patil, Hyunji Lee, Elias Stengel-Eskin, Mohit Bansal

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2509.24988)
- [arXiv](https://arxiv.org/abs/2509.24988)

**Abstract:**

Generating accurate and calibrated confidence estimates is critical for
deploying LLMs in high-stakes or user-facing applications, and remains an open
challenge. Prior research has often framed confidence as a problem of eliciting
a model's "self-knowledge", i.e., the ability of an LLM to judge whether its
own answers are correct; this approach implicitly assumes that there is some
privileged information about the answer's correctness that is accessible to the
model itself. However, our experiments reveal that an LLM attempting to predict
the correctness of its own outputs generally performs no better than an
unrelated LLM. Moreover, we hypothesize that a key factor in building a
"Correctness Model" (CM) is exposure to a target model's historical
predictions. We propose multiple methods to inject this historical correctness
information, creating a Generalized Correctness Model (GCM). We first show that
GCMs can be trained on the correctness data from many LLMs and learn patterns
for correctness prediction applicable across datasets and models. We then use
CMs as a lens for studying the source of correctness prediction ability and its
generalization, systematically controlling their training data and finding that
answer phrasing is a strong predictor for correctness. We further explore
alternative methods of injecting history without training an LLM, finding that
including history as in-context examples can help improve correctness
prediction, and post-hoc calibration can provide complementary reductions in
calibration error. We evaluate GCMs based on Qwen3-8B across 5 model families
and the MMLU and TriviaQA datasets, as well as on a downstream selective
prediction task, finding that reliable LLM confidence estimation is a
generalizable and model-agnostic skill learned by systematically encoding
correctness history rather than a model-specific skill reliant on
self-introspection.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the challenge of predicting correctness in LLMs, which aligns closely with the user's query. The proposed Generalized Correctness Model (GCM) and methods for calibrated correctness prediction offer valuable insights into metrics for reasoning correctness and faithfulness. The exploration of historical correctness data and answer phrasing as predictors could inspire approaches for detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning. Additionally, the use of post-hoc calibration and in-context examples provides practical techniques that could be adapted for verification-based feedback and self-reflection in autonomous agents.

**Key Connections to Your Query:**
- Correctness prediction in LLMs
- Historical correctness data
- Post-hoc calibration

**Potential Value:**

The researcher can gain critical insights into designing metrics for reasoning correctness, leveraging historical data for validation, and improving logical consistency in LLM outputs.

---

## Paper 228: Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving

**Relevance Score:** 9/10

**Paper ID:** 2507.23726

**Authors:** Luoxin Chen, Jinming Gu, Liankai Huang, Wenhao Huang, Zhicheng Jiang (and 31 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2507.23726)
- [arXiv](https://arxiv.org/abs/2507.23726)
- [GitHub](https://github.com/ByteDance-Seed/Seed-Prover) (⭐ 395 stars)

**Abstract:**

LLMs have demonstrated strong mathematical reasoning abilities by leveraging
reinforcement learning with long chain-of-thought, yet they continue to
struggle with theorem proving due to the lack of clear supervision signals when
solely using natural language. Dedicated domain-specific languages like Lean
provide clear supervision via formal verification of proofs, enabling effective
training through reinforcement learning. In this work, we propose
Seed-Prover, a lemma-style whole-proof reasoning model. Seed-Prover
can iteratively refine its proof based on Lean feedback, proved lemmas, and
self-summarization. To solve IMO-level contest problems, we design three
test-time inference strategies that enable both deep and broad reasoning.
Seed-Prover proves 78.1% of formalized past IMO problems, saturates MiniF2F,
and achieves over 50\% on PutnamBench, outperforming the previous
state-of-the-art by a large margin. To address the lack of geometry support in
Lean, we introduce a geometry reasoning engine Seed-Geometry, which
outperforms previous formal geometry engines. We use these two systems to
participate in IMO 2025 and fully prove 5 out of 6 problems. This work
represents a significant advancement in automated mathematical reasoning,
demonstrating the effectiveness of formal verification with long
chain-of-thought reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses automated theorem proving using formal methods, reinforcement learning, and chain-of-thought reasoning. It introduces Seed-Prover, which iteratively refines proofs based on formal feedback, aligning closely with the user's interest in verification-based feedback, logical consistency checks, and theorem provers. The use of Lean for formal verification and the introduction of geometry reasoning engines provide valuable insights into integrating formal methods with reasoning tasks.

**Key Connections to Your Query:**
- Formal verification of reasoning
- Iterative refinement based on feedback
- Chain-of-thought reasoning in formal domains

**Potential Value:**

The researcher can gain critical insights into leveraging formal verification, theorem provers, and feedback-driven refinement for reasoning validation in LLMs and autonomous agents.

---

## Paper 229: TARS: MinMax Token-Adaptive Preference Strategy for Hallucination
  Reduction in MLLMs

**Relevance Score:** 9/10

**Paper ID:** 2507.21584

**Authors:** Kejia Zhang, Keda Tao, Zhiming Luo, Chang Liu, Jiasheng Tang (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2507.21584)
- [arXiv](https://arxiv.org/abs/2507.21584)
- [GitHub](https://github.com/KejiaZhang-Robust/TARS) (⭐ 23 stars)

**Abstract:**

Multimodal large language models (MLLMs) enable vision-language reasoning,
yet often generate plausible outputs that are factually incorrect or visually
ungrounded, thereby compromising their reliability. Direct preference
optimization (DPO) is a common strategy for correcting hallucinations by
aligning model outputs with human preferences. Existing DPO strategies
typically treat hallucination-related preferences as fixed targets, relying on
static supervision signals during training. This approach tends to overfit to
superficial linguistic cues in preference data, leading to distributional
rigidity and spurious correlations that impair grounding in causally relevant
visual information. To overcome this limitation, we propose TARS, a
token-adaptive preference strategy that reformulates DPO as a min-max
optimization problem. TARS maximizes token-level distributional shifts under
semantic constraints to simulate alignment uncertainty, and simultaneously
minimizes the expected preference loss under these controlled perturbations.
This joint objective preserves causal grounding while mitigating overfitting to
preference patterns, thereby reducing hallucinations in multimodal reasoning.
We evaluate TARS on multiple hallucination benchmarks and find consistently
strong performance. Using only 4.8k preference samples and no expert feedback,
TARS reduces hallucination rates from 26.4% to 13.2% and decreases cognition
value from 2.5 to 0.4. It outperforms standard DPO and matches GPT-4o on
several key metrics.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses hallucination reduction in multimodal large language models (MLLMs), which is a key aspect of the user's query regarding detecting errors and invalid steps in reasoning. The proposed TARS framework introduces token-adaptive preference strategies and min-max optimization to mitigate hallucinations, aligning closely with the user's interest in verification-based feedback and metrics for reasoning correctness. The methodological approach of reformulating preference optimization and leveraging semantic constraints provides valuable insights for improving logical consistency and groundedness in reasoning tasks.

**Key Connections to Your Query:**
- Hallucination reduction techniques relevant to reasoning validation
- Token-adaptive preference strategies for improving logical consistency
- Semantic constraints and optimization methods applicable to reasoning correctness

**Potential Value:**

The researcher can learn from the TARS framework to develop metrics and strategies for detecting errors and improving logical consistency in chain-of-thought reasoning for LLMs and autonomous agents.

---

## Paper 230: Cognitive Kernel-Pro: A Framework for Deep Research Agents and Agent
  Foundation Models Training

**Relevance Score:** 9/10

**Paper ID:** 2508.00414

**Authors:** Tianqing Fang, Zhisong Zhang, Xiaoyang Wang, Rui Wang, Can Qin (and 8 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.00414)
- [arXiv](https://arxiv.org/abs/2508.00414)
- [GitHub](https://github.com/Tencent/CognitiveKernel-Pro) (⭐ 485 stars)

**Abstract:**

General AI Agents are increasingly recognized as foundational frameworks for
the next generation of artificial intelligence, enabling complex reasoning, web
interaction, coding, and autonomous research capabilities. However, current
agent systems are either closed-source or heavily reliant on a variety of paid
APIs and proprietary tools, limiting accessibility and reproducibility for the
research community. In this work, we present Cognitive Kernel-Pro, a
fully open-source and (to the maximum extent) free multi-module agent framework
designed to democratize the development and evaluation of advanced AI agents.
Within Cognitive Kernel-Pro, we systematically investigate the curation of
high-quality training data for Agent Foundation Models, focusing on the
construction of queries, trajectories, and verifiable answers across four key
domains: web, file, code, and general reasoning. Furthermore, we explore novel
strategies for agent test-time reflection and voting to enhance agent
robustness and performance. We evaluate Cognitive Kernel-Pro on GAIA, achieving
state-of-the-art results among open-source and free agents. Notably, our
8B-parameter open-source model surpasses previous leading systems such as
WebDancer and WebSailor, establishing a new performance standard for
accessible, high-capability AI agents. Code is available at
https://github.com/Tencent/CognitiveKernel-Pro

### 🎯 Relevance Analysis

**Reasoning:**

The paper is highly relevant as it directly addresses the development and evaluation of AI agents with reasoning capabilities, including test-time reflection and voting strategies to enhance robustness and performance. These strategies align closely with the user's query on verification-based feedback for self-reflection and refinement. Additionally, the focus on constructing verifiable answers and trajectories provides valuable insights into metrics for reasoning correctness and groundedness. The open-source framework and its emphasis on democratizing agent development further enhance its applicability for research into logical correctness and error detection in reasoning.

**Key Connections to Your Query:**
- Test-time reflection and voting strategies for robustness
- Construction of verifiable answers and trajectories
- Metrics for reasoning correctness and groundedness

**Potential Value:**

The researcher can gain critical insights into methods for reasoning verification, self-reflection, and refinement, as well as practical approaches for developing robust autonomous agents with logical correctness and error detection capabilities.

---

## Paper 231: RoboMemory: A Brain-inspired Multi-memory Agentic Framework for Lifelong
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

This paper is highly relevant as it addresses lifelong learning, memory consistency, and closed-loop planning in physical embodied systems, which align closely with the query's focus on reasoning validation and refinement. The integration of cognitive neuroscience-inspired modules (e.g., dynamic Knowledge Graph, episodic and semantic memory systems) provides a strong foundation for exploring neuro-symbolic approaches and verification-based feedback mechanisms. The emphasis on mitigating infinite loops and enhancing memory consistency directly relates to logical correctness and decision-making validation.

**Key Connections to Your Query:**
- Cognitive neuroscience-inspired framework for reasoning validation
- Dynamic Knowledge Graph for memory consistency
- Closed-loop planning for logical correctness

**Potential Value:**

The researcher can leverage the framework's modular design and memory consistency mechanisms to develop neuro-symbolic approaches for reasoning validation and self-reflection in LLMs and autonomous agents.

---

## Paper 232: CompassVerifier: A Unified and Robust Verifier for LLMs Evaluation and
  Outcome Reward

**Relevance Score:** 9/10

**Paper ID:** 2508.03686

**Authors:** Shudong Liu, Hongwei Liu, Junnan Liu, Linchen Xiao, Songyang Gao (and 6 more)

**Institutions:** OpenCompass

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.03686)
- [arXiv](https://arxiv.org/abs/2508.03686)
- [GitHub](https://github.com/open-compass/CompassVerifier) (⭐ 61 stars)

**Abstract:**

Answer verification is crucial not only for evaluating large language models
(LLMs) by matching their unstructured outputs against standard answers, but
also serves as the reward model to guide LLM optimization. Most evaluation
frameworks rely on regularized matching or employ general LLMs for answer
verification, which demands extensive, repetitive customization for regex rules
or evaluation prompts. Two fundamental limitations persist in current
methodologies: 1) the absence of comprehensive benchmarks that systematically
evaluate verification capabilities across different LLMs; and 2) the nascent
stage of verifier development, where existing approaches lack both the
robustness to handle complex edge cases and the generalizability across
different domains. In this work, we develop CompassVerifier, an accurate and
robust lightweight verifier model for evaluation and outcome reward. It
demonstrates multi-domain competency spanning math, knowledge, and diverse
reasoning tasks, with the capability to process various answer types, including
multi-subproblems, formulas, and sequence answers, while effectively
identifying abnormal/invalid responses. We introduce VerifierBench benchmark
comprising model outputs collected from multiple data sources, augmented
through manual analysis of metaerror patterns to enhance CompassVerifier. We
anticipate that CompassVerifier and VerifierBench will facilitate answer
verification, evaluation protocols, and reinforcement learning research. Code
and dataset are available at https://github.com/open-compass/CompassVerifier.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses answer verification for LLMs, which is a core aspect of the user's query. CompassVerifier introduces a robust verifier model capable of handling multi-domain reasoning tasks, identifying invalid responses, and processing complex answer types. The development of VerifierBench and the focus on systematic evaluation of verification capabilities align closely with the user's interest in metrics for reasoning correctness, logical consistency checks, and verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Answer verification for LLMs
- Evaluation protocols for reasoning correctness
- Robustness and generalizability in verification

**Potential Value:**

The researcher can gain critical insights into designing verification frameworks, benchmarks for reasoning evaluation, and methods for detecting invalid or abnormal reasoning steps in LLM outputs.

---

## Paper 233: Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data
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

This paper directly addresses the verification and validation of reasoning in language models through formal methods and self-correction mechanisms. The introduction of verifier-guided self-correction aligns closely with the user's interest in verification-based feedback for self-reflection and refinement. The use of scaffolded data synthesis to train models on increasingly complex tasks is relevant to the user's focus on metrics for reasoning correctness and logical consistency checks. Additionally, the paper's emphasis on theorem proving and leveraging tools like Lean compiler resonates with the user's interest in SMT solvers and theorem provers.

**Key Connections to Your Query:**
- Verifier-guided self-correction for iterative refinement
- Scaffolded data synthesis for mastering complex reasoning tasks
- Use of Lean compiler for formal validation of proofs

**Potential Value:**

The researcher can gain insights into verifier-guided self-correction mechanisms, scaffolded training approaches, and the application of formal theorem proving techniques to validate reasoning in LLMs. This paper provides a strong methodological foundation for exploring neuro-symbolic approaches and formal methods in reasoning verification.

---

## Paper 234: HyCodePolicy: Hybrid Language Controllers for Multimodal Monitoring and
  Decision in Embodied Agents

**Relevance Score:** 9/10

**Paper ID:** 2508.02629

**Authors:** Yibin Liu, Zhixuan Liang, Zanxin Chen, Tianxing Chen, Mengkang Hu (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.02629)
- [arXiv](https://arxiv.org/abs/2508.02629)
- [GitHub](https://github.com/RoboTwin-Platform/RoboTwin) (⭐ 1805 stars)

**Abstract:**

Recent advances in multimodal large language models (MLLMs) have enabled
richer perceptual grounding for code policy generation in embodied agents.
However, most existing systems lack effective mechanisms to adaptively monitor
policy execution and repair codes during task completion. In this work, we
introduce HyCodePolicy, a hybrid language-based control framework that
systematically integrates code synthesis, geometric grounding, perceptual
monitoring, and iterative repair into a closed-loop programming cycle for
embodied agents. Technically, given a natural language instruction, our system
first decomposes it into subgoals and generates an initial executable program
grounded in object-centric geometric primitives. The program is then executed
in simulation, while a vision-language model (VLM) observes selected
checkpoints to detect and localize execution failures and infer failure
reasons. By fusing structured execution traces capturing program-level events
with VLM-based perceptual feedback, HyCodePolicy infers failure causes and
repairs programs. This hybrid dual feedback mechanism enables self-correcting
program synthesis with minimal human supervision. Our results demonstrate that
HyCodePolicy significantly improves the robustness and sample efficiency of
robot manipulation policies, offering a scalable strategy for integrating
multimodal reasoning into autonomous decision-making pipelines.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a hybrid framework for monitoring and repairing decision-making processes in embodied agents, which aligns closely with the user's query on verification and validation of reasoning. The integration of perceptual feedback, structured execution traces, and iterative repair mechanisms offers valuable insights into self-reflection and refinement processes. The closed-loop programming cycle and multimodal reasoning strategies are directly applicable to enhancing reasoning correctness and detecting errors in autonomous agents.

**Key Connections to Your Query:**
- Iterative repair mechanisms for reasoning validation
- Integration of perceptual feedback and structured execution traces
- Closed-loop programming cycle for self-reflection

**Potential Value:**

The researcher can gain critical insights into designing self-correcting reasoning systems, leveraging multimodal feedback, and implementing iterative refinement mechanisms to improve reasoning correctness and robustness in LLMs and autonomous agents.

---

## Paper 235: Sculptor: Empowering LLMs with Cognitive Agency via Active Context
  Management

**Relevance Score:** 9/10

**Paper ID:** 2508.04664

**Authors:** Mo Li, L. H. Xu, Qitai Tan, Ting Cao, Yunxin Liu

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.04664)
- [arXiv](https://arxiv.org/abs/2508.04664)

**Abstract:**

Large Language Models (LLMs) suffer from significant performance degradation
when processing long contexts due to proactive interference, where irrelevant
information in earlier parts of the context disrupts reasoning and memory
recall. While most research focuses on external memory systems to augment LLMs'
capabilities, we propose a complementary approach: empowering LLMs with Active
Context Management (ACM) tools to actively sculpt their internal working
memory. We introduce Sculptor, a framework that equips LLMs with three
categories of tools: (1) context fragmentation, (2) summary, hide, and restore,
and (3) intelligent search. Our approach enables LLMs to proactively manage
their attention and working memory, analogous to how humans selectively focus
on relevant information while filtering out distractions. Experimental
evaluation on information-sparse benchmarks-PI-LLM (proactive interference) and
NeedleBench Multi-Needle Reasoning-demonstrates that Sculptor significantly
improves performance even without specific training, leveraging LLMs' inherent
tool calling generalization capabilities. By enabling Active Context
Management, Sculptor not only mitigates proactive interference but also
provides a cognitive foundation for more reliable reasoning across diverse
long-context tasks-highlighting that explicit context-control strategies,
rather than merely larger token windows, are key to robustness at scale.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning and memory management in LLMs through Active Context Management (ACM). The proposed Sculptor framework introduces tools for context fragmentation, intelligent search, and proactive interference mitigation, which align closely with the user's query on logical consistency checks, verification-based feedback, and refinement of reasoning processes. The paper provides a cognitive foundation for improving reasoning robustness and reliability, which could be adapted to neuro-symbolic approaches or formal methods for reasoning validation.

**Key Connections to Your Query:**
- Active Context Management (ACM)
- Proactive interference mitigation
- Improving reasoning robustness

**Potential Value:**

The researcher can gain critical insights into managing reasoning processes in LLMs, leveraging explicit context-control strategies to enhance logical consistency and correctness. The ACM tools could inspire novel methods for reasoning validation and refinement.

---

## Paper 236: StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs
  through Knowledge-Reasoning Fusion

**Relevance Score:** 9/10

**Paper ID:** 2508.04440

**Authors:** Yutong Wu, Di Huang, Ruosi Wan, Yue Peng, Shijie Shang (and 6 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.04440)
- [arXiv](https://arxiv.org/abs/2508.04440)
- [GitHub](https://github.com/stepfun-ai/StepFun-Formalizer) (⭐ 19 stars)

**Abstract:**

Autoformalization aims to translate natural-language mathematical statements
into a formal language. While LLMs have accelerated progress in this area,
existing methods still suffer from low accuracy. We identify two key abilities
for effective autoformalization: comprehensive mastery of formal-language
domain knowledge, and reasoning capability of natural language problem
understanding and informal-formal alignment. Without the former, a model cannot
identify the correct formal objects; without the latter, it struggles to
interpret real-world contexts and map them precisely into formal expressions.
To address these gaps, we introduce ThinkingF, a data synthesis and training
pipeline that improves both abilities. First, we construct two datasets: one by
distilling and selecting large-scale examples rich in formal knowledge, and
another by generating informal-to-formal reasoning trajectories guided by
expert-designed templates. We then apply SFT and RLVR with these datasets to
further fuse and refine the two abilities. The resulting 7B and 32B models
exhibit both comprehensive formal knowledge and strong informal-to-formal
reasoning. Notably, StepFun-Formalizer-32B achieves SOTA BEq@1 scores of 40.5%
on FormalMATH-Lite and 26.7% on ProverBench, surpassing all prior
general-purpose and specialized models.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses autoformalization, a key aspect of reasoning validation in LLMs. It focuses on translating natural-language mathematical statements into formal language, which aligns with the user's interest in logical consistency checks and formal methods. The proposed ThinkingF pipeline, combining data synthesis, expert-designed templates, and reinforcement learning for reasoning refinement, offers valuable methodological insights. Moreover, the emphasis on informal-to-formal reasoning trajectories and mastery of formal knowledge provides a strong foundation for detecting errors, invalid steps, and improving logical correctness in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Autoformalization of reasoning
- Logical consistency checks
- Formal methods for reasoning validation

**Potential Value:**

The researcher can leverage the methodologies and datasets described in this paper to enhance reasoning validation frameworks, particularly in autoformalization and logical consistency checks.

---

## Paper 237: Light-IF: Endowing LLMs with Generalizable Reasoning via Preview and
  Self-Checking for Complex Instruction Following

**Relevance Score:** 9/10

**Paper ID:** 2508.03178

**Authors:** Chenyang Wang, Liang Wen, Shousheng Jia, Xiangzheng Zhang, Liang Xu

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.03178)
- [arXiv](https://arxiv.org/abs/2508.03178)
- [GitHub](https://github.com/Qihoo360/Light-IF) (⭐ 40 stars)

**Abstract:**

While advancements in the reasoning abilities of LLMs have significantly
enhanced their performance in solving mathematical problems, coding tasks, and
general puzzles, their effectiveness in accurately adhering to instructions
remains inconsistent, particularly with more complex directives. Our
investigation identifies lazy reasoning during the thinking stage as the
primary factor contributing to poor instruction adherence. To mitigate this
issue, we propose a comprehensive framework designed to enable rigorous
reasoning processes involving preview and self-checking, essential for
satisfying strict instruction constraints. Specifically, we first generate
instructions with complex constraints and apply a filtering process to obtain
valid prompts, resulting in three distinct prompt datasets categorized as hard,
easy, and pass. Then, we employ rejection sampling on the pass prompts to
curate a small yet high-quality dataset, enabling a cold-start initialization
of the model and facilitating its adaptation to effective reasoning patterns.
Subsequently, we employ an entropy-preserving supervised fine-tuning
(Entropy-SFT) strategy coupled with token-wise entropy-adaptive (TEA-RL)
reinforcement learning guided by rule-based dense rewards. This approach
encourages the model to transform its reasoning mechanism, ultimately fostering
generalizable reasoning abilities that encompass preview and self-checking.
Extensive experiments conducted on instruction-following benchmarks demonstrate
remarkable performance improvements across various model scales. Notably, our
Light-IF-32B model surpasses both larger open-source models such as DeepSeek-R1
and closed-source models like Doubao-1.6.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a framework for rigorous reasoning processes in LLMs, including preview and self-checking mechanisms. These align closely with the user's interest in verification-based feedback, self-reflection, and refinement in reasoning. The entropy-preserving supervised fine-tuning and token-wise entropy-adaptive reinforcement learning strategies offer valuable methodological insights for improving logical correctness and groundedness in reasoning tasks.

**Key Connections to Your Query:**
- Preview and self-checking mechanisms for reasoning validation
- Entropy-preserving supervised fine-tuning for reasoning improvement

**Potential Value:**

The researcher can learn about novel methods for fostering generalizable reasoning abilities in LLMs, particularly strategies for self-checking and adherence to complex constraints, which are directly applicable to the query domain.

---

## Paper 238: FACTORY: A Challenging Human-Verified Prompt Set for Long-Form
  Factuality

**Relevance Score:** 9/10

**Paper ID:** 2508.00109

**Authors:** Mingda Chen, Yang Li, Xilun Chen, Adina Williams, Gargi Ghosh (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.00109)
- [arXiv](https://arxiv.org/abs/2508.00109)

**Abstract:**

Long-form factuality evaluation assesses the ability of models to generate
accurate, comprehensive responses to short prompts. Existing benchmarks often
lack human verification, leading to potential quality issues. To address this
limitation, we introduce FACTORY, a large-scale, human-verified prompt set.
Developed using a model-in-the-loop approach and refined by humans, FACTORY
includes challenging prompts that are fact-seeking, answerable, and
unambiguous. We conduct human evaluations on 6 state-of-the-art language models
using FACTORY and existing datasets. Our results show that FACTORY is a
challenging benchmark: approximately 40% of the claims made in the responses of
SOTA models are not factual, compared to only 10% for other datasets. Our
analysis identifies the strengths of FACTORY over prior benchmarks, emphasizing
its reliability and the necessity for models to reason across long-tailed
facts.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses factuality evaluation in long-form responses generated by language models. The introduction of FACTORY, a human-verified benchmark, aligns closely with the user's interest in metrics for reasoning correctness, logical consistency, and groundedness. The paper also highlights challenges in reasoning across long-tailed facts, which could inform the development of verification-based feedback mechanisms and automated metrics for logical correctness. The human-in-the-loop approach used to refine prompts and responses provides valuable methodological insights for reasoning validation.

**Key Connections to Your Query:**
- Human-verified benchmarks for factuality
- Metrics for reasoning correctness and groundedness
- Human-in-the-loop refinement methods

**Potential Value:**

The researcher can leverage the FACTORY benchmark and its methodologies to design better metrics for reasoning correctness, logical consistency, and groundedness. The human-in-the-loop approach could inspire new methods for reasoning validation and refinement in LLMs.

---

## Paper 239: Can Large Multimodal Models Actively Recognize Faulty Inputs? A
  Systematic Evaluation Framework of Their Input Scrutiny Ability

**Relevance Score:** 9/10

**Paper ID:** 2508.04017

**Authors:** Haiqi Yang, Jinzhe Li, Gengxu Li, Yi Chang, Yuan Wu

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.04017)
- [arXiv](https://arxiv.org/abs/2508.04017)
- [GitHub](https://github.com/MLGroupJLU/LMM_ISEval) (⭐ 3 stars)

**Abstract:**

Large Multimodal Models (LMMs) have witnessed remarkable growth, showcasing
formidable capabilities in handling intricate multimodal tasks with exceptional
performance. Recent research has underscored the inclination of large language
models to passively accept defective inputs, often resulting in futile
reasoning on invalid prompts. However, the same critical question of whether
LMMs can actively detect and scrutinize erroneous inputs still remains
unexplored. To address this gap, we introduce the Input Scrutiny Ability
Evaluation Framework (ISEval), which encompasses seven categories of flawed
premises and three evaluation metrics. Our extensive evaluation of ten advanced
LMMs has identified key findings. Most models struggle to actively detect
flawed textual premises without guidance, which reflects a strong reliance on
explicit prompts for premise error identification. Error type affects
performance: models excel at identifying logical fallacies but struggle with
surface-level linguistic errors and certain conditional flaws. Modality trust
varies-Gemini 2.5 pro and Claude Sonnet 4 balance visual and textual info,
while aya-vision-8b over-rely on text in conflicts. These insights underscore
the urgent need to enhance LMMs' proactive verification of input validity and
shed novel insights into mitigating the problem. The code is available at
https://github.com/MLGroupJLU/LMM_ISEval.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the query topic by evaluating the ability of Large Multimodal Models (LMMs) to detect and scrutinize faulty inputs. It introduces the Input Scrutiny Ability Evaluation Framework (ISEval), which categorizes flawed premises and evaluates models on their ability to identify errors. This aligns closely with the user's interest in detecting errors, hallucinations, and invalid reasoning steps. The insights into error types, modality trust, and reliance on explicit prompts provide valuable guidance for improving reasoning correctness and verification mechanisms in LLMs.

**Key Connections to Your Query:**
- Evaluation framework for detecting flawed premises
- Insights into error types and model performance
- Proactive verification of input validity

**Potential Value:**

The researcher can leverage the ISEval framework to develop metrics for reasoning correctness and explore methods to enhance proactive error detection in LLMs.

---

## Paper 240: Learning to Reason for Factuality

**Relevance Score:** 9/10

**Paper ID:** 2508.05618

**Authors:** Xilun Chen, Ilia Kulikov, Vincent-Pierre Berges, Barlas Oğuz, Rulin Shao (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.05618)
- [arXiv](https://arxiv.org/abs/2508.05618)

**Abstract:**

Reasoning Large Language Models (R-LLMs) have significantly advanced complex
reasoning tasks but often struggle with factuality, generating substantially
more hallucinations than their non-reasoning counterparts on long-form
factuality benchmarks. However, extending online Reinforcement Learning (RL), a
key component in recent R-LLM advancements, to the long-form factuality setting
poses several unique challenges due to the lack of reliable verification
methods. Previous work has utilized automatic factuality evaluation frameworks
such as FActScore to curate preference data in the offline RL setting, yet we
find that directly leveraging such methods as the reward in online RL leads to
reward hacking in multiple ways, such as producing less detailed or relevant
responses. We propose a novel reward function that simultaneously considers the
factual precision, response detail level, and answer relevance, and applies
online RL to learn high quality factual reasoning. Evaluated on six long-form
factuality benchmarks, our factual reasoning model achieves an average
reduction of 23.1 percentage points in hallucination rate, a 23% increase in
answer detail level, and no degradation in the overall response helpfulness.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses the issue of reasoning and factuality in LLMs, which is central to the user's query. It proposes a novel reward function that balances factual precision, response detail level, and answer relevance, and applies online reinforcement learning (RL) to improve factual reasoning. The focus on reducing hallucination rates and improving reasoning quality aligns closely with the query's interest in detecting errors, hallucinations, and invalid steps in chain-of-thought reasoning. Additionally, the paper discusses challenges in verification methods and provides a framework for factuality evaluation, which is highly relevant to the user's interest in verification-based feedback and metrics for reasoning correctness.

**Key Connections to Your Query:**
- Novel reward function for factual reasoning improvement
- Focus on reducing hallucination rates and enhancing reasoning quality
- Framework for factuality evaluation and verification

**Potential Value:**

The researcher can gain valuable insights into designing reward functions for reasoning improvement, methods for detecting hallucinations and invalid reasoning steps, and frameworks for factuality evaluation and verification.

---

## Paper 241: Attention Basin: Why Contextual Position Matters in Large Language
  Models

**Relevance Score:** 9/10

**Paper ID:** 2508.05128

**Authors:** Zihao Yi, Delong Zeng, Zhenqing Ling, Haohao Luo, Zhe Xu (and 4 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.05128)
- [arXiv](https://arxiv.org/abs/2508.05128)

**Abstract:**

The performance of Large Language Models (LLMs) is significantly sensitive to
the contextual position of information in the input. To investigate the
mechanism behind this positional bias, our extensive experiments reveal a
consistent phenomenon we term the attention basin: when presented with a
sequence of structured items (e.g., retrieved documents or few-shot examples),
models systematically assign higher attention to the items at the beginning and
end of the sequence, while neglecting those in the middle. Crucially, our
analysis further reveals that allocating higher attention to critical
information is key to enhancing model performance. Based on these insights, we
introduce Attention-Driven Reranking (AttnRank), a two-stage framework that (i)
estimates a model's intrinsic positional attention preferences using a small
calibration set, and (ii) reorders retrieved documents or few-shot examples to
align the most salient content with these high-attention positions. AttnRank is
a model-agnostic, training-free, and plug-and-play method with minimal
computational overhead. Experiments on multi-hop QA and few-shot in-context
learning tasks demonstrate that AttnRank achieves substantial improvements
across 10 large language models of varying architectures and scales, without
modifying model parameters or training procedures.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it investigates positional biases in LLMs and introduces Attention-Driven Reranking (AttnRank) to optimize the placement of critical information in input sequences. The insights into attention mechanisms and positional preferences directly relate to reasoning correctness and verification in LLMs. The proposed framework could inspire methods for improving chain-of-thought reasoning by ensuring critical reasoning steps are emphasized and logically consistent. Additionally, the model-agnostic and training-free nature of AttnRank aligns with the user's interest in adaptable verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Analysis of positional biases in LLMs
- Attention-Driven Reranking framework for optimizing reasoning steps

**Potential Value:**

The researcher can leverage the findings on attention biases to refine reasoning processes in LLMs and adapt the AttnRank framework for ensuring logical consistency and correctness in chain-of-thought reasoning.

---

## Paper 242: GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models

**Relevance Score:** 9/10

**Paper ID:** 2508.06471

**Authors:** GLM-4. 5 Team, Aohan Zeng, Xin Lv, Qinkai Zheng, Zhenyu Hou (and 166 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.06471)
- [arXiv](https://arxiv.org/abs/2508.06471)
- [GitHub](https://github.com/zai-org/GLM-4.5) (⭐ 3749 stars)

**Abstract:**

We present GLM-4.5, an open-source Mixture-of-Experts (MoE) large language
model with 355B total parameters and 32B activated parameters, featuring a
hybrid reasoning method that supports both thinking and direct response modes.
Through multi-stage training on 23T tokens and comprehensive post-training with
expert model iteration and reinforcement learning, GLM-4.5 achieves strong
performance across agentic, reasoning, and coding (ARC) tasks, scoring 70.1% on
TAU-Bench, 91.0% on AIME 24, and 64.2% on SWE-bench Verified. With much fewer
parameters than several competitors, GLM-4.5 ranks 3rd overall among all
evaluated models and 2nd on agentic benchmarks. We release both GLM-4.5 (355B
parameters) and a compact version, GLM-4.5-Air (106B parameters), to advance
research in reasoning and agentic AI systems. Code, models, and more
information are available at https://github.com/zai-org/GLM-4.5.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces GLM-4.5, a Mixture-of-Experts (MoE) large language model designed for reasoning, agentic tasks, and coding. The hybrid reasoning method and multi-stage training directly align with the user's query on reasoning validation and correctness in LLMs. The model's performance on reasoning benchmarks and its emphasis on agentic AI systems provide valuable insights into metrics for reasoning correctness, logical consistency, and groundedness. Additionally, the paper discusses reinforcement learning and expert model iteration, which could inform verification-based feedback mechanisms for refinement and learning.

**Key Connections to Your Query:**
- Hybrid reasoning method
- Metrics for reasoning correctness
- Reinforcement learning for refinement

**Potential Value:**

The researcher can gain critical insights into state-of-the-art methods for reasoning validation, metrics for correctness, and approaches for refinement in LLMs, making this paper highly relevant to the query.

---

## Paper 243: Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2508.08221

**Authors:** Zihe Liu, Jiashun Liu, Yancheng He, Weixun Wang, Jiaheng Liu (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.08221)
- [arXiv](https://arxiv.org/abs/2508.08221)

**Abstract:**

Reinforcement learning for LLM reasoning has rapidly emerged as a prominent
research area, marked by a significant surge in related studies on both
algorithmic innovations and practical applications. Despite this progress,
several critical challenges remain, including the absence of standardized
guidelines for employing RL techniques and a fragmented understanding of their
underlying mechanisms. Additionally, inconsistent experimental settings,
variations in training data, and differences in model initialization have led
to conflicting conclusions, obscuring the key characteristics of these
techniques and creating confusion among practitioners when selecting
appropriate techniques. This paper systematically reviews widely adopted RL
techniques through rigorous reproductions and isolated evaluations within a
unified open-source framework. We analyze the internal mechanisms, applicable
scenarios, and core principles of each technique through fine-grained
experiments, including datasets of varying difficulty, model sizes, and
architectures. Based on these insights, we present clear guidelines for
selecting RL techniques tailored to specific setups, and provide a reliable
roadmap for practitioners navigating the RL for the LLM domain. Finally, we
reveal that a minimalist combination of two techniques can unlock the learning
capability of critic-free policies using vanilla PPO loss. The results
demonstrate that our simple combination consistently improves performance,
surpassing strategies like GRPO and DAPO.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses reinforcement learning (RL) techniques for reasoning in large language models (LLMs). It provides a systematic review of RL methods, analyzes their mechanisms, and presents guidelines for selecting appropriate techniques. The paper's focus on fine-grained experiments and evaluation of RL techniques aligns with the user's interest in metrics for reasoning correctness and verification-based feedback. Additionally, the minimalist combination of techniques proposed in the paper could inspire new approaches for refining reasoning processes in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Systematic review of RL techniques for reasoning
- Evaluation of reasoning mechanisms in LLMs
- Guidelines for selecting RL techniques tailored to reasoning tasks

**Potential Value:**

The researcher can gain a deep understanding of RL techniques for reasoning in LLMs, including their mechanisms, applicable scenarios, and experimental setups. The insights from this paper could directly inform the development of metrics for reasoning correctness and methods for refining reasoning processes using RL.

---

## Paper 244: Klear-Reasoner: Advancing Reasoning Capability via Gradient-Preserving
  Clipping Policy Optimization

**Relevance Score:** 9/10

**Paper ID:** 2508.07629

**Authors:** Zhenpeng Su, Leiyu Pan, Xue Bai, Dening Liu, Guanting Dong (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.07629)
- [arXiv](https://arxiv.org/abs/2508.07629)
- [GitHub](https://github.com/suu990901/KlearReasoner) (⭐ 81 stars)

**Abstract:**

We present Klear-Reasoner, a model with long reasoning capabilities that
demonstrates careful deliberation during problem solving, achieving outstanding
performance across multiple benchmarks. Although there are already many
excellent works related to inference models in the current community, there are
still many problems with reproducing high-performance inference models due to
incomplete disclosure of training details. This report provides an in-depth
analysis of the reasoning model, covering the entire post-training workflow
from data preparation and long Chain-of-Thought supervised fine-tuning (long
CoT SFT) to reinforcement learning (RL), along with detailed ablation studies
for each experimental component. For SFT data, our experiments show that a
small number of high-quality data sources are more effective than a large
number of diverse data sources, and that difficult samples can achieve better
results without accuracy filtering. In addition, we investigate two key issues
with current clipping mechanisms in RL: Clipping suppresses critical
exploration signals and ignores suboptimal trajectories. To address these
challenges, we propose Gradient-Preserving clipping Policy Optimization (GPPO)
that gently backpropagates gradients from clipped tokens. GPPO not only
enhances the model's exploration capacity but also improves its efficiency in
learning from negative samples. Klear-Reasoner exhibits exceptional reasoning
abilities in mathematics and programming, scoring 90.5\% on AIME 2024, 83.2\%
on AIME 2025, 66.0\% on LiveCodeBench V5 and 58.1\% on LiveCodeBench V6.

### 🎯 Relevance Analysis

**Reasoning:**

Klear-Reasoner is highly relevant to the user's query as it directly addresses reasoning capabilities and optimization techniques for long chain-of-thought reasoning. The paper discusses supervised fine-tuning and reinforcement learning methods, including Gradient-Preserving clipping Policy Optimization (GPPO), which enhances exploration and learning from negative samples. These techniques could be adapted for reasoning correctness metrics, verification-based feedback, and self-reflection mechanisms in LLMs. The detailed ablation studies and focus on high-quality data sources also align with the user's interest in metrics for logical correctness and groundedness.

**Key Connections to Your Query:**
- Chain-of-thought reasoning optimization
- Verification-based feedback mechanisms
- Metrics for reasoning correctness

**Potential Value:**

The researcher can gain insights into advanced optimization techniques, reinforcement learning strategies, and data preparation methods for improving reasoning validation and logical consistency in LLMs.

---

## Paper 245: Fact2Fiction: Targeted Poisoning Attack to Agentic Fact-checking System

**Relevance Score:** 9/10

**Paper ID:** 2508.06059

**Authors:** Haorui He, Yupeng Li, Bin Benjamin Zhu, Dacheng Wen, Reynold Cheng (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.06059)
- [arXiv](https://arxiv.org/abs/2508.06059)

**Abstract:**

State-of-the-art fact-checking systems combat misinformation at scale by
employing autonomous LLM-based agents to decompose complex claims into smaller
sub-claims, verify each sub-claim individually, and aggregate the partial
results to produce verdicts with justifications (explanatory rationales for the
verdicts). The security of these systems is crucial, as compromised
fact-checkers, which tend to be easily underexplored, can amplify
misinformation. This work introduces Fact2Fiction, the first poisoning attack
framework targeting such agentic fact-checking systems. Fact2Fiction mirrors
the decomposition strategy and exploits system-generated justifications to
craft tailored malicious evidences that compromise sub-claim verification.
Extensive experiments demonstrate that Fact2Fiction achieves 8.9\%--21.2\%
higher attack success rates than state-of-the-art attacks across various
poisoning budgets. Fact2Fiction exposes security weaknesses in current
fact-checking systems and highlights the need for defensive countermeasures.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the security and robustness of reasoning systems in autonomous LLM-based agents. The decomposition of complex claims into sub-claims and verification of each sub-claim aligns closely with the query's focus on chain-of-thought reasoning and validation. The introduction of Fact2Fiction highlights vulnerabilities in reasoning systems and underscores the importance of defensive measures, which could inform methods for detecting errors, hallucinations, and invalid steps in reasoning. The poisoning attack framework and its analysis provide valuable insights into designing robust verification mechanisms and feedback loops for reasoning refinement.

**Key Connections to Your Query:**
- Decomposition and verification of sub-claims
- Security vulnerabilities in reasoning systems
- Defensive countermeasures for robust reasoning validation

**Potential Value:**

The researcher can gain critical insights into the vulnerabilities of reasoning systems and explore defensive strategies to enhance logical correctness, faithfulness, and groundedness in chain-of-thought reasoning.

---

## Paper 246: Beyond Ten Turns: Unlocking Long-Horizon Agentic Search with Large-Scale
  Asynchronous RL

**Relevance Score:** 9/10

**Paper ID:** 2508.07976

**Authors:** Jiaxuan Gao, Wei Fu, Minyang Xie, Shusheng Xu, Chuyi He (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.07976)
- [arXiv](https://arxiv.org/abs/2508.07976)
- [GitHub](https://github.com/inclusionAI/ASearcher) (⭐ 532 stars)

**Abstract:**

Recent advancements in LLM-based agents have demonstrated remarkable
capabilities in handling complex, knowledge-intensive tasks by integrating
external tools. Among diverse choices of tools, search tools play a pivotal
role in accessing vast external knowledge. However, open-source agents still
fall short of achieving expert-level Search Intelligence, the ability to
resolve ambiguous queries, generate precise searches, analyze results, and
conduct thorough exploration. Existing approaches fall short in scalability,
efficiency, and data quality. For example, small turn limits in existing online
RL methods, e.g. <=10, restrict complex strategy learning. This paper
introduces ASearcher, an open-source project for large-scale RL training of
search agents. Our key contributions include: (1) Scalable fully asynchronous
RL training that enables long-horizon search while maintaining high training
efficiency. (2) A prompt-based LLM agent that autonomously synthesizes
high-quality and challenging QAs, creating a large-scale QA dataset. Through RL
training, our prompt-based QwQ-32B agent achieves substantial improvements,
with 46.7% and 20.8% Avg@4 gains on xBench and GAIA, respectively. Notably, our
agent exhibits extreme long-horizon search, with tool calls exceeding 40 turns
and output tokens exceeding 150k during training time. With a simple agent
design and no external LLMs, ASearcher-Web-QwQ achieves Avg@4 scores of 42.1 on
xBench and 52.8 on GAIA, surpassing existing open-source 32B agents. We
open-source our models, training data, and codes in
https://github.com/inclusionAI/ASearcher.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces ASearcher, which leverages large-scale asynchronous RL to train search agents capable of long-horizon reasoning and exploration. It directly addresses reasoning processes in LLM-based agents, including handling ambiguous queries, generating precise searches, and analyzing results. The use of RL for improving reasoning capabilities and the creation of high-quality QA datasets aligns closely with the user's interest in verification-based feedback, self-reflection, and refinement. The paper also provides insights into scalable training methods and benchmarks for evaluating reasoning correctness.

**Key Connections to Your Query:**
- Large-scale asynchronous RL for reasoning improvement
- High-quality QA dataset generation
- Benchmarks for evaluating reasoning capabilities

**Potential Value:**

The researcher could adapt the RL-based training methods and QA dataset generation techniques to improve reasoning verification and validation in LLMs. The benchmarks and metrics proposed in the paper might inspire new approaches for evaluating logical consistency and groundedness.

---

## Paper 247: Aryabhata: An exam-focused language model for JEE Math

**Relevance Score:** 9/10

**Paper ID:** 2508.08665

**Authors:** Ritvik Rastogi, Sachin Dharashivkar, Sandeep Varma

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.08665)
- [arXiv](https://arxiv.org/abs/2508.08665)

**Abstract:**

We present Aryabhata 1.0, a compact 7B parameter math reasoning
model optimized for the Indian academic exam, the Joint Entrance Examination
(JEE). Despite rapid progress in large language models (LLMs), current models
often remain unsuitable for educational use. Aryabhata 1.0 is built by merging
strong open-weight reasoning models, followed by supervised fine-tuning (SFT)
with curriculum learning on verified chain-of-thought (CoT) traces curated
through best-of-n rejection sampling. To further boost performance, we apply
reinforcement learning with verifiable rewards (RLVR) using A2C objective with
group-relative advantage estimation alongwith novel exploration strategies such
as Adaptive Group Resizing and Temperature Scaling.
Evaluated on both in-distribution (JEE Main 2025) and out-of-distribution
(MATH, GSM8K) benchmarks, Aryabhata outperforms existing models in accuracy and
efficiency, while offering pedagogically useful step-by-step reasoning. We
release Aryabhata as a foundation model to advance exam-centric, open-source
small language models. This marks our first open release for community feedback
(https://huggingface.co/PhysicsWallahAI/Aryabhata-1.0{Aryabhata 1.0
on Hugging Face}); PW is actively training future models to further improve
learning outcomes for students.

### 🎯 Relevance Analysis

**Reasoning:**

This paper presents Aryabhata, a math reasoning model optimized for step-by-step reasoning using verified chain-of-thought traces and reinforcement learning with verifiable rewards. The use of curriculum learning, rejection sampling for verified CoT traces, and RLVR aligns closely with the query's focus on autoformalization of chain-of-thought, metrics for reasoning correctness, and verification-based feedback. Additionally, the emphasis on pedagogically useful reasoning steps and verifiable rewards directly addresses logical correctness and groundedness. The techniques and methodologies described in this paper are highly relevant and can be adapted to broader reasoning tasks in LLMs and autonomous agents.

**Key Connections to Your Query:**
- Verified chain-of-thought reasoning
- Reinforcement learning with verifiable rewards
- Metrics for reasoning correctness

**Potential Value:**

The researcher can learn about verified CoT reasoning, RLVR techniques, and methods for improving logical correctness and groundedness in reasoning tasks.

---

## Paper 248: Putnam-AXIOM: A Functional and Static Benchmark

**Relevance Score:** 9/10

**Paper ID:** 2508.08292

**Authors:** Aryan Gulati, Brando Miranda, Eric Chen, Emily Xia, Kai Fronsdal (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.08292)
- [arXiv](https://arxiv.org/abs/2508.08292)

**Abstract:**

Current mathematical reasoning benchmarks for large language models (LLMs)
are approaching saturation, with some achieving > 90% accuracy, and are
increasingly compromised by training-set contamination. We introduce
Putnam-AXIOM, a benchmark of 522 university-level competition problems drawn
from the prestigious William Lowell Putnam Mathematical Competition, and
Putnam-AXIOM Variation, an unseen companion set of 100 functional variants
generated by programmatically perturbing variables and constants. The variation
protocol produces an unlimited stream of equally difficult, unseen instances --
yielding a contamination-resilient test bed. On the Original set, OpenAI's
o1-preview -- the strongest evaluated model -- scores 41.9%, but its accuracy
drops by 19.6% (46.8% relative decrease) on the paired Variations. The
remaining eighteen models show the same downward trend, ten of them with
non-overlapping 95% confidence intervals. These gaps suggest memorization and
highlight the necessity of dynamic benchmarks. We complement "boxed" accuracy
with Teacher-Forced Accuracy (TFA), a lightweight metric that directly scores
reasoning traces and automates natural language proof evaluations. Putnam-AXIOM
therefore provides a rigorous, contamination-resilient evaluation framework for
assessing advanced mathematical reasoning of LLMs. Data and evaluation code are
publicly available at https://github.com/brando90/putnam-axiom.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses the evaluation of mathematical reasoning in LLMs using contamination-resilient benchmarks. It introduces a novel benchmark (Putnam-AXIOM) and a metric (Teacher-Forced Accuracy) for scoring reasoning traces and automating proof evaluations. These methods align closely with the user's query on verification and validation of reasoning, logical consistency checks, and metrics for reasoning correctness. The contamination-resilient test bed and dynamic benchmarks provide critical insights into assessing reasoning robustness and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Contamination-resilient benchmarks
- Teacher-Forced Accuracy metric
- Evaluation of reasoning traces

**Potential Value:**

The researcher can leverage the benchmark and metrics introduced in this paper to evaluate reasoning correctness and logical consistency in LLMs. The dynamic benchmark approach could inspire new methods for detecting errors and refining reasoning processes.

---

## Paper 249: Can LLM-Generated Textual Explanations Enhance Model Classification
  Performance? An Empirical Study

**Relevance Score:** 9/10

**Paper ID:** 2508.09776

**Authors:** Mahdi Dhaini, Juraj Vladika, Ege Erdogan, Zineb Attaoui, Gjergji Kasneci

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.09776)
- [arXiv](https://arxiv.org/abs/2508.09776)
- [GitHub](https://github.com/dmah10/helpful-natural-language-explanations) (⭐ 0 stars)

**Abstract:**

In the rapidly evolving field of Explainable Natural Language Processing
(NLP), textual explanations, i.e., human-like rationales, are pivotal for
explaining model predictions and enriching datasets with interpretable labels.
Traditional approaches rely on human annotation, which is costly,
labor-intensive, and impedes scalability. In this work, we present an automated
framework that leverages multiple state-of-the-art large language models (LLMs)
to generate high-quality textual explanations. We rigorously assess the quality
of these LLM-generated explanations using a comprehensive suite of Natural
Language Generation (NLG) metrics. Furthermore, we investigate the downstream
impact of these explanations on the performance of pre-trained language models
(PLMs) and LLMs across natural language inference tasks on two diverse
benchmark datasets. Our experiments demonstrate that automated explanations
exhibit highly competitive effectiveness compared to human-annotated
explanations in improving model performance. Our findings underscore a
promising avenue for scalable, automated LLM-based textual explanation
generation for extending NLP datasets and enhancing model performance.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it investigates the use of LLM-generated textual explanations to enhance model classification performance. It directly aligns with the user's query regarding verification and validation of reasoning in LLMs, particularly through the generation and evaluation of explanations. The paper introduces automated frameworks for generating explanations and assesses their quality using metrics, which could be adapted for reasoning correctness, faithfulness, and groundedness in chain-of-thought reasoning. Additionally, the exploration of downstream impacts on model performance provides insights into how explanations can refine learning and decision-making processes.

**Key Connections to Your Query:**
- LLM-generated explanations
- Metrics for evaluating explanation quality
- Impact of explanations on model performance

**Potential Value:**

The researcher can gain valuable insights into automated explanation generation, evaluation metrics, and their role in improving reasoning and decision-making in LLMs. This paper could directly inform methods for reasoning validation and refinement in autonomous agents.

---

## Paper 250: AMFT: Aligning LLM Reasoners by Meta-Learning the Optimal
  Imitation-Exploration Balance

**Relevance Score:** 9/10

**Paper ID:** 2508.06944

**Authors:** Lixuan He, Jie Feng, Yong Li

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.06944)
- [arXiv](https://arxiv.org/abs/2508.06944)

**Abstract:**

Large Language Models (LLMs) are typically fine-tuned for reasoning tasks
through a two-stage pipeline of Supervised Fine-Tuning (SFT) followed by
Reinforcement Learning (RL), a process fraught with catastrophic forgetting and
suboptimal trade-offs between imitation and exploration. Recent single-stage
methods attempt to unify SFT and RL using heuristics, but lack a principled
mechanism for dynamically balancing the two paradigms. In this paper, we
reframe this challenge through the theoretical lens of implicit
rewards, viewing SFT and RL not as distinct methods but as complementary
reward signals. We introduce Adaptive Meta Fine-Tuning (AMFT), a novel
single-stage algorithm that learns the optimal balance between SFT's implicit,
path-level reward and RL's explicit, outcome-based reward. The core of AMFT is
a meta-gradient adaptive weight controller that treats the SFT-RL
balance as a learnable parameter, dynamically optimizing it to maximize
long-term task performance. This forward-looking approach, regularized by
policy entropy for stability, autonomously discovers an effective training
curriculum. We conduct a comprehensive evaluation on challenging benchmarks
spanning mathematical reasoning, abstract visual reasoning (General Points),
and vision-language navigation (V-IRL). AMFT consistently establishes a new
state-of-the-art and demonstrats superior generalization on out-of-distribution
(OOD) tasks. Ablation studies and training dynamic analysis confirm that the
meta-learning controller is crucial for AMFT's stability, sample efficiency,
and performance, offering a more principled and effective paradigm for LLM
alignment.Our codes are open-sourced via https://github.com/hlxtsyj/AMFT.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs, focusing on optimizing the balance between supervised fine-tuning and reinforcement learning for reasoning tasks. The introduction of Adaptive Meta Fine-Tuning (AMFT) provides a novel framework for dynamically balancing different training paradigms to improve reasoning performance. The use of meta-gradients to optimize training dynamics aligns closely with the query's interest in verification-based feedback and refinement mechanisms. Additionally, the evaluation on mathematical reasoning and abstract reasoning benchmarks is highly relevant for assessing reasoning correctness and logical consistency.

**Key Connections to Your Query:**
- Optimization of reasoning performance in LLMs
- Meta-gradient adaptive weight controller for dynamic training balance
- Evaluation on reasoning benchmarks

**Potential Value:**

The researcher can leverage AMFT as a framework for improving reasoning validation and refinement in LLMs, and study its meta-learning approach for optimizing reasoning correctness and consistency.

---

## Paper 251: We-Math 2.0: A Versatile MathBook System for Incentivizing Visual
  Mathematical Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2508.10433

**Authors:** Runqi Qiao, Qiuna Tan, Peiqing Yang, Yanzi Wang, Xiaowan Wang (and 9 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.10433)
- [arXiv](https://arxiv.org/abs/2508.10433)
- [GitHub](https://github.com/We-Math/We-Math2.0) (⭐ 163 stars)

**Abstract:**

Multimodal Large Language Models (MLLMs) have demonstrated impressive
capabilities across various tasks, but still struggle with complex mathematical
reasoning. Existing research primarily focuses on dataset construction and
method optimization, often overlooking two critical aspects: comprehensive
knowledge-driven design and model-centric data space modeling. In this paper,
we introduce We-Math 2.0, a unified system that integrates a structured
mathematical knowledge system, model-centric data space modeling, and a
reinforcement learning (RL)-based training paradigm to comprehensively enhance
the mathematical reasoning abilities of MLLMs. The key contributions of We-Math
2.0 are fourfold: (1) MathBook Knowledge System: We construct a five-level
hierarchical system encompassing 491 knowledge points and 1,819 fundamental
principles. (2) MathBook-Standard & Pro: We develop MathBook-Standard, a
dataset that ensures broad conceptual coverage and flexibility through dual
expansion. Additionally, we define a three-dimensional difficulty space and
generate 7 progressive variants per problem to build MathBook-Pro, a
challenging dataset for robust training. (3) MathBook-RL: We propose a
two-stage RL framework comprising: (i) Cold-Start Fine-tuning, which aligns the
model with knowledge-oriented chain-of-thought reasoning; and (ii) Progressive
Alignment RL, leveraging average-reward learning and dynamic data scheduling to
achieve progressive alignment across difficulty levels. (4) MathBookEval: We
introduce a comprehensive benchmark covering all 491 knowledge points with
diverse reasoning step distributions. Experimental results show that
MathBook-RL performs competitively with existing baselines on four widely-used
benchmarks and achieves strong results on MathBookEval, suggesting promising
generalization in mathematical reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the query as it directly addresses mathematical reasoning in multimodal LLMs, which is closely related to logical consistency and reasoning correctness. The proposed We-Math 2.0 system introduces structured knowledge systems, reinforcement learning-based training paradigms, and hierarchical datasets designed to enhance reasoning abilities. The use of chain-of-thought reasoning, progressive alignment RL, and dynamic data scheduling aligns well with the user's interest in autoformalization, metrics for reasoning correctness, and verification-based feedback for refinement. Additionally, the hierarchical knowledge system and difficulty space modeling provide valuable conceptual insights for designing reasoning frameworks.

**Key Connections to Your Query:**
- Chain-of-thought reasoning with reinforcement learning
- Hierarchical knowledge system for logical consistency
- Dynamic data scheduling for progressive alignment

**Potential Value:**

The researcher can leverage the structured knowledge system, RL-based training paradigms, and hierarchical datasets to enhance reasoning correctness and logical consistency in LLMs. The paper also offers insights into designing metrics for reasoning faithfulness and groundedness.

---

## Paper 252: X-Node: Self-Explanation is All We Need

**Relevance Score:** 9/10

**Paper ID:** 2508.10461

**Authors:** Prajit Sengupta, Islem Rekik

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.10461)
- [arXiv](https://arxiv.org/abs/2508.10461)
- [GitHub](https://github.com/basiralab/X-Node) (⭐ 10 stars)

**Abstract:**

Graph neural networks (GNNs) have achieved state-of-the-art results in
computer vision and medical image classification tasks by capturing structural
dependencies across data instances. However, their decision-making remains
largely opaque, limiting their trustworthiness in high-stakes clinical
applications where interpretability is essential. Existing explainability
techniques for GNNs are typically post-hoc and global, offering limited insight
into individual node decisions or local reasoning. We introduce X-Node, a
self-explaining GNN framework in which each node generates its own explanation
as part of the prediction process. For every node, we construct a structured
context vector encoding interpretable cues such as degree, centrality,
clustering, feature saliency, and label agreement within its local topology. A
lightweight Reasoner module maps this context into a compact explanation
vector, which serves three purposes: (1) reconstructing the node's latent
embedding via a decoder to enforce faithfulness, (2) generating a natural
language explanation using a pre-trained LLM (e.g., Grok or Gemini), and (3)
guiding the GNN itself via a "text-injection" mechanism that feeds explanations
back into the message-passing pipeline. We evaluate X-Node on two graph
datasets derived from MedMNIST and MorphoMNIST, integrating it with GCN, GAT,
and GIN backbones. Our results show that X-Node maintains competitive
classification accuracy while producing faithful, per-node explanations.
Repository: https://github.com/basiralab/X-Node.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it introduces X-Node, a self-explaining GNN framework that generates per-node explanations as part of the prediction process. The structured context vector encoding interpretable cues and the Reasoner module for generating explanations align closely with the user's interest in logical consistency checks, verification-based feedback, and self-reflection mechanisms. The use of natural language explanations and the 'text-injection' mechanism to guide the GNN itself could inspire methods for autoformalization of chain-of-thought reasoning and verification-based refinement in LLMs. Additionally, the emphasis on faithfulness and interpretability directly addresses the user's focus on metrics for reasoning correctness and groundedness.

**Key Connections to Your Query:**
- Self-explaining framework for interpretability
- Structured context vector encoding interpretable cues
- Faithfulness and natural language explanations
- Text-injection mechanism for refinement

**Potential Value:**

The researcher could learn from the self-explaining framework, structured context vector design, and text-injection mechanism to develop methods for reasoning validation, autoformalization, and refinement in LLMs and autonomous agents.

---

## Paper 253: Beyond Solving Math Quiz: Evaluating the Ability of Large Reasoning
  Models to Ask for Information

**Relevance Score:** 9/10

**Paper ID:** 2508.11252

**Authors:** Youcheng Huang, Bowen Qin, Chen Huang, Duanyu Feng, Xi Yang (and 1 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.11252)
- [arXiv](https://arxiv.org/abs/2508.11252)

**Abstract:**

Large Reasoning Models (LRMs) have demonstrated remarkable problem-solving
abilities in mathematics, as evaluated by existing benchmarks exclusively on
well-defined problems. However, such evaluation setup constitutes a critical
gap, since a genuine intelligent agent should not only solve problems (as a
math quiz solver), but also be able~to ask for information when the problems
lack sufficient information, enabling proactivity in responding users'
requests. To bridge such gap, we proposes a new dataset consisting of two types
of incomplete problems with diverse contexts. Based on the dataset, our
systematical evaluation of LRMs reveals their inability in proactively asking
for information. In addition, we uncover the behaviors related to overthinking
and hallucination of LRMs, and highlight the potential and challenges of
supervised fine-tuning in learning such ability. We hope to provide new
insights in developing LRMs with genuine intelligence, rather than just solving
problems.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs, particularly their ability to ask for information when faced with incomplete problems. It evaluates behaviors such as overthinking and hallucination, which are critical aspects of reasoning validation and error detection. The insights into supervised fine-tuning for improving reasoning abilities align closely with the user's interest in verification-based feedback and refinement. The dataset of incomplete problems and the focus on genuine intelligence provide valuable resources and perspectives for the user's research.

**Key Connections to Your Query:**
- Evaluation of reasoning abilities in LLMs
- Insights into hallucination and overthinking behaviors
- Supervised fine-tuning for reasoning improvement

**Potential Value:**

The researcher can leverage the dataset and findings to study reasoning correctness, design metrics for logical consistency, and explore fine-tuning methods for improving reasoning validation in LLMs.

---

## Paper 254: Chain-of-Agents: End-to-End Agent Foundation Models via Multi-Agent
  Distillation and Agentic RL

**Relevance Score:** 9/10

**Paper ID:** 2508.13167

**Authors:** Weizhen Li, Jianbo Lin, Zhuosong Jiang, Jingyi Cao, Xinpeng Liu (and 25 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.13167)
- [arXiv](https://arxiv.org/abs/2508.13167)
- [GitHub](https://github.com/OPPO-PersonalAI/Agent_Foundation_Models) (⭐ 520 stars)

**Abstract:**

Recent advances in large language models (LLMs) and multi-agent systems have
demonstrated remarkable capabilities in complex problem-solving tasks such as
deep research, vibe coding, and mathematical reasoning. However, most existing
multi-agent systems are built upon manual prompt/workflow engineering with
sophisticated agent frameworks, making them computationally inefficient, less
capable, and can not benefit from data-centric learning. In this work, we
introduce Chain-of-Agents (CoA), a novel paradigm of LLM reasoning that enables
native end-to-end complex problem-solving in the same way as a multi-agent
system (i.e., multi-turn problem solving with multiple tools and multiple
agents) within one model. In chain-of-agents problem-solving, the model
dynamically activates different tool agents and role-playing agents to simulate
multi-agent collaboration in an end-to-end fashion. To elicit end-to-end
chain-of-agents problem-solving abilities in LLMs, we introduce a multi-agent
distillation framework to distill state-of-the-art multi-agent systems into
chain-of-agents trajectories for agentic supervised fine-tuning. We then use
agentic reinforcement learning on verifiable agentic tasks to further improve
the models' capabilities on chain-of-agents problem solving. We call the
resulting models Agent Foundation Models (AFMs). Our empirical studies
demonstrate that AFM establishes new state-of-the-art performance across
diverse benchmarks in both web agent and code agent settings. We make the
entire research, including the model weights, code for training and evaluation,
and the training data, fully open-sourced, which offers a solid starting point
for future research on agent models and agentic RL.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it introduces a novel paradigm, Chain-of-Agents, which focuses on multi-agent collaboration and reasoning in LLMs. The use of agentic reinforcement learning and multi-agent distillation aligns closely with the user's query on verification-based feedback for self-reflection and refinement. The paper also emphasizes end-to-end problem-solving and verifiable tasks, which are critical for reasoning correctness and validation. The methodologies presented, such as agentic RL and supervised fine-tuning, offer direct insights into improving reasoning capabilities and detecting errors in decision-making processes.

**Key Connections to Your Query:**
- Agentic reinforcement learning
- Multi-agent distillation
- Verification-based feedback

**Potential Value:**

The researcher can leverage the proposed frameworks to design systems for reasoning validation and refinement, as well as explore agentic RL for improving logical correctness and groundedness in autonomous agents.

---

## Paper 255: Atom-Searcher: Enhancing Agentic Deep Research via Fine-Grained Atomic
  Thought Reward

**Relevance Score:** 9/10

**Paper ID:** 2508.12800

**Authors:** Yong Deng, Guoqing Wang, Zhenzhe Ying, Xiaofeng Wu, Jinzhen Lin (and 7 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.12800)
- [arXiv](https://arxiv.org/abs/2508.12800)
- [GitHub](https://github.com/antgroup/Research-Venus) (⭐ 303 stars)

**Abstract:**

Large language models (LLMs) exhibit remarkable problem-solving abilities,
but struggle with complex tasks due to static internal knowledge.
Retrieval-Augmented Generation (RAG) enhances access to external information,
yet remains limited in multi-hop reasoning and strategic search due to rigid
workflows. Recent advancements in agentic deep research empower LLMs to
autonomously reason, search, and synthesize information. However, current
approaches relying on outcome-based reinforcement learning (RL) face critical
issues such as conflicting gradients and reward sparsity, limiting performance
gains and training efficiency. To address these, we first propose Atomic
Thought, a novel LLM thinking paradigm that decomposes reasoning into
fine-grained functional units. These units are supervised by Reasoning Reward
Models (RRMs), which provide Atomic Thought Rewards (ATR) for fine-grained
guidance. Building on this, we propose Atom-Searcher, a novel RL framework for
agentic deep research that integrates Atomic Thought and ATR. Atom-Searcher
uses a curriculum-inspired reward schedule, prioritizing process-level ATR
early and transitioning to outcome rewards, accelerating convergence on
effective reasoning paths. Experiments on seven benchmarks show consistent
improvements over the state-of-the-art. Key advantages include: (1)
Atom-Searcher scales computation at test-time. (2) Atomic Thought provides
supervision anchors for RRMs, bridging deep research tasks and RRMs. (3)
Atom-Searcher exhibits more interpretable, human-like reasoning patterns.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning challenges in LLMs and proposes methods to improve reasoning correctness and multi-hop reasoning. The Atomic Thought paradigm, which decomposes reasoning into fine-grained functional units, aligns closely with the user's query about validating reasoning steps. The use of Reasoning Reward Models (RRMs) and Atomic Thought Rewards (ATR) provides a novel framework for guiding and refining reasoning processes. Additionally, the curriculum-inspired reward schedule and RL framework could be adapted for verification-based feedback and self-reflection mechanisms in LLMs.

**Key Connections to Your Query:**
- Atomic Thought paradigm for fine-grained reasoning
- Reasoning Reward Models (RRMs)
- Curriculum-inspired reward schedule for reasoning refinement

**Potential Value:**

The researcher can gain critical insights into decomposing reasoning processes, designing reward models for reasoning correctness, and implementing feedback mechanisms for self-reflection and refinement in LLMs.

---

## Paper 256: Beyond Human Judgment: A Bayesian Evaluation of LLMs' Moral Values
  Understanding

**Relevance Score:** 9/10

**Paper ID:** 2508.13804

**Authors:** Maciej Skorski, Alina Landowska

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.13804)
- [arXiv](https://arxiv.org/abs/2508.13804)
- [GitHub](https://github.com/maciejskorski/moral-foundations-llm-eval) (⭐ 1 stars)

**Abstract:**

How do large language models understand moral dimensions compared to humans?
  This first large-scale Bayesian evaluation of market-leading language models
provides the answer. In contrast to prior work using deterministic ground truth
(majority or inclusion rules), we model annotator disagreements to capture both
aleatoric uncertainty (inherent human disagreement) and epistemic uncertainty
(model domain sensitivity). We evaluate top language models (Claude Sonnet 4,
DeepSeek-V3, Llama 4 Maverick) across 250K+ annotations from ~700 annotators on
100K+ texts spanning social media, news, and forums.
  Our GPU-optimized Bayesian framework processed 1M+ model queries, revealing
that AI models typically rank among the top 25\% of human annotators, achieving
much better-than-average balanced accuracy. Importantly, we find that AI
produces far fewer false negatives than humans, highlighting their more
sensitive moral detection capabilities.

### 🎯 Relevance Analysis

**Reasoning:**

This paper evaluates LLMs' understanding of moral values using a Bayesian framework, which directly aligns with the user's query on metrics for reasoning correctness, logical consistency checks, and verification-based feedback. The use of Bayesian modeling to capture uncertainty (aleatoric and epistemic) provides a robust methodological approach that could be adapted for evaluating reasoning correctness and detecting invalid steps in chain-of-thought reasoning. Additionally, the paper highlights the sensitivity of LLMs in moral detection, which could inform approaches for improving groundedness and faithfulness in reasoning tasks.

**Key Connections to Your Query:**
- Bayesian evaluation framework for reasoning correctness
- Capturing uncertainty in reasoning processes
- Insights into sensitivity and false negatives in LLMs

**Potential Value:**

The researcher can adapt the Bayesian framework for evaluating logical consistency and correctness in reasoning tasks, as well as explore methods for detecting errors and refining reasoning processes in LLMs.

---

## Paper 257: DuPO: Enabling Reliable LLM Self-Verification via Dual Preference
  Optimization

**Relevance Score:** 9/10

**Paper ID:** 2508.14460

**Authors:** Shuaijie She, Yu Bao, Yu Lu, Lu Xu, Tao Li (and 5 more)

**Institutions:** ByteDance Seed

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.14460)
- [arXiv](https://arxiv.org/abs/2508.14460)

**Abstract:**

We present DuPO, a dual learning-based preference optimization framework that
generates annotation-free feedback via a generalized duality. DuPO addresses
two key limitations: Reinforcement Learning with Verifiable Rewards (RLVR)'s
reliance on costly labels and applicability restricted to verifiable tasks, and
traditional dual learning's restriction to strictly dual task pairs (e.g.,
translation and back-translation). Specifically, DuPO decomposes a primal
task's input into known and unknown components, then constructs its dual task
to reconstruct the unknown part using the primal output and known information
(e.g., reversing math solutions to recover hidden variables), broadening
applicability to non-invertible tasks. The quality of this reconstruction
serves as a self-supervised reward to optimize the primal task, synergizing
with LLMs' ability to instantiate both tasks via a single model. Empirically,
DuPO achieves substantial gains across diverse tasks: it enhances the average
translation quality by 2.13 COMET over 756 directions, boosts the mathematical
reasoning accuracy by an average of 6.4 points on three challenge benchmarks,
and enhances performance by 9.3 points as an inference-time reranker (trading
computation for accuracy). These results position DuPO as a scalable, general,
and annotation-free paradigm for LLM optimization.

### 🎯 Relevance Analysis

**Reasoning:**

DuPO is highly relevant to the user's query as it directly addresses self-verification and optimization in LLMs through dual preference optimization. The framework leverages self-supervised rewards and dual task decomposition to enhance reasoning accuracy, which aligns with the user's interest in verification-based feedback, logical correctness, and error detection in chain-of-thought reasoning. The paper also explores mathematical reasoning and inference-time reranking, which are directly applicable to reasoning validation and refinement in LLMs.

**Key Connections to Your Query:**
- Self-verification in LLMs
- Dual task decomposition for reasoning validation
- Optimization of reasoning accuracy using self-supervised rewards

**Potential Value:**

The researcher can gain critical insights into scalable, annotation-free paradigms for reasoning validation and refinement in LLMs, as well as methods for improving logical consistency and detecting invalid steps in reasoning processes.

---

## Paper 258: Dissecting Tool-Integrated Reasoning: An Empirical Study and Analysis

**Relevance Score:** 9/10

**Paper ID:** 2508.15754

**Authors:** Yufeng Zhao, Junnan Liu, Hongwei Liu, Dongsheng Zhu, Yuan Shen (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.15754)
- [arXiv](https://arxiv.org/abs/2508.15754)
- [GitHub](https://github.com/open-compass/ReasonZoo) (⭐ 3 stars)

**Abstract:**

Large Language Models (LLMs) have made significant strides in reasoning tasks
through methods like chain-of-thought (CoT) reasoning. However, they often fall
short in tasks requiring precise computations. Tool-Integrated Reasoning (TIR)
has emerged as a solution by incorporating external tools into the reasoning
process. Nevertheless, the generalization of TIR in improving the reasoning
ability of LLM is still unclear. Additionally, whether TIR has improved the
model's reasoning behavior and helped the model think remains to be studied. We
introduce ReasonZoo, a comprehensive benchmark encompassing nine diverse
reasoning categories, to evaluate the effectiveness of TIR across various
domains. Additionally, we propose two novel metrics, Performance-Aware Cost
(PAC) and Area Under the Performance-Cost Curve (AUC-PCC), to assess reasoning
efficiency. Our empirical evaluation demonstrates that TIR-enabled models
consistently outperform their non-TIR counterparts in both mathematical and
non-mathematical tasks. Furthermore, TIR enhances reasoning efficiency, as
evidenced by improved PAC and AUC-PCC, indicating reduced overthinking and more
streamlined reasoning. These findings underscore the domain-general benefits of
TIR and its potential to advance LLM capabilities in complex reasoning tasks.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses reasoning in LLMs using Tool-Integrated Reasoning (TIR), which aligns with the query's focus on verifying and validating reasoning processes. The introduction of novel metrics like Performance-Aware Cost (PAC) and Area Under the Performance-Cost Curve (AUC-PCC) provides methodological value for assessing reasoning efficiency and correctness. The empirical findings on TIR improving reasoning behavior and efficiency are directly applicable to the query's focus on metrics for reasoning correctness and verification-based feedback.

**Key Connections to Your Query:**
- Tool-Integrated Reasoning (TIR) for reasoning enhancement
- Novel metrics for reasoning efficiency and correctness
- Empirical evaluation of reasoning processes in LLMs

**Potential Value:**

The researcher can leverage the TIR framework and metrics (PAC and AUC-PCC) to design experiments for verifying reasoning correctness and efficiency in LLMs or autonomous agents. The findings could inspire new approaches for integrating external tools into reasoning processes.

---

## Paper 259: Fin-PRM: A Domain-Specialized Process Reward Model for Financial
  Reasoning in Large Language Models

**Relevance Score:** 9/10

**Paper ID:** 2508.15202

**Authors:** Yuanchen Zhou, Shuo Jiang, Jie Zhu, Junhui Li, Lifan Guo (and 2 more)

**Institutions:** Qwen DianJin

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.15202)
- [arXiv](https://arxiv.org/abs/2508.15202)

**Abstract:**

Process Reward Models (PRMs) have emerged as a promising framework for
supervising intermediate reasoning in large language models (LLMs), yet
existing PRMs are primarily trained on general or Science, Technology,
Engineering, and Mathematics (STEM) domains and fall short in domain-specific
contexts such as finance, where reasoning is more structured, symbolic, and
sensitive to factual and regulatory correctness. We introduce Fin-PRM,
a domain-specialized, trajectory-aware PRM tailored to evaluate intermediate
reasoning steps in financial tasks. Fin-PRM integrates step-level and
trajectory-level reward supervision, enabling fine-grained evaluation of
reasoning traces aligned with financial logic. We apply Fin-PRM in both offline
and online reward learning settings, supporting three key applications: (i)
selecting high-quality reasoning trajectories for distillation-based supervised
fine-tuning, (ii) providing dense process-level rewards for reinforcement
learning, and (iii) guiding reward-informed Best-of-N inference at test time.
Experimental results on financial reasoning benchmarks, including CFLUE and
FinQA, demonstrate that Fin-PRM consistently outperforms general-purpose PRMs
and strong domain baselines in trajectory selection quality. Downstream models
trained with Fin-PRM yield substantial improvements with baselines, with gains
of 12.9\% in supervised learning, 5.2\% in reinforcement learning, and 5.1\% in
test-time performance. These findings highlight the value of domain-specialized
reward modeling for aligning LLMs with expert-level financial reasoning. Our
project resources will be available at https://github.com/aliyun/qwen-dianjin.

### 🎯 Relevance Analysis

**Reasoning:**

This paper introduces Fin-PRM, a domain-specialized Process Reward Model for evaluating intermediate reasoning steps in financial tasks. It directly aligns with the query by addressing reasoning validation through step-level and trajectory-level reward supervision. The methods for evaluating reasoning traces and guiding reward-informed inference are highly relevant to verification-based feedback, metrics for reasoning correctness, and detecting errors in chain-of-thought reasoning.

**Key Connections to Your Query:**
- Step-level and trajectory-level reasoning validation
- Reward-informed inference for reasoning correctness
- Domain-specific reasoning frameworks

**Potential Value:**

The researcher can learn about specialized reward models for reasoning validation, which could be adapted to general reasoning tasks in LLMs. The trajectory-aware evaluation methods are particularly valuable for detecting errors and refining reasoning processes.

---

## Paper 260: Beyond Pass@1: Self-Play with Variational Problem Synthesis Sustains
  RLVR

**Relevance Score:** 9/10

**Paper ID:** 2508.14029

**Authors:** Xiao Liang, Zhongzhi Li, Yeyun Gong, Yelong Shen, Ying Nian Wu (and 2 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.14029)
- [arXiv](https://arxiv.org/abs/2508.14029)
- [GitHub](https://github.com/MasterVito/SvS) (⭐ 53 stars)

**Abstract:**

Reinforcement Learning with Verifiable Rewards (RLVR) has recently emerged as
a key paradigm for post-training Large Language Models (LLMs), particularly for
complex reasoning tasks. However, vanilla RLVR training has been shown to
improve Pass@1 performance at the expense of policy entropy, leading to reduced
generation diversity and limiting the Pass@k performance, which typically
represents the upper bound of LLM reasoning capability. In this paper, we
systematically analyze the policy's generation diversity from the perspective
of training problems and find that augmenting and updating training problems
helps mitigate entropy collapse during training. Based on these observations,
we propose an online Self-play with Variational problem Synthesis (SvS)
strategy for RLVR training, which uses the policy's correct solutions to
synthesize variational problems while ensuring their reference answers remain
identical to the originals. This self-improving strategy effectively maintains
policy entropy during training and substantially improves Pass@k compared with
standard RLVR, sustaining prolonged improvements and achieving absolute gains
of 18.3% and 22.8% in Pass@32 performance on the competition-level AIME24 and
AIME25 benchmarks. Experiments on 12 reasoning benchmarks across varying model
sizes from 3B to 32B consistently demonstrate the generalizability and
robustness of SvS.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reinforcement learning with verifiable rewards (RLVR), which is highly relevant to the query's focus on verification and validation of reasoning in LLMs. The proposed Self-play with Variational problem Synthesis (SvS) strategy enhances reasoning diversity and correctness by synthesizing problems based on correct solutions. This aligns with the query's interest in metrics for reasoning correctness, verification-based feedback, and methods for detecting errors or invalid reasoning steps. The paper also provides insights into improving reasoning diversity while maintaining logical consistency.

**Key Connections to Your Query:**
- Reinforcement learning with verifiable rewards (RLVR)
- Self-play for reasoning refinement
- Problem synthesis for reasoning diversity

**Potential Value:**

The researcher could leverage the SvS strategy to design frameworks for reasoning validation and refinement in LLMs, as well as explore its applicability to autoformalization and logical consistency checks.

---

## Paper 261: End-to-End Agentic RAG System Training for Traceable Diagnostic
  Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2508.15746

**Authors:** Qiaoyu Zheng, Yuze Sun, Chaoyi Wu, Weike Zhao, Pengcheng Qiu (and 5 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.15746)
- [arXiv](https://arxiv.org/abs/2508.15746)
- [GitHub](https://github.com/MAGIC-AI4Med/Deep-DxSearch) (⭐ 80 stars)

**Abstract:**

Accurate diagnosis with medical large language models is hindered by
knowledge gaps and hallucinations. Retrieval and tool-augmented methods help,
but their impact is limited by weak use of external knowledge and poor
feedback-reasoning traceability. To address these challenges, We introduce
Deep-DxSearch, an agentic RAG system trained end-to-end with reinforcement
learning (RL) that enables steer tracebale retrieval-augmented reasoning for
medical diagnosis. In Deep-DxSearch, we first construct a large-scale medical
retrieval corpus comprising patient records and reliable medical knowledge
sources to support retrieval-aware reasoning across diagnostic scenarios. More
crutially, we frame the LLM as the core agent and the retrieval corpus as its
environment, using tailored rewards on format, retrieval, reasoning structure,
and diagnostic accuracy, thereby evolving the agentic RAG policy from
large-scale data through RL.
  Experiments demonstrate that our end-to-end agentic RL training framework
consistently outperforms prompt-engineering and training-free RAG approaches
across multiple data centers. After training, Deep-DxSearch achieves
substantial gains in diagnostic accuracy, surpassing strong diagnostic
baselines such as GPT-4o, DeepSeek-R1, and other medical-specific frameworks
for both common and rare disease diagnosis under in-distribution and
out-of-distribution settings. Moreover, ablation studies on reward design and
retrieval corpus components confirm their critical roles, underscoring the
uniqueness and effectiveness of our approach compared with traditional
implementations. Finally, case studies and interpretability analyses highlight
improvements in Deep-DxSearch's diagnostic policy, providing deeper insight
into its performance gains and supporting clinicians in delivering more
reliable and precise preliminary diagnoses. See
https://github.com/MAGIC-AI4Med/Deep-DxSearch.

### 🎯 Relevance Analysis

**Reasoning:**

Deep-DxSearch is highly relevant as it directly addresses traceable reasoning and feedback mechanisms in LLMs, particularly in diagnostic scenarios. The use of reinforcement learning to train retrieval-augmented reasoning systems aligns closely with the query's focus on verification-based feedback for self-reflection and refinement. The tailored rewards for reasoning structure and diagnostic accuracy could inspire metrics for logical correctness, faithfulness, and groundedness. Additionally, the emphasis on traceability and ablation studies provides valuable insights into error detection and refinement processes.

**Key Connections to Your Query:**
- Traceable reasoning and feedback mechanisms
- Tailored rewards for reasoning structure and accuracy
- Insights into error detection and refinement processes

**Potential Value:**

The researcher can gain critical insights into designing traceable reasoning systems, leveraging reinforcement learning for feedback-based refinement, and developing metrics for logical correctness and groundedness.

---

## Paper 262: CARFT: Boosting LLM Reasoning via Contrastive Learning with Annotated
  Chain-of-Thought-based Reinforced Fine-Tuning

**Relevance Score:** 9/10

**Paper ID:** 2508.15868

**Authors:** Wenqiao Zhu, Ji Liu, Rongjuncheng Zhang, Haipang Wu, Yulun Zhang

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.15868)
- [arXiv](https://arxiv.org/abs/2508.15868)
- [GitHub](https://github.com/WNQzhu/CARFT) (⭐ 2 stars)

**Abstract:**

Reasoning capability plays a significantly critical role in the the broad
applications of Large Language Models (LLMs). To enhance the reasoning
performance of LLMs, diverse Reinforcement Learning (RL)-based fine-tuning
approaches have been proposed to address the limited generalization capability
of LLMs trained solely via Supervised Fine-Tuning (SFT). Despite their
effectiveness, two major limitations hinder the advancement of LLMs. First,
vanilla RL-based approaches ignore annotated Chain-of-Thought (CoT) and
incorporate unstable reasoning path sampling, which typically results in model
collapse, unstable training process, and suboptimal performance. Second,
existing SFT approaches generally overemphasize the annotated CoT, potentially
leading to performance degradation due to insufficient exploitation of
potential CoT. In this paper, we propose a Contrastive learning with annotated
CoT-based Reinforced Fine-Tuning approach, i.e., , to enhance the
reasoning performance of LLMs while addressing the aforementioned limitations.
Specifically, we propose learning a representation for each CoT. Based on this
representation, we design novel contrastive signals to guide the fine-tuning
process. Our approach not only fully exploits the available annotated CoT but
also stabilizes the fine-tuning procedure by incorporating an additional
unsupervised learning signal. We conduct comprehensive experiments and in-depth
analysis with three baseline approaches, two foundation models, and two
datasets to demonstrate significant advantages of  in terms of
robustness, performance (up to 10.15\%), and efficiency (up to 30.62\%). Code
is available at https://github.com/WNQzhu/CARFT.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it directly addresses improving reasoning performance in LLMs using annotated Chain-of-Thought (CoT) and Reinforced Fine-Tuning. The proposed CARFT approach introduces contrastive learning signals and stabilizes the fine-tuning process, which aligns with the user's interest in autoformalization of CoT, metrics for reasoning correctness, and verification-based feedback mechanisms. The methodological advancements in leveraging annotated CoT and unsupervised learning signals could provide valuable insights for detecting errors and refining reasoning processes in LLMs.

**Key Connections to Your Query:**
- Annotated Chain-of-Thought for reasoning improvement
- Contrastive learning signals for fine-tuning
- Stabilization of reasoning processes

**Potential Value:**

The researcher can learn techniques for enhancing reasoning performance, stabilizing reasoning paths, and leveraging annotated CoT for verification and refinement of reasoning in LLMs.

---

## Paper 263: Hermes 4 Technical Report

**Relevance Score:** 9/10

**Paper ID:** 2508.18255

**Authors:** Ryan Teknium, Roger Jin, Jai Suphavadeeprasit, Dakota Mahan, Jeffrey Quesnelle (and 4 more)

**Institutions:** NousResearch

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.18255)
- [arXiv](https://arxiv.org/abs/2508.18255)

**Abstract:**

We present Hermes 4, a family of hybrid reasoning models that combine
structured, multi-turn reasoning with broad instruction-following ability. We
describe the challenges encountered during data curation, synthesis, training,
and evaluation, and outline the solutions employed to address these challenges
at scale. We comprehensively evaluate across mathematical reasoning, coding,
knowledge, comprehension, and alignment benchmarks, and we report both
quantitative performance and qualitative behavioral analysis. To support open
research, all model weights are published publicly at
https://huggingface.co/collections/NousResearch/hermes-4-collection-68a731bfd452e20816725728

### 🎯 Relevance Analysis

**Reasoning:**

Hermes 4 directly addresses hybrid reasoning models that combine structured, multi-turn reasoning with instruction-following abilities. The paper evaluates reasoning across mathematical, coding, and knowledge benchmarks, providing both quantitative and qualitative insights. This aligns closely with the user's query on verifying and validating reasoning in LLMs and autonomous agents. The detailed discussion on challenges in data curation, synthesis, training, and evaluation offers valuable methodological insights for reasoning validation. Additionally, the open publication of model weights supports experimentation and further research.

**Key Connections to Your Query:**
- Hybrid reasoning models combining structured reasoning and instruction-following
- Evaluation across diverse reasoning benchmarks
- Insights into data curation, synthesis, and evaluation challenges

**Potential Value:**

The researcher can leverage the hybrid reasoning framework and evaluation methodologies to develop metrics for reasoning correctness and logical consistency. The open publication of model weights enables practical experimentation and adaptation of the techniques for reasoning validation tasks.

---

## Paper 264: Understanding Tool-Integrated Reasoning

**Relevance Score:** 9/10

**Paper ID:** 2508.19201

**Authors:** Heng Lin, Zhongwen Xu

**Institutions:** Tencent

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.19201)
- [arXiv](https://arxiv.org/abs/2508.19201)

**Abstract:**

We study why Tool-Integrated Reasoning (TIR) makes Large Language Models
(LLMs) more capable. While LLMs integrated with tools like Python code
interpreters show great promise, a principled theory explaining why this
paradigm is effective has been missing. This work provides the first formal
proof that TIR fundamentally expands an LLM's capabilities. We demonstrate that
tools enable a strict expansion of the model's empirical and feasible support,
breaking the capability ceiling of pure-text models by unlocking
problem-solving strategies that are otherwise impossible or intractably
verbose. To guide model behavior without compromising training stability and
performance, we also introduce Advantage Shaping Policy Optimization (ASPO), a
novel algorithm that directly modifies the advantage function to guide the
policy behavior. We conduct comprehensive experiments on challenging
mathematical benchmarks, leveraging a Python interpreter as the external tool.
Our results show that the TIR model decisively outperforms its pure-text
counterpart on the pass@k metric. Crucially, this advantage is not confined to
computationally-intensive problems but extends to those requiring significant
abstract insight. We further identify the emergent cognitive patterns that
illustrate how models learn to think with tools. Finally, we report improved
tool usage behavior with early code invocation and much more interactive turns
with ASPO. Overall, our work provides the first principled explanation for
TIR's success, shifting the focus from the mere fact that tools work to why and
how they enable more powerful reasoning.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses reasoning in LLMs, focusing on Tool-Integrated Reasoning (TIR) and providing a formal explanation of why integrating external tools enhances reasoning capabilities. The introduction of Advantage Shaping Policy Optimization (ASPO) to guide model behavior aligns closely with the user's interest in verification-based feedback for refinement. The paper also explores emergent cognitive patterns and improved tool usage, which are highly relevant to understanding and validating reasoning processes in LLMs. While it does not explicitly discuss neuro-symbolic approaches or formal methods, its insights into reasoning augmentation and validation are highly valuable.

**Key Connections to Your Query:**
- Tool-Integrated Reasoning for enhanced capabilities
- Advantage Shaping Policy Optimization for guided refinement
- Emergent cognitive patterns in reasoning

**Potential Value:**

The researcher can gain critical insights into how external tools expand reasoning capabilities, methods for guiding model behavior, and emergent patterns in reasoning validation.

---

## Paper 265: If We May De-Presuppose: Robustly Verifying Claims through
  Presupposition-Free Question Decomposition

**Relevance Score:** 9/10

**Paper ID:** 2508.16838

**Authors:** Shubhashis Roy Dipta, Francis Ferraro

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.16838)
- [arXiv](https://arxiv.org/abs/2508.16838)
- [GitHub](https://github.com/dipta007/De-Presuppose) (⭐ 0 stars)

**Abstract:**

Prior work has shown that presupposition in generated questions can introduce
unverified assumptions, leading to inconsistencies in claim verification.
Additionally, prompt sensitivity remains a significant challenge for large
language models (LLMs), resulting in performance variance as high as 3-6%.
While recent advancements have reduced this gap, our study demonstrates that
prompt sensitivity remains a persistent issue. To address this, we propose a
structured and robust claim verification framework that reasons through
presupposition-free, decomposed questions. Extensive experiments across
multiple prompts, datasets, and LLMs reveal that even state-of-the-art models
remain susceptible to prompt variance and presupposition. Our method
consistently mitigates these issues, achieving up to a 2-5% improvement.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses claim verification and reasoning in LLMs, focusing on mitigating presupposition and prompt sensitivity issues. The proposed framework for decomposing presupposition-free questions aligns closely with the user's interest in logical consistency checks and verification-based feedback. The structured approach to reasoning and the experimental analysis of prompt variance provide valuable insights into improving reasoning correctness and robustness in LLMs.

**Key Connections to Your Query:**
- Claim verification
- Presupposition-free reasoning
- Prompt sensitivity analysis

**Potential Value:**

The researcher can leverage the structured decomposition framework and experimental findings to refine methods for detecting errors and improving logical consistency in reasoning processes.

---

## Paper 266: Select to Know: An Internal-External Knowledge Self-Selection Framework
  for Domain-Specific Question Answering

**Relevance Score:** 9/10

**Paper ID:** 2508.15213

**Authors:** Bolei He, Xinran He, Run Shao, Shanfu Shu, Xianwei Xue (and 3 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.15213)
- [arXiv](https://arxiv.org/abs/2508.15213)

**Abstract:**

Large Language Models (LLMs) perform well in general QA but often struggle in
domain-specific scenarios. Retrieval-Augmented Generation (RAG) introduces
external knowledge but suffers from hallucinations and latency due to noisy
retrievals. Continued pretraining internalizes domain knowledge but is costly
and lacks cross-domain flexibility. We attribute this challenge to the
long-tail distribution of domain knowledge, which leaves partial yet useful
internal knowledge underutilized. We further argue that knowledge acquisition
should be progressive, mirroring human learning: first understanding concepts,
then applying them to complex reasoning. To address this, we propose Selct2Know
(S2K), a cost-effective framework that internalizes domain knowledge through an
internal-external knowledge self-selection strategy and selective supervised
fine-tuning. We also introduce a structured reasoning data generation pipeline
and integrate GRPO to enhance reasoning ability. Experiments on medical, legal,
and financial QA benchmarks show that S2K consistently outperforms existing
methods and matches domain-pretrained LLMs with significantly lower cost.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant as it addresses reasoning in domain-specific question answering and proposes a structured reasoning data generation pipeline, which aligns closely with the user's query on reasoning validation and correctness. The framework introduced (S2K) tackles hallucinations and reasoning challenges, and the integration of GRPO for enhancing reasoning ability is particularly relevant to verification-based feedback and refinement mechanisms. Additionally, the paper's focus on progressive knowledge acquisition mirrors the user's interest in autoformalization of chain-of-thought and metrics for reasoning correctness.

**Key Connections to Your Query:**
- Structured reasoning data generation pipeline
- Integration of GRPO for reasoning enhancement
- Strategies to mitigate hallucinations and improve reasoning accuracy

**Potential Value:**

The researcher can learn about progressive knowledge acquisition strategies, structured reasoning pipelines, and methods to enhance reasoning ability, which could directly inform their work on metrics for logical correctness and groundedness.

---

## Paper 267: QueryBandits for Hallucination Mitigation: Exploiting Semantic Features
  for No-Regret Rewriting

**Relevance Score:** 9/10

**Paper ID:** 2508.16697

**Authors:** Nicole Cho, William Watson, Alec Koppel, Sumitra Ganesh, Manuela Veloso

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.16697)
- [arXiv](https://arxiv.org/abs/2508.16697)

**Abstract:**

Advanced reasoning capabilities in Large Language Models (LLMs) have caused
higher hallucination prevalence; yet most mitigation work focuses on
after-the-fact filtering rather than shaping the queries that trigger them. We
introduce QueryBandits, a bandit framework that designs rewrite strategies to
maximize a reward model, that encapsulates hallucination propensity based upon
the sensitivities of 17 linguistic features of the input query-and therefore,
proactively steer LLMs away from generating hallucinations. Across 13 diverse
QA benchmarks and 1,050 lexically perturbed queries per dataset, our top
contextual QueryBandit (Thompson Sampling) achieves an 87.5% win rate over a
no-rewrite baseline and also outperforms zero-shot static prompting
("paraphrase" or "expand") by 42.6% and 60.3% respectively. Therefore, we
empirically substantiate the effectiveness of QueryBandits in mitigating
hallucination via the intervention that takes the form of a query rewrite.
Interestingly, certain static prompting strategies, which constitute a
considerable number of current query rewriting literature, have a higher
cumulative regret than the no-rewrite baseline, signifying that static rewrites
can worsen hallucination. Moreover, we discover that the converged per-arm
regression feature weight vectors substantiate that there is no single rewrite
strategy optimal for all queries. In this context, guided rewriting via
exploiting semantic features with QueryBandits can induce significant shifts in
output behavior through forward-pass mechanisms, bypassing the need for
retraining or gradient-based adaptation.

### 🎯 Relevance Analysis

**Reasoning:**

This paper directly addresses hallucination mitigation in LLMs, which is a key component of the user's query. The QueryBandits framework introduces a proactive approach to steer LLMs away from generating hallucinations by exploiting semantic features and designing query rewrite strategies. The empirical results and linguistic feature analysis provide actionable insights into detecting and addressing errors in reasoning and decision-making. This work is highly relevant for developing metrics for reasoning correctness and verification-based feedback mechanisms.

**Key Connections to Your Query:**
- Proactive hallucination mitigation via query rewrite strategies
- Empirical analysis of linguistic features affecting hallucination propensity

**Potential Value:**

The researcher could leverage the QueryBandits framework to explore methods for detecting hallucinations and invalid reasoning steps, as well as refine metrics for logical correctness and faithfulness.

---

## Paper 268: rStar2-Agent: Agentic Reasoning Technical Report

**Relevance Score:** 9/10

**Paper ID:** 2508.20722

**Authors:** Ning Shang, Yifei Liu, Yi Zhu, Li Lyna Zhang, Weijiang Xu (and 10 more)

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.20722)
- [arXiv](https://arxiv.org/abs/2508.20722)
- [GitHub](https://github.com/microsoft/rStar) (⭐ 1376 stars)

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

This paper is highly relevant as it directly addresses reasoning in LLMs, particularly through agentic reinforcement learning. It introduces methods for reasoning verification, refinement, and self-reflection, such as reflecting on code execution feedback and autonomously exploring and verifying intermediate steps. The use of agentic RL, the Resample-on-Correct rollout strategy, and efficient training recipes align closely with the query's focus on verification-based feedback, metrics for reasoning correctness, and approaches to detect errors or invalid steps in chain-of-thought reasoning. Additionally, the paper discusses generalization to alignment and scientific reasoning, which further enhances its relevance.

**Key Connections to Your Query:**
- Agentic reinforcement learning for reasoning refinement
- Verification-based feedback for self-reflection
- Metrics for reasoning correctness and error detection

**Potential Value:**

The researcher can gain critical insights into advanced methods for reasoning validation, including agentic RL strategies, efficient training recipes, and approaches for detecting and refining reasoning errors. This paper provides both methodological and conceptual frameworks directly applicable to the query domain.

---

## Paper 269: Persuasion Dynamics in LLMs: Investigating Robustness and Adaptability
  in Knowledge and Safety with DuET-PD

**Relevance Score:** 9/10

**Paper ID:** 2508.17450

**Authors:** Bryan Chen Zhengyu Tan, Daniel Wai Kit Chin, Zhengyuan Liu, Nancy F. Chen, Roy Ka-Wei Lee

**Institutions:** 

**Links:**
- [HuggingFace](https://huggingface.co/papers/2508.17450)
- [arXiv](https://arxiv.org/abs/2508.17450)
- [GitHub](https://github.com/Social-AI-Studio/DuET-PD) (⭐ 2 stars)

**Abstract:**

Large Language Models (LLMs) can struggle to balance gullibility to
misinformation and resistance to valid corrections in persuasive dialogues, a
critical challenge for reliable deployment. We introduce DuET-PD (Dual
Evaluation for Trust in Persuasive Dialogues), a framework evaluating
multi-turn stance-change dynamics across dual dimensions: persuasion type
(corrective/misleading) and domain (knowledge via MMLU-Pro, and safety via
SALAD-Bench). We find that even a state-of-the-art model like GPT-4o achieves
only 27.32% accuracy in MMLU-Pro under sustained misleading persuasions.
Moreover, results reveal a concerning trend of increasing sycophancy in newer
open-source models. To address this, we introduce Holistic DPO, a training
approach balancing positive and negative persuasion examples. Unlike prompting
or resist-only training, Holistic DPO enhances both robustness to
misinformation and receptiveness to corrections, improving
Llama-3.1-8B-Instruct's accuracy under misleading persuasion in safety contexts
from 4.21% to 76.54%. These contributions offer a pathway to developing more
reliable and adaptable LLMs for multi-turn dialogue. Code is available at
https://github.com/Social-AI-Studio/DuET-PD.

### 🎯 Relevance Analysis

**Reasoning:**

This paper is highly relevant to the user's query as it directly addresses robustness and adaptability in reasoning dynamics within LLMs, particularly in the context of persuasive dialogues. The introduction of the DuET-PD framework for evaluating stance-change dynamics and the Holistic DPO training approach aligns closely with the user's interest in metrics for reasoning correctness, logical consistency, and detecting errors or invalid steps in reasoning. The focus on balancing receptiveness to corrections and resistance to misinformation provides critical insights for verification-based feedback mechanisms and self-reflection in autonomous agents.

**Key Connections to Your Query:**
- Evaluation framework for reasoning dynamics in persuasive dialogues
- Holistic DPO training approach for improving reasoning robustness and adaptability
- Metrics for stance-change accuracy and resistance to misinformation

**Potential Value:**

The researcher can use the DuET-PD framework and Holistic DPO approach as a foundation for developing automated metrics rubrics and feedback mechanisms to enhance reasoning correctness, faithfulness, and groundedness in LLMs and autonomous agents.

---

