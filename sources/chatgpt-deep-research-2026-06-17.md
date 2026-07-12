# Frontier Lab Readiness Source Acquisition Report

## Direct Vlad and episode-adjacent sources

This section prioritizes sources that are either directly authored by Vlad Feinberg or tightly adjacent to the Peterman Pod episode. One important limitation: I was able to verify the episode’s existence, framing, timestamps, and linked references, but I did **not** recover a browsable official transcript page for the episode in this pass. That means the episode is a strong **source lead**, but not yet a strong **verbatim-claim source** unless you manually fetch the transcript or watch the video. citeturn8search0turn35view0

| Title | Author or speaker | Date | URL | Why it matters | Claim families to extract | Confidence |
|---|---|---:|---|---|---|---|
| *Google DeepMind Pre-Training Lead: How To Land a Job at a Frontier Lab \| Vlad Feinberg* | Ryan Peterman interviewing Vlad Feinberg | 2026-06-15 | Source link citeturn8search0 | Best episode-adjacent acquisition source. It confirms topic scope and gives timestamps for “skills frontier labs need,” “difference between AI research and engineering,” “domains that matter,” “marketing yourself,” “concrete steps engineers can take,” and “overview of pre-training areas.” citeturn8search0 | frontier-lab hiring, research-vs-engineering, portfolio signaling, pretraining area map | **Medium** because I verified metadata but not transcript text |
| *How to Land a Job at a Frontier Lab* | Vlad Feinberg | linked from episode metadata; URL path indicates 2026-05-10 | Episode-linked reference citeturn8search0turn5search1 | This is the other primary source you explicitly named. The episode metadata links it directly as a referenced resource. Because I did not fully fetch the page contents in this pass, it should be treated as a **must-ingest next**, not yet as fully extracted canon. citeturn8search0turn5search1 | explicit career advice, readiness criteria, skill prioritization | **Medium** for existence; **Low** for detailed extraction pending direct fetch |
| *Gemini Flash Pretraining* | Vlad Feinberg | 2025-04-24 | Source link citeturn9search1 | This is Vlad’s most important public written source for pretraining, inference-aware scaling, and what research remains tractable outside giant labs. He explicitly frames the write-up as a collation of public work plus industry commentary, and highlights quantization, kernels, FunSearch-style search, and statistical rigor for scaling laws as promising academic directions. citeturn9search1turn37view1 | scaling laws, inference-aware scaling, Flash constraints, quantization, kernels, research opportunities | **High** |
| *Gemini Pretraining* slide deck PDF | Vlad Feinberg | Apr. 2025 | Source link citeturn36view0 | High-value structured source because it makes several public claims more explicit than the blog summary. It states that DeepMind time is heavily spent on multimodal and synthetic data, that real-time use cases push toward smaller models, and that “developing hardware-focused kernels is the hot-loop for research now.” It also explicitly lists quantization, distillation, serving-friendly model design, and statistical improvements to scaling laws as frontier directions. citeturn36view0turn37view1 | direct Vlad claims on data, research priorities, inference-aware scaling, kernels, quantization, distillation | **High** |
| *Distillation Walkthrough* | Vlad Feinberg | 2024-02-04 | Source link citeturn9search0 | Best direct Vlad source for distillation. He describes distillation as “critical” for improving quality while keeping serving latency constant and offers a specific interpretive thesis: part of the benefit may come from variance reduction via softened labels. citeturn9search0 | distillation, serving-latency tradeoffs, theory intuition | **High** |
| *About* | Vlad Feinberg | crawled 2026 | Source link citeturn9search2 | Useful for verifying Vlad’s public self-description: Princeton CS, Berkeley RISELab PhD dropout, Head of ML at Sisu, Google Research/Cerebra, and then Google DeepMind working on Gemini pretraining. It is a grounding source for credibility and career-path claims. citeturn9search2 | career path, prior systems/ML background, research-engineering profile | **High** |

### High-yield extraction notes

The strongest direct-written evidence from Vlad, available right now, is the **Gemini Flash Pretraining** post plus the **Princeton slide deck**. Those two sources already support several likely ledger families: inference-aware scaling, quantization and kernel work as tractable research, synthetic and multimodal data as major practical frontier work, and the idea that real-time product constraints can favor smaller models than pure training-optimal laws would suggest. citeturn9search1turn36view0turn37view1

The missing piece is the **full text of “How to Land a Job at a Frontier Lab”** and the **episode transcript**. Until both are ingested directly, you should avoid attributing detailed career prescriptions to Vlad unless they are also stated in his public slides or other public writing. citeturn8search0turn35view0

## Official job-market sources

The clearest validation signal for frontier-lab-readiness claims is what labs are currently hiring for. Across OpenAI, Anthropic, Google DeepMind, xAI, Mistral, Cohere, and NVIDIA, the official postings repeatedly demand some combination of: large-scale inference systems, GPU performance engineering, low-level kernels, distributed training or serving, quantization, batching/scheduling/KV-cache reasoning, and the ability to translate research ideas into scalable systems. citeturn10search3turn11search0turn12search2turn14search5turn15search1turn18search1turn19search1turn17search1

| Organization | Role title | Date accessed or posting date | URL | Quoted or paraphrased requirements | Claim families supported | Relevance to frontier-lab-readiness |
|---|---|---:|---|---|---|---|
| Google DeepMind | Research Engineer, Pretraining, DeepMind | Accessed 2026-06-17 | Source link citeturn14search5 | Requires experience with **inference-optimized model design**; preferred qualifications include improving **quality and training/serving efficiency** of large transformer models and fine-tuning large models. citeturn14search5 | inference-aware model design, pretraining, serving efficiency | Strong corroboration that pretraining roles care about serving efficiency, not just raw training |
| Google DeepMind | Research Engineer | Accessed 2026-06-17 | Source link citeturn14search1 | Requires algorithm design for ML, statistical analysis, Python or C++, TensorFlow or JAX, and software engineering for large-scale ML projects; responsibilities include translating research concepts into robust scalable code and collaborating closely with research scientists. citeturn14search1 | research engineering, JAX, large-scale ML software | Strong corroboration for “research engineer = research + productionizable systems” |
| OpenAI | TL, Research Inference | Accessed 2026-06-17 | Source link citeturn10search3 | Calls for high-performance inference runtimes, memory management, batching, scheduling, distributed inference across GPUs, inference-critical operators and kernels, and profiling/benchmarking. It explicitly says the role sits at the intersection of model research and systems engineering. citeturn10search3 | inference runtime, kernels, distributed inference, research-enabling systems | Very strong corroboration |
| OpenAI | Software Engineer, Inference – AMD GPU Enablement | Accessed 2026-06-17 | Source link citeturn12search2 | Requires writing or porting GPU kernels using HIP, CUDA, or Triton; familiarity with NCCL/RCCL; distributed inference; and contributions to Triton or vLLM are listed as nice-to-have. citeturn12search2 | kernels, accelerators, Triton, vLLM, collectives | Strong corroboration that open-source infra work is directly legible to frontier labs |
| OpenAI | Software Engineer, Model Inference | Accessed 2026-06-17 | Source link citeturn10search7 | Focuses on optimizing the largest models for high-volume, low-latency production and research environments, introducing new techniques that improve latency, throughput, and efficiency, and maximizing GPU FLOPs and memory use. citeturn10search7 | inference efficiency, GPU utilization, production-serving | Strong corroboration |
| Anthropic | Performance Engineer, Inference Systems | Accessed 2026-06-17 | Source link citeturn11search0 | Anthropic describes a stack spanning accelerator kernels, model servers, distributed routing, autoscaling, and capacity management; preferred qualifications include LLM serving, GPU or TPU performance concepts, quantization, collective communication, and tail-latency engineering. citeturn11search0 | inference systems, accelerators, quantization, distributed systems | Strong corroboration |
| Anthropic | Performance Engineer, GPU | Accessed 2026-06-17 | Source link citeturn11search3 | Seeks people to maximize GPU utilization and performance “at unprecedented scale,” including custom kernel development and distributed system architectures. citeturn11search3 | GPU kernels, performance engineering, scale | Strong corroboration |
| Anthropic | Open roles page | Accessed 2026-06-17 | Source link citeturn11search1 | The open roles inventory includes **Research Engineer, Pretraining**, **Research Engineer, Pretraining Scaling**, **Research Engineer, Science of Scaling**, **Research Engineer, Performance RL**, and several inference/performance roles. citeturn11search1 | pretraining, scaling science, inference/performance | Strong contextual corroboration |
| xAI | Member of Technical Staff – Inference | Accessed 2026-06-17 | Source link citeturn15search1 | Explicitly asks for GPU inference engines such as **vLLM, SGLang, Triton, TensorRT-LLM**, plus experience with batch scheduling, global KV cache, quantization, speculative decoding, distillation, code generation, and CI/CD for inference. citeturn15search1 | vLLM, SGLang, TensorRT-LLM, KV cache, speculative decoding, distillation | Among the strongest corroborating sources in the whole set |
| xAI | Member of Technical Staff – Reasoning | Accessed 2026-06-17 | Source link citeturn15search2 | Calls for building distributed RL systems and techniques for inference-time compute such as tree search and planning. citeturn15search2 | inference-time compute, RL systems | Corroborates the growing relevance of reasoning-time systems work |
| Mistral AI | Research Engineer, Machine Learning | Accessed 2026-06-17 | Source link citeturn18search1 | Requires large-scale ML codebases, PyTorch/JAX/TensorFlow, distributed training (DeepSpeed/FSDP/SLURM/K8s), robust tools for researchers, and experiments on thousands of GPUs; CUDA is a bonus. citeturn18search1 | distributed training, research engineering, platform vs embedded RE | Strong corroboration |
| Mistral AI | Open-Source Software, Machine Learning Engineer | Accessed 2026-06-17 | Source link citeturn18search0 | Values contributions to PyTorch, JAX, vLLM, Transformers, and other open-source libraries; role explicitly bridges research and production. citeturn18search0 | OSS proof-of-work, vLLM, research-to-production bridge | Strong corroboration for portfolio strategy |
| Cohere | Lead Member of Technical Staff, Inference Infrastructure | Accessed 2026-06-17 | Source link citeturn19search1 | Confirms a dedicated inference model-serving organization at a frontier-model company. citeturn19search1 | inference infrastructure | Contextual corroboration |
| Cohere | Staff Research Engineer, Model Efficiency | Accessed 2026-06-17 | Source link citeturn19search6 | Confirms model efficiency as a named research-engineering function. citeturn19search6 | model efficiency, systems-minded RE work | Contextual corroboration |
| Cohere | Research Engineer | Accessed 2026-06-17 | Source link citeturn19search2 | Emphasizes building experiments, debugging models, scaling training pipelines, and infrastructure that supports research programs; mentions distributed training, RLHF, finetuning, and evaluation frameworks. citeturn19search2 | research engineering, scaling pipelines, RLHF | Strong corroboration |
| NVIDIA | Principal Software Engineer, TensorRT-LLM | Accessed 2026-06-17 | Source link citeturn17search1 | Role is to architect robust inferencing software that scales across platforms for functionality and performance. citeturn17search1 | production inference, LLM serving stack | Strong corroboration |
| NVIDIA | Senior Software Engineer – TensorRT Edge-LLM | Accessed 2026-06-17 | Source link citeturn17search4 | Calls for speculative decoding, LoRA, MoE, KV cache management, and compiler/runtime optimizations for transformer-based models on constrained real-time platforms. citeturn17search4 | KV cache, MoE serving, speculation, edge inference | Very strong corroboration |
| NVIDIA | Deep Learning Software Engineer, LLM Performance – New College Grad 2026 | Accessed 2026-06-17 | Source link citeturn17search5 | Explicitly names TensorRT-LLM, vLLM, SGLang, Triton, CUDA kernels, and performance modeling as part of the work. citeturn17search5 | vLLM, SGLang, TensorRT-LLM, Triton, kernels | Strong corroboration for early-career signaling |

### Job-market readout

The job-market evidence strongly supports a ledger proposition that **frontier-lab-readiness is increasingly a hybrid of research taste and systems depth**, especially around inference, kernel-level performance, distributed runtimes, and accelerator-aware implementation. It does **not** support a simplistic proposition that frontier labs only hire pure theorists or only publish-heavy academics. Instead, many of the public roles look explicitly like “translate research into performant systems.” citeturn10search3turn14search1turn18search1turn19search2

Two caveats matter. First, these are public openings, not the full hidden market. Second, public postings are biased toward what companies can say openly; proprietary taste signals are often stricter than what appears on the page. citeturn11search1turn15search1

## Technical primary sources

The acquisition target here is not “all important LLM papers,” but the subset that most directly supports or constrains Vlad-style claims about the frontier: scaling laws, inference-aware scaling, distillation, quantization, kernels, serving systems, KV-cache engineering, routed models, and training/inference efficiency. The table below emphasizes **primary papers and official docs**. citeturn24academia28turn23academia48turn23search0turn31search1turn31academia36

| Title | Authors or org | Date | URL | Core claims | Claim families supported | Effect on Vlad-style claims |
|---|---|---:|---|---|---|---|
| *Scaling Laws for Neural Language Models* | OpenAI / Kaplan et al. | 2020 | Source link citeturn26academia51turn26search0 | Loss follows power-law scaling with model size, data size, and compute; compute-optimal training in this framework favors larger models with relatively modest data growth. citeturn26academia51 | Kaplan scaling laws, historical baseline | **Historical baseline** that Vlad explicitly contrasts |
| *Training Compute-Optimal Large Language Models* | DeepMind / Hoffmann et al. | 2022 | Source link citeturn27academia33 | Chinchilla argues many large models were undertrained and that compute-optimal scaling calls for model size and training tokens to scale roughly equally; Chinchilla beat larger models while being smaller and trained longer. citeturn27academia33 | Chinchilla, compute-optimal pretraining, inference cost implications | **Strong corroboration** |
| *Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws* | Sardana et al. | 2024 | Source link citeturn27academia35 | If inference demand is large, then the deployment-optimal model can be **smaller and trained longer** than Chinchilla-optimal. citeturn27academia35 | inference-aware scaling, business-cost-aware scaling | **Strong corroboration** of Vlad’s inference-aware framing |
| *PaLM: Scaling Language Modeling with Pathways* | Google / Chowdhery et al. | 2022 | Source link citeturn26academia48 | PaLM 540B was trained on 6144 TPU v4 chips using Pathways and achieved strong few-shot results, showcasing what very large-scale training and TPU systems look like in practice. citeturn26academia48 | PaLM, frontier-scale training, TPU systems | **Contextualizes** the scale of frontier systems work |
| *Efficiently Scaling Transformer Inference* | Google / Pope et al. | 2022 | Source link citeturn38academia37 | Develops partitioning and low-level optimizations for large transformer inference on TPU v4; reports 29 ms/token at low batch and 76% MFU at large-batch input processing on PaLM 540B while supporting long context with MQA. citeturn38academia37 | inference serving, MFU, partitioning, MQA, long-context efficiency | **Strong corroboration** |
| *Efficient Memory Management for Large Language Model Serving with PagedAttention* | UC Berkeley / vLLM authors | 2023 | Source link citeturn24academia28 | Introduces PagedAttention and vLLM; claims near-zero waste in KV-cache memory and 2–4× throughput gains over prior systems at similar latency. citeturn24academia28 | vLLM, KV cache, serving, memory management | **Strong corroboration** |
| *SGLang: Efficient Execution of Structured Language Model Programs* | UC Berkeley et al. | 2023 | Source link citeturn23academia48 | Introduces a frontend/runtime for structured LM programs and runtime optimizations such as RadixAttention for KV-cache reuse and compressed FSMs for structured decoding; reports up to 6.4× throughput gains on tested workloads. citeturn23academia48 | SGLang, KV-cache reuse, agentic program execution | **Strong corroboration** |
| *NVIDIA TensorRT-LLM* docs | NVIDIA | current docs | Source link citeturn23search0 | Official docs describe TensorRT-LLM as a toolkit for defining LLMs, building optimized TensorRT engines, and executing them efficiently on NVIDIA GPUs; features include in-flight batching, paged attention, and quantization. citeturn23search0 | TensorRT-LLM, serving, quantization, batching | **Strong corroboration** |
| *NVIDIA Dynamo Platform* | NVIDIA | current docs | Source link citeturn23search2 | Officially frames Dynamo as a modular, low-latency inference framework with distributed scheduling, routing, optimized memory management, and disaggregated serving for generative AI. citeturn23search2 | inference framework, routing, disaggregated serving | **Corroboration** |
| *Pallas: a JAX kernel language* | JAX documentation | current docs | Source link citeturn31search1 | Pallas is an experimental JAX extension for custom GPU and TPU kernels, giving fine-grained control while retaining JAX ergonomics. citeturn31search1 | JAX Pallas, custom kernels, TPU/GPU | **Corroboration** |
| *ThunderKittens: Simple, Fast, and Adorable AI Kernels* | HazyResearch / Spector et al. | 2024 | Source link citeturn31academia36turn31search0 | Presents a framework for writing performant AI kernels; reports matching CuBLAS and FlashAttention-3 on some workloads and outperforming baselines on others. GitHub README also says many AI companies use it in production-scale training and inference. citeturn31academia36turn31search0 | kernel engineering, CUDA, DSLs, proof-of-work | **Strong corroboration** |
| *Distilling the Knowledge in a Neural Network* | Hinton, Vinyals, Dean | 2015 | Source link citeturn28academia47 | Canonical distillation paper showing ensembles can be compressed into smaller deployable models. citeturn28academia47 | distillation | **Historical corroboration** |
| *Distillation Walkthrough* | Vlad Feinberg | 2024 | Source link citeturn9search0 | Vlad’s explanatory claim: distillation is increasingly important because it can improve quality while keeping serving latency constant. He also offers a variance-reduction interpretation. citeturn9search0 | distillation-for-serving | **Direct Vlad source** |
| *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers* | Frantar et al. | 2022 | Source link citeturn28academia44 | Introduces a one-shot PQT method for GPTs; reports accurate 3–4 bit quantization and single-GPU execution for 175B-class models with speedups over FP16. citeturn28academia44 | quantization, deployment efficiency | **Strong corroboration** |
| *SmoothQuant* | MIT & NVIDIA / Xiao et al. | 2022 | Source link citeturn29academia24 | Enables INT8 weight-and-activation quantization for large LLMs with minimal loss, up to 1.56× speedup and 2× memory reduction, including serving 530B within a single node. citeturn29academia24 | quantization, hardware efficiency | **Strong corroboration** |
| *AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration* | Lin et al. | 2023 | Source link citeturn29academia25 | Activation-aware 4-bit weight quantization; reports strong generalization and >3× speedup in its TinyChat inference framework on desktop and mobile GPUs. citeturn29academia25 | 4-bit quantization, on-device inference | **Strong corroboration** |
| *MegaBlocks: Efficient Sparse Training with Mixture-of-Experts* | Gale et al. | 2022 | Source link citeturn30academia48 | Recasts MoE training via block-sparse ops and custom GPU kernels, avoiding token dropping and reporting up to 40% training speedups over prior MoE libraries. citeturn30academia48 | MoE training, custom kernels | **Corroboration** |
| *MegaScale-Infer: Serving Mixture-of-Experts at Scale with Disaggregated Expert Parallelism* | Zhu et al. | 2025 | Source link citeturn30academia49 | Disaggregates attention and FFN modules for MoE inference and reports up to 1.9× higher per-GPU throughput than prior systems. citeturn30academia49 | MoE serving, disaggregated inference | **Corroboration** |
| *Unified Scaling Laws for Routed Language Models* | DeepMind / Clark et al. | 2022 | Source link citeturn38academia36 | Derives scaling-law treatment for routed models where parameter count and computational requirement become separate axes. citeturn38academia36 | routed models, MoE scaling | **Contextualizes** Vlad’s MoE remarks |

### Technical synthesis

The technical evidence strongly supports three ledger-ready families.

First, **inference-aware scaling is real**, not a fringe view. Kaplan gives the historical baseline; Chinchilla revises it; Sardana then pushes farther by incorporating deployment demand, and Vlad’s 2025 public talk aligns with that arc. citeturn26academia51turn27academia33turn27academia35turn37view1

Second, **serving systems and kernel engineering are first-class frontier work**. vLLM, SGLang, TensorRT-LLM, Dynamo, Pallas, ThunderKittens, OpenAI job postings, Anthropic performance roles, xAI’s inference role, and NVIDIA’s roles all point in the same direction. citeturn24academia28turn23academia48turn23search0turn23search2turn31search1turn31academia36turn10search3turn11search0turn15search1turn17search5

Third, **quantization and distillation are not “side optimizations.”** The direct Vlad sources treat them as important, and the primary literature shows why: they materially alter deployability, latency, memory footprint, and even which model sizes are economically viable. citeturn9search0turn37view1turn28academia44turn29academia24turn29academia25

## Agentic kernel and proof-of-work sources

This section focuses on sources that connect agentic coding directly to kernel optimization and low-level performance engineering. These sources matter not only for claim extraction but also for your portfolio strategy: if kernel search and inference optimization are becoming partially agentic, then “I can use agents to produce, test, and validate hardware-aware improvements” becomes a legible frontier-ready demonstration. citeturn33search1turn32academia52turn32search2turn32search1

| Title | Org or authors | Date | URL | Core claims | Relevance to Reuben’s local inference, agent governance, portfolio strategy |
|---|---|---:|---|---|---|
| *KernelEvolve: How Meta’s Ranking Engineer Agent Optimizes AI Infrastructure* | Engineering at Meta | 2026-04-02 | Source link citeturn33search1 | Meta says KernelEvolve compresses weeks of expert kernel work into hours, improved one ads inference workload by over 60% on NVIDIA GPUs, improved an ads training workload by over 25% on MTIA, and operates across NVIDIA, AMD, MTIA, and CPU targets using DSLs and low-level languages. citeturn33search1 | Strongest official evidence that agentic kernel optimization is operationally real, heterogeneous, and high-value |
| *KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta* | Meta paper | 2025 preprint, discussed for ISCA 2026 | Source link citeturn33academia45 | Frames agentic kernel coding as a graph-search problem over heterogeneous accelerators and reports 100% pass rate on KernelBench problems in its evaluation. citeturn33academia45 | Supports governance angle: automated search needs evaluation harnesses, not just prompting |
| *Humanity’s Last Hackathon* signup pages | Hugging Face organization and HF Space | May 2026 | Source links citeturn32search0turn32search1 | The event explicitly asks participants to use OpenAI Codex to optimize **Mac Metal kernels** for local inference and submit benchmarked results. citeturn32search0turn32search1 | Directly relevant to on-device inference and a public proof-of-work venue |
| *Metal-Sci: A Scientific Compute Benchmark for Evolutionary LLM Kernel Search on Apple Silicon* | Víctor Gallego | 2026-05 | Source link citeturn32academia49 | Introduces a 10-task Apple Silicon Metal benchmark plus an evolutionary LLM search harness; emphasizes held-out evaluation as a “mechanical oversight” primitive because in-distribution wins can hide wrong or non-generalizing kernels. citeturn32academia49 | High relevance to agent governance and benchmarking discipline; especially strong for “don’t trust benchmark-only wins” |
| *KForge: LLM-Driven Cross-Platform Kernel Generation for AI Accelerators* | Sereda et al. | 2026-06 | Source link citeturn32academia52 | Presents a two-agent cross-platform kernel generation loop and reports a 2.12% throughput improvement over TensorRT-LLM on one B200 inference benchmark and 5.13× geometric-mean speedup over eager or torch.compile on Intel Arc workloads. citeturn32academia52 | Strong evidence that agentic kernel generation is expanding beyond a single vendor or DSL |
| *MLSys 2026 FlashInfer AI Kernel Generation Contest* | FlashInfer / MLSys 2026 | 2026 | Source link citeturn32search2 | Official contest asks participants to create optimized CUDA kernels for Blackwell GPUs either by hand or with AI agents, with correctness and speed judged against production-derived baselines. citeturn32search2 | Excellent portfolio venue because it separately values hand-authored and agent-generated approaches |
| *ThunderKittens* GitHub + paper | HazyResearch | active; paper 2024 | Source links citeturn31search0turn31academia36 | Public framework for high-performance kernels; paper argues simple abstractions can still achieve expert-level performance and the repo says companies use it in production-scale training and inference. citeturn31search0turn31academia36 | Practical proof-of-work substrate: you can publish kernels, optimizations, and benchmarks rather than just prose |
| *Pallas: a JAX kernel language* | JAX docs | current | Source link citeturn31search1 | Officially supports custom GPU and TPU kernels from JAX. citeturn31search1 | Good for portfolio breadth if you want vendor-agnostic or TPU-adjacent kernel demos |

### Portfolio interpretation

The strongest portfolio implication is that **measurable systems work is unusually legible right now**. Public evidence now exists for agentic kernel coding competitions, official Meta production deployments, cross-platform academic frameworks, and official job postings that name inference runtimes and kernel work explicitly. That means a portfolio of benchmarks, kernels, evaluation harnesses, and infra contributions is likely more decision-relevant than a generic “AI engineer” portfolio. citeturn33search1turn32search2turn32academia52turn15search1turn12search2

The second implication is governance-related: **agentic optimization without rigorous out-of-distribution validation is dangerous**. Metal-Sci’s held-out-gate framing and Meta’s search-harness framing both support a ledger claim that evaluation harnesses are part of the real artifact, not an afterthought. citeturn32academia49turn33search1

## Claim candidates

These are **candidate ledger entries**, not canon. I have kept them short and separated by evidence status. Where the source is a Vlad-authored text or slide deck, I mark it as direct. Where the source is job-market or technical literature corroborating or constraining a claim, I mark accordingly. I do **not** attribute inferred implications to Vlad.

### Candidate claims

**claim_id:** C01  
**claim_text:** Frontier-lab pretraining work is not only about bigger models; practical serving constraints materially affect which models are worth training.  
**source:** Vlad Feinberg, *Gemini Flash Pretraining* and Princeton talk slides citeturn9search1turn37view1  
**source_type:** direct_written  
**claim_family:** inference-aware scaling  
**evidence_status:** direct  
**confidence:** high  
**why_it_matters:** This shifts the target skillset toward people who can reason jointly about model quality and serving cost.  
**next_evidence_needed:** Direct text from *How to Land a Job at a Frontier Lab* and the episode transcript.  
**action_implication:** Build artifacts that show model-quality reasoning under latency and serving constraints.

**claim_id:** C02  
**claim_text:** Real-time use cases tend to push toward smaller models than training-only scaling heuristics would suggest.  
**source:** Vlad Princeton talk slides; Sardana et al. 2024 citeturn37view1turn27academia35  
**source_type:** direct_written  
**claim_family:** inference-aware scaling  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** Supports prioritizing inference systems, latency math, and Pareto analysis.  
**next_evidence_needed:** More current empirical deployment papers from labs.  
**action_implication:** Include napkin-latency models, KV-cache math, and throughput/latency tradeoff analyses in portfolio work.

**claim_id:** C03  
**claim_text:** Hardware-focused kernel work is a particularly hot loop for current frontier research.  
**source:** Vlad Princeton talk slides citeturn37view1  
**source_type:** direct_written  
**claim_family:** kernels  
**evidence_status:** direct  
**confidence:** high  
**why_it_matters:** This is unusually actionable for a public portfolio because kernel work is externally demonstrable.  
**next_evidence_needed:** Episode transcript or blog confirmation if you want this in stronger canon form.  
**action_implication:** Prioritize custom kernel, compiler, profiling, and serving benchmarks over generic LLM app demos.

**claim_id:** C04  
**claim_text:** Quantization and distillation are central levers for improving deployability while preserving quality.  
**source:** Vlad slides and distillation post; GPTQ, SmoothQuant, AWQ citeturn37view1turn9search0turn28academia44turn29academia24turn29academia25  
**source_type:** direct_written  
**claim_family:** quantization_and_distillation  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** These are tractable public domains that also map directly to job postings.  
**next_evidence_needed:** Role-specific examples from individual labs’ public repos or papers.  
**action_implication:** Produce side-by-side benchmark suites on quantization or distillation under real serving constraints.

**claim_id:** C05  
**claim_text:** Data work, including multimodal and synthetic data, remains a major share of frontier pretraining effort.  
**source:** Vlad Princeton slides citeturn37view1  
**source_type:** direct_written  
**claim_family:** pretraining_data  
**evidence_status:** direct  
**confidence:** medium  
**why_it_matters:** Counters the myth that only flashy architecture work matters.  
**next_evidence_needed:** Full text of Vlad’s hiring post and more recent technical sources on data pipelines.  
**action_implication:** If pursuing pretraining-adjacent readiness, include data pipeline, filtering, or synthetic-data evaluation work.

**claim_id:** C06  
**claim_text:** Public frontier-lab roles increasingly reward people who can translate research ideas into scalable, efficient systems.  
**source:** Google DeepMind Research Engineer; OpenAI TL, Research Inference; Mistral Research Engineer; Cohere Research Engineer citeturn14search1turn10search3turn18search1turn19search2  
**source_type:** job_post  
**claim_family:** research_engineering  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** Strongly validates “research engineering” as a real path, not a fallback.  
**next_evidence_needed:** Hiring-manager commentary or official interview guides from labs.  
**action_implication:** Show end-to-end ownership: experiment design, implementation, evaluation, and systems deployment.

**claim_id:** C07  
**claim_text:** Open-source contributions to inference frameworks can be directly legible to frontier labs.  
**source:** OpenAI AMD GPU Enablement role; xAI inference role; Mistral OSS ML Engineer role; NVIDIA LLM Performance role citeturn12search2turn15search1turn18search0turn17search5  
**source_type:** job_post  
**claim_family:** portfolio_signal  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** Supports a portfolio strategy centered on vLLM, SGLang, Triton, TensorRT-LLM, or kernel libraries.  
**next_evidence_needed:** Interview postmortems or official hiring docs on OSS weighting.  
**action_implication:** Contribute non-trivial PRs, benchmarks, docs, or kernels to public serving stacks.

**claim_id:** C08  
**claim_text:** KV-cache management is a first-class systems problem in modern LLM serving.  
**source:** vLLM PagedAttention; SGLang; NVIDIA Edge-LLM role; xAI inference role citeturn24academia28turn23academia48turn17search4turn15search1  
**source_type:** paper  
**claim_family:** kv_cache  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** Excellent target for proving systems depth.  
**next_evidence_needed:** Production case studies from more labs.  
**action_implication:** Build or benchmark prefix caching, paged KV, eviction, or disaggregated-cache systems.

**claim_id:** C09  
**claim_text:** Agentic kernel optimization is moving from novelty to production and competition settings.  
**source:** Meta KernelEvolve; MLSys FlashInfer contest; Humanity’s Last Hackathon; KForge citeturn33search1turn32search2turn32search1turn32academia52  
**source_type:** docs  
**claim_family:** agentic_kernel_optimization  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** Creates a new public proof-of-work lane for frontier-lab-readiness.  
**next_evidence_needed:** More independent replications on public benchmarks.  
**action_implication:** Publish agent loops that generate, benchmark, and validate kernels with strong oversight.

**claim_id:** C10  
**claim_text:** Evaluation harness quality matters as much as raw kernel speed because generated kernels can silently fail or overfit benchmark conditions.  
**source:** Metal-Sci; Meta KernelEvolve framing citeturn32academia49turn33search1  
**source_type:** benchmark  
**claim_family:** evaluation_and_governance  
**evidence_status:** inference  
**confidence:** medium  
**why_it_matters:** This is especially relevant to agent governance and trust in automated optimization.  
**next_evidence_needed:** More production postmortems or benchmark analyses.  
**action_implication:** Treat held-out validation, numerical checks, and stability tests as part of the artifact.

**claim_id:** C11  
**claim_text:** MoE systems introduce distinct training and serving optimization problems that justify separate expertise.  
**source:** Unified Scaling Laws for Routed Language Models; MegaBlocks; MegaScale-Infer; NVIDIA Edge-LLM role citeturn38academia36turn30academia48turn30academia49turn17search4  
**source_type:** paper  
**claim_family:** moe  
**evidence_status:** corroborated  
**confidence:** high  
**why_it_matters:** MoE fluency is a differentiated systems signal, especially as routed models proliferate.  
**next_evidence_needed:** More public reports from labs on MoE inference deployment.  
**action_implication:** Build MoE-focused benchmarks or writeups on expert routing, expert parallelism, and serving economics.

**claim_id:** C12  
**claim_text:** It is risky to infer that frontier-lab-readiness requires a PhD or heavy publications for all technical roles.  
**source:** Public job postings emphasize systems, engineering, open-source, and practical large-scale ML experience; Google DeepMind RE and OpenAI/Anthropic/xAI roles do not uniformly require a PhD. citeturn14search1turn10search3turn11search0turn12search2turn15search1  
**source_type:** job_post  
**claim_family:** career_strategy  
**evidence_status:** contextualized  
**confidence:** medium  
**why_it_matters:** Useful negative constraint against overfitting on academic prestige as the only route.  
**next_evidence_needed:** Hiring data beyond public postings.  
**action_implication:** Build empirical proof-of-work instead of assuming degree signaling is sufficient or necessary.

## Claims needing caution

These claims are plausible, and some are directionally supported, but they should **not** be promoted to canon without stronger evidence.

| Claim requiring caution | Why caution is needed | What would upgrade it |
|---|---|---|
| “Vlad explicitly says X, Y, Z in the Peterman Pod episode.” | I confirmed episode metadata and timestamp structure, but not a browsable official transcript in this pass. citeturn8search0turn35view0 | Official transcript text or manual video review with precise timestamping |
| “The blog *How to Land a Job at a Frontier Lab* makes claim X verbatim.” | I verified the post is linked from the episode and appears to exist, but I did not directly ingest the post body here. citeturn8search0turn5search1 | Direct fetch of the post and line-level extraction |
| “Kernel engineering is the single best route into a frontier lab.” | Kernel work is clearly valuable, but public postings also reward data, evaluations, distributed training, post-training, and general research engineering. citeturn11search1turn14search1turn18search1turn19search2 | Role-by-role hiring outcomes or manager interviews |
| “Open-source vLLM/SGLang/Triton work will reliably get interviews.” | Job postings make this legible, but they do not guarantee selection, leveling, or interview conversion. citeturn12search2turn15search1turn17search5 | Interview guides, recruiter commentary, or candidate outcome data |
| “Inference-aware scaling universally means smaller models are better.” | Sardana et al. argue this under substantial inference demand; the optimum depends on demand forecasts, costs, and law fit quality. Vlad’s slides also note badness of fit and forecastability limits. citeturn27academia35turn37view1 | More recent multi-lab empirical scaling studies |
| “Agentic kernel systems can be trusted if they top benchmarks.” | Metal-Sci and Meta’s harness framing suggest the opposite: evaluation design remains essential because success can be benchmark-local or numerically brittle. citeturn32academia49turn33search1 | More benchmark-to-production transfer studies |
| “Public job posts fully describe what frontier labs really value.” | Public postings are incomplete and often sanitized; secret or implicit signals are not fully observable. citeturn11search1turn15search1 | Hiring committee commentary or internal interview guidance |

### Open questions and limitations

The largest remaining gap is direct ingestion of Vlad’s two named primary sources: the full text of **“How to Land a Job at a Frontier Lab”** and the full **Peterman Pod transcript**. Until those are directly extracted, the safest canon is built from Vlad’s **Gemini Flash Pretraining** post, the **Princeton slide deck**, and then cross-validated using **official job postings** and **primary systems papers/docs**. citeturn9search1turn36view0turn10search3turn11search0turn24academia28turn23academia48

A secondary limitation is organization coverage. I obtained strong official public signals from Google DeepMind, OpenAI, Anthropic, xAI, Mistral, Cohere, and NVIDIA, but I did **not** recover equally strong official role-detail pages for Meta Superintelligence Labs or Thinking Machines Lab in this pass. For Meta, official team career pages were accessible but many role-detail pages were login-gated. For Thinking Machines, I recovered official product and company pages but not a clean official careers page through the browsing path used here. citeturn16search0turn16search1turn22search2turn21search0