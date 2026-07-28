
# 🪪 CrossDoc-VLM

> **A Transformer-based Vision Language Model (VLM) for Cross-Document Identity Verification using Qwen2.5-VL, LoRA Fine-Tuning, and Synthetic Multimodal Datasets.**

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.6+-red.svg)
![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-yellow.svg)
![Qwen2.5-VL](https://img.shields.io/badge/Qwen2.5--VL-Multimodal-success.svg)
![LoRA](https://img.shields.io/badge/PEFT-LoRA-orange.svg)
![Unsloth](https://img.shields.io/badge/Framework-Unsloth-purple.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

# 📖 Overview

**CrossDoc-VLM** is a Vision Language Model (VLM) that performs **cross-document identity verification** by jointly reasoning over multiple identity documents.

Instead of manually comparing names, dates of birth, and facial information across multiple documents, CrossDoc-VLM uses **Qwen2.5-VL** fine-tuned with **LoRA (Low-Rank Adaptation)** to determine whether the uploaded documents belong to the same individual.

The project aims to automate identity verification workflows commonly found in:

- 🏦 Banking KYC
- 💳 FinTech onboarding
- 📱 Telecom eKYC
- 🛂 Immigration & Visa Processing
- 🏥 Hospital Registration
- 🎓 University Admissions
- 🛡 Fraud Detection Systems

---

# 🎯 Problem Statement

Identity verification is one of the most critical steps in customer onboarding.

Organizations often receive multiple identity documents such as:

- Aadhaar Card
- PAN Card
- Passport
- Driving License

Manual verification requires comparing:

- Person Name
- Date of Birth
- Gender
- Photograph
- Address
- Other identity attributes

This process is:

- Time-consuming
- Expensive
- Error-prone
- Difficult to scale

CrossDoc-VLM automates this workflow using Vision Language Models.

---

# ✨ Features

- 🧠 Multimodal Document Understanding
- 📄 Cross-Document Identity Matching
- 👤 Synthetic Face Generation
- 🏷 OCR-style Text Variations
- ⚡ LoRA Fine-Tuning
- 🖼 Multi-image Reasoning
- 📊 Explainable Verification Results
- 🚀 Lightweight PEFT Training
- 📚 Synthetic Dataset Generation
- 🤖 Powered by Qwen2.5-VL

---

# 🛠 Tech Stack

| Component | Technology | Purpose |
|------------|------------|---------|
| **Programming Language** | Python | Core Development |
| **Vision Language Model** | Qwen2.5-VL | Multimodal Reasoning |
| **Fine-Tuning** | LoRA (PEFT) | Parameter Efficient Training |
| **Framework** | Unsloth | Fast Fine-Tuning |
| **Deep Learning** | PyTorch | Model Training |
| **Transformers** | HuggingFace | Model Loading |
| **Image Processing** | Pillow, OpenCV | Dataset Generation |
| **Synthetic Data** | Faker | Identity Generation |
| **Dataset Format** | JSONL | Conversation Dataset |

---

# 🧠 Why CrossDoc-VLM?

Traditional OCR systems only extract text.

They cannot reason across multiple documents.

CrossDoc-VLM understands:

- Document layouts
- Text
- Faces
- Relationships
- Cross-document consistency

Instead of simply reading documents, the model reasons whether they belong to the same identity.

---

# 🏗 System Architecture

```text
                 Identity Documents
          (Aadhaar / PAN / Passport / DL)
                         │
                         ▼
                Image Preprocessing
                         │
                         ▼
               Qwen2.5-VL Processor
                         │
                         ▼
          Image Tensor + Prompt Tokens
                         │
                         ▼
                 Vision Encoder
                         │
                         ▼
                Visual Embeddings
                         │
                         ▼
                Language Model
                         │
                         ▼
             Cross-Document Reasoning
                         │
                         ▼
             Identity Verification Result
```

---

# 🔄 Training Pipeline

```text
Synthetic Dataset
        │
        ▼
Conversation Formatting
        │
        ▼
Image Preprocessing
        │
        ▼
Processor
        │
        ▼
Qwen2.5-VL
        │
        ▼
LoRA Adapter Training
        │
        ▼
Fine-Tuned CrossDoc-VLM
```

---

# 🔍 Inference Pipeline

```text
Upload Multiple Documents
            │
            ▼
      Image Processing
            │
            ▼
    Qwen2.5-VL Processor
            │
            ▼
 Vision Encoder + LLM
            │
            ▼
 Cross-Document Reasoning
            │
            ▼
 Explainable Verification Result
```

---

# 📂 Project Structure

```text
CrossDoc-VLM/
│
├── dataset_generator.py          # Generates synthetic multimodal dataset
├── train.ipynb                   # LoRA fine-tuning notebook
├── inference.ipynb               # Model inference
│
├── crossdoc_dataset/
│   ├── train/
│   ├── validation/
│   ├── test/
│   ├── train.jsonl
│   ├── validation.jsonl
│   └── test.jsonl
│
├── outputs/
│   ├── checkpoints/
│   ├── lora_adapter/
│   └── logs/
│
├── requirements.txt
└── README.md
```

---

# 📚 Dataset

The dataset is synthetically generated to simulate real-world identity verification scenarios.

Each training sample contains:

- Multiple identity document images
- User prompt
- Assistant response
- Verification label
- Confidence score

Supported document types:

- Aadhaar Card
- PAN Card
- Passport
- Driving License

Dataset format:

```json
{
  "images": [
    "aadhaar.jpg",
    "pan.jpg",
    "passport.jpg"
  ],
  "messages": [
    {
      "role":"user",
      "content":"Do these documents belong to the same person?"
    },
    {
      "role":"assistant",
      "content":"Yes. The names, DOB and facial appearance are consistent."
    }
  ]
}
```

---

# ⚙ Model Configuration

| Parameter | Value |
|-----------|-------|
| Base Model | Qwen2.5-VL |
| Fine-Tuning | LoRA |
| Framework | Unsloth |
| Precision | 4-bit Quantization |
| Rank (r) | 16 |
| LoRA Alpha | 16 |
| Dropout | 0 |
| Optimizer | AdamW |
| Training Type | PEFT |

---

# ✅ Sample Output

```json
{
    "decision": "Same Person",
    "confidence": "98.7%",
    "reasoning": [
        "Names are consistent across all documents.",
        "Dates of birth match.",
        "Facial appearance is visually consistent.",
        "No conflicting identity attributes detected."
    ]
}
```

---

# ❌ Another Example

Input:

```
Aadhaar
PAN
Driving License
```

Output:

```json
{
    "decision": "Different Person",
    "confidence": "96.3%",
    "reasoning": [
        "Name mismatch detected.",
        "Date of Birth differs.",
        "Facial features appear inconsistent."
    ]
}
```

---

---

# 📊 Evaluation Metrics

The model can be evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Human Evaluation

---

# 🧠 Model Components

## Vision Encoder

Responsible for understanding:

- Faces
- Document Layout
- Images
- Visual Features

---

## Language Model

Responsible for:

- Understanding prompts
- Cross-document reasoning
- Decision generation
- Explainable responses

---

## LoRA Adapter

Instead of updating billions of parameters,

LoRA trains only lightweight adapter layers.

Benefits:

- Faster training
- Lower GPU memory usage
- Parameter-efficient fine-tuning
- Easy deployment

---



---

# 💼 Real-World Applications

CrossDoc-VLM can be integrated into:

🏦 Banking

- Customer onboarding
- Loan verification
- KYC automation

---

💳 FinTech

- Digital identity verification
- Fraud prevention
- Account opening

---

🛂 Government

- Passport verification
- Immigration
- Citizen identity verification

---

🏥 Healthcare

- Patient identity verification
- Hospital registration

---

🎓 Education

- Student admissions
- Certificate verification

---

📱 Telecom

- SIM card eKYC
- Customer verification

---



---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve CrossDoc-VLM:

- Fork the repository
- Create a feature branch
- Commit your changes
- Push to your branch
- Open a Pull Request

---

# 🙏 Acknowledgements

This project is built using the following amazing open-source technologies:

- **Qwen Team** — Qwen2.5-VL Vision Language Model
- **Unsloth** — Fast LoRA Fine-Tuning
- **HuggingFace** — Transformers & PEFT
- **PyTorch** — Deep Learning Framework
- **OpenCV** — Image Processing
- **Pillow (PIL)** — Image Rendering
- **Faker** — Synthetic Identity Generation

---

# ⭐ Project Highlights

- 🚀 Transformer-based Vision Language Model
- 🧠 Cross-document identity reasoning
- ⚡ LoRA parameter-efficient fine-tuning
- 📚 Synthetic multimodal dataset generation
- 👤 Multi-document identity verification
- 📊 Explainable AI predictions
- 🏦 Real-world KYC automation use case

---

# ❤️ Support

If you found this project useful,

⭐ Consider giving this repository a Star.

It helps others discover the project and motivates future development.

---

<div align="center">

# 🪪 CrossDoc-VLM

### A Vision Language Model for Cross-Document Identity Verification

**Built using Qwen2.5-VL • LoRA • Unsloth • PyTorch • Hugging Face**

⭐ Star the repository if you found it useful!

Made with ❤️ for the AI & Open Source Community.

</div>
