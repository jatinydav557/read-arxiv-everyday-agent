# Attention Is All You Need

**Authors:** Vaswani, Ashish; Shazeer, Noam; Parmar, Niki; Uszkoreit, Jakob; Jones, Llion; Gomez, Aidan N.; Kaiser, Lukasz; Polosukhin, Illia
**Publication Date:** 2017/06/12
**DOI:** 

**What the paper does (in plain English)**  
The authors introduced a brand‑new neural network called the **Transformer**.  
It was built to translate text (and later many other language tasks) by using **only attention**—no older tricks like “recurrent” or “convolutional” layers. Because it can look at many words at once, it trains faster and gives better translation scores.

---

### Key ideas

| Concept | What it means for a beginner |
|--------|-----------------------------|
| **Encoder–Decoder** | Two parts of a translation model: the encoder reads the input sentence, the decoder writes the translated sentence. |
| **Attention** | A way for the decoder to “peek” at the encoder’s output and decide which words to focus on when producing the next word. |
| **Recurrent / Convolutional layers** | Old ways of processing sentences word‑by‑word (recurrent) or using sliding windows (convolutional). They’re slower and harder to parallelize. |
| **Transformer** | A network that uses *only* attention. No step‑by‑step or sliding‑window layers. |
| **Parallelizable** | The Transformer can handle many words at the same time, so training is much faster. |
| **BLEU** | A numeric score that tells how close the machine’s translation is to a human translation. |

---

### How it worked out

| Task | Old best score | Transformer score |
|-----|---------------|------------------|
| English → German (WMT 2014) | ~26 BLEU | **28.4** BLEU |
| English → French (WMT 2014) | ~40 BLEU | **41.8** BLEU |

- The Transformer beat the best previous single‑model results by a couple of points.
- It trained in only a few days on 8 GPUs—much cheaper than older models.
- It also performed well on other language tasks, even with limited data.

---

### Why it matters

1. **Simplicity wins** – A single, attention‑only architecture outperforms more complex, layered models.  
2. **Speed & scalability** – Parallel processing means faster training and inference.  
3. **Foundation for modern NLP** – The Transformer design is the backbone of today’s giants like GPT, BERT, and many others.

---

### Bottom line for a beginner

Think of the Transformer as a super‑efficient translator that uses a clever “look‑back” mechanism (attention) to decide what to write next. Because it doesn’t need to process words one by one, it learns faster, works better, and has become the standard building block for almost all modern language AI systems.