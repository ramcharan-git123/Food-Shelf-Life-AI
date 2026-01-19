# 🥗 Food Shelf-Life AI - RAG-Powered Storage Advisor

A complete AI-powered system for determining food shelf-life and storage methods using Retrieval-Augmented Generation (RAG) architecture with FAISS vector database.

## 🌟 Features

- **RAG Architecture**: Retrieval-Augmented Generation for accurate, context-aware responses
- **FAISS Vector Database**: Fast and efficient similarity search for food storage information
- **Sentence Transformers**: State-of-the-art embeddings for semantic understanding
- **Streamlit Frontend**: Beautiful, interactive web interface
- **Modular Design**: Clean, maintainable codebase with separation of concerns

## 📁 Project Structure

```
Food Shelf-Life AI/
├── src/                    # Core source code
│   ├── __init__.py
│   ├── data_ingestion.py  # Data loading and preprocessing
│   ├── embeddings.py      # Text embedding generation
│   ├── vector_store.py    # FAISS vector database operations
│   └── rag.py             # RAG engine (retrieval + generation)
├── utils/                  # Utility scripts
│   ├── __init__.py
│   └── initialize_db.py   # Database initialization script
├── data/                   # Data files
│   └── food_storage_rules.txt
├── vector_db/              # FAISS index storage (auto-generated)
├── models/                 # Model storage (optional)
├── app.py                  # Streamlit frontend application
├── rag_engine.py           # RAG system wrapper
└── requirements.txt        # Python dependencies
```

## 🚀 Quick Start

### 1. Installation

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Initialize Vector Database

Before running the app for the first time, initialize the FAISS vector database:

```bash
python utils/initialize_db.py
```

This will:
- Load food storage rules from `data/food_storage_rules.txt`
- Generate embeddings using sentence transformers
- Build and save the FAISS vector index

To force rebuild the database:
```bash
python utils/initialize_db.py --force-rebuild
```

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## 💻 Usage

1. **Enter Food Details**: Input the food item name (e.g., "Cooked rice", "Milk", "Bread")
2. **Select Conditions**: Choose climate condition, storage type, and packaging
3. **Specify Duration**: Enter storage duration (e.g., "10 hours", "1 day")
4. **Get Assessment**: Click "Run Food Safety Assessment" to get:
   - Risk level (HIGH/MEDIUM/LOW)
   - Storage recommendations
   - Policy references

## 🏗️ Architecture

### RAG Pipeline

1. **Data Ingestion** (`src/data_ingestion.py`)
   - Loads food storage rules from text files
   - Preprocesses and chunks documents for better retrieval

2. **Embedding Generation** (`src/embeddings.py`)
   - Uses Sentence Transformers (`all-MiniLM-L6-v2`)
   - Converts text to high-dimensional vectors
   - Normalizes embeddings for cosine similarity

3. **Vector Storage** (`src/vector_store.py`)
   - FAISS IndexFlatIP for fast similarity search
   - Stores embeddings and metadata
   - Persists index to disk for reuse

4. **RAG Engine** (`src/rag.py`)
   - Retrieves relevant context based on query
   - Assesses risk using retrieved information
   - Generates recommendations with policy references

### Components

- **EmbeddingModel**: Manages sentence transformer embeddings
- **FAISSVectorStore**: Handles vector database operations
- **RAGEngine**: Orchestrates retrieval and generation
- **DataIngestion**: Loads and preprocesses documents

## 📦 Dependencies

- `streamlit` - Web application framework
- `faiss-cpu` - Vector similarity search
- `sentence-transformers` - Text embeddings
- `transformers` - Hugging Face transformers
- `torch` - PyTorch for ML models
- `numpy` - Numerical operations
- `pandas` - Data manipulation

See `requirements.txt` for complete list and versions.

## 🔧 Configuration

### Embedding Model

Default model: `all-MiniLM-L6-v2` (fast, 384 dimensions)

To use a different model, modify `src/embeddings.py`:
```python
embedding_model = EmbeddingModel(model_name="all-mpnet-base-v2")  # Slower but better quality
```

### Retrieval Parameters

Adjust number of retrieved documents in `rag.py`:
```python
results = rag_engine.generate_response(query, k=5)  # Retrieve top 5 documents
```

## 📝 Adding New Data

To add more food storage rules:

1. Edit `data/food_storage_rules.txt`
2. Add one rule per line
3. Rebuild the database:
   ```bash
   python utils/initialize_db.py --force-rebuild
   ```

## 🎯 Future Enhancements

- Integration with live food safety APIs (WHO, FSSAI, FDA)
- Machine learning-based spoilage prediction
- Multi-language support
- Image recognition for food identification
- Mobile app integration

## 📄 License

This project is for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or suggestions, please open an issue on the repository.

---

**Built with ❤️ using RAG, FAISS, and Streamlit**
