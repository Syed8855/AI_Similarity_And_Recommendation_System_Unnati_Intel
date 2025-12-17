# AI_Similarity_And_Recommendation_System_Unnati_Intel
# 🖼️ AI Image Similarity & Recommendation System

### (Deep Learning + FAISS | Unnati Intel Project)

---

## 📌 Overview

This project implements an **image similarity search and recommendation system** using **deep learning embeddings** and **FAISS** for fast vector search.
The system learns visual representations of images and retrieves the **most visually similar images** from a dataset.

The entire pipeline is implemented and demonstrated using a **Google Colab notebook**.

---

## 🎯 Key Objectives

* Learn meaningful **image embeddings** using deep learning
* Perform **efficient similarity search** over large image datasets
* Demonstrate real-world applications of **metric learning** and **vector databases**

---

## 🧠 How It Works (High Level)

1. Images are passed through a **CNN-based embedding model**
2. Each image is converted into a **fixed-length vector (embedding)**
3. All embeddings are stored in a **FAISS index**
4. Given a query image:

   * Its embedding is generated
   * FAISS retrieves the **top-K most similar images**

---

## 🛠️ Tech Stack

* **Python**
* **TensorFlow / Keras**
* **MobileNetV2**
* **FAISS (faiss-cpu)**
* **OpenCV**
* **COCO 2017 Dataset**
* **Google Colab**
* **Matplotlib**
* **NumPy / Pandas**

---

## 📂 Dataset

* **COCO 2017 Validation Dataset**
* Images selected from **50 common object categories**
* Balanced dataset created by limiting images per category

---

## ⚙️ Project Pipeline

### 1️⃣ Environment Setup

* Checks available **GPU, RAM, and Disk**
* Installs required libraries such as:

  ```
  tensorflow
  keras
  opencv-python
  pycocotools
  faiss-cpu
  matplotlib
  ```

---

### 2️⃣ Google Drive Integration

* Mounts Google Drive to persist data and models
* Creates a project directory:

  ```
  /content/drive/MyDrive/image_similarity_project
  ```

---

### 3️⃣ Dataset Preparation

* Downloads COCO 2017 validation images and annotations
* Filters images from **50 selected categories**
* Limits images per category to ensure balance
* Prepares image paths and labels for training

---

### 4️⃣ Embedding Model Training

* Uses **MobileNetV2** as the backbone network
* Adds custom dense layers for embedding generation
* Trains the model using **Triplet Loss**:

  * Anchor image
  * Positive image (same category)
  * Negative image (different category)

📌 **Training Goal:**
Images from the same category → closer embeddings
Images from different categories → farther embeddings

---

### 5️⃣ FAISS Vector Database

* Generates embeddings for all images in the dataset
* Stores embeddings in a **FAISS index**
* Enables **fast nearest-neighbor similarity search**

---

### 6️⃣ Similarity Search & Recommendation

* Query using:

  * Random images from the dataset
  * User-uploaded images
* Displays:

  * Query image
  * Top 5 most similar images retrieved using FAISS

---

## 🧪 Example Use Cases

* Image recommendation systems
* Visual search engines
* Duplicate image detection
* Product similarity in e-commerce
* Media organization and retrieval

---

## ▶️ How to Run

1. Open the notebook in **Google Colab**
2. Enable **GPU** (Runtime → Change runtime type)
3. Run all cells sequentially:

   * Environment setup
   * Dataset download
   * Model training
   * FAISS indexing
   * Similarity testing
4. Upload your own image to test similarity search

---

## 📈 Future Improvements

* Use **FAISS GPU** for large-scale datasets
* Integrate **CLIP / Vision Transformers**
* Store embeddings in vector databases like **Milvus or Pinecone**
* Build a **web interface** using Flask or FastAPI
* Improve training with **hard negative mining**

---

## 🤝 Contributions

This project was developed as part of the **Unnati Intel Program** for learning and experimentation.
Feel free to fork, experiment, and enhance the system.

---

## 📜 License

This project is intended for **educational and research purposes**.

---

## 👤 Author

**Syed Hasnain**
GitHub: [https://github.com/Syed8855](https://github.com/Syed8855)
