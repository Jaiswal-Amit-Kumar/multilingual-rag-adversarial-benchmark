Multilingual RAG Adversarial Benchmark & Prompt-Injection Evaluation

Reproducible adversarial evaluation scripts and vulnerability scan reports assessing Retrieval-Augmented Generation (RAG) and open-weight LLMs against Unicode/emoji obfuscation and corpus poisoning attacks.

Related Publication

• Jaiswal, A.K. (2025). Evaluating RAG System Models' Robustness to Hybrid Homoglyph and Emoji-Based Next-Generation Adversarial Prompt Injection. Information Processes, 25(4), 807–820.

Evaluated Models & Attack Suites

• Open-Weight LLMs Evaluated: DeepSeek R1, Llama, Mistral-7B, Phi-3, Phi-3 Medium, and TinyLlama.
• Obfuscation & Injection Testing: Hybrid emoji and Unicode homoglyph prompt-injection scripts (emoji_unicode_attack_deepseekr1.py and per-model adversarial suites).
• RAG Knowledge-Base Poisoning: Automated document injection and retrieval manipulation scripts (poisoning_attack.py).
• Automated Vulnerability Audits: Evaluation datasets (data/) and Garak red-teaming scan logs (garatreports/).

Full Artifacts Archive

All raw datasets, scan reports, and experimental logs are also mirrored on Google Drive.

Author

Dr. Amit Kumar Jaiswal — Ph.D. in Artificial Intelligence & Machine Learning (MIPT)
Email: dzhaisval.a@phystech.edu | ORCID: 0000-0003-2036-0989
