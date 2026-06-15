# 📚 Multi-PDF Knowledge Assistant

A powerful Retrieval-Augmented Generation (RAG) application that allows you to ask questions about multiple PDF documents using advanced AI models and semantic search.

## Features

- 📄 **Multi-PDF Support**: Process and analyze multiple PDF documents simultaneously
- 🤖 **AI-Powered Q&A**: Get intelligent answers using LangChain and Groq's LLaMA model
- 🔍 **Semantic Search**: Uses HuggingFace embeddings for accurate document retrieval
- 💾 **Vector Database**: ChromaDB for efficient similarity search and caching
- 🧠 **Context-Aware Responses**: Maintains chat history for context-aware conversations
- 🎨 **User-Friendly Interface**: Built with Streamlit for an intuitive chat experience

## Tech Stack

- **LangChain**: Framework for building LLM applications
- **Streamlit**: Web interface for the application
- **Groq LLaMA 3.3**: High-performance language model
- **HuggingFace**: Embeddings model (BAAI/bge-small-en-v1.5)
- **ChromaDB**: Vector database for document embeddings
- **PyPDF**: PDF document loading and parsing

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Mohangattu/Multi---PDF-knowledge-assistant.git
cd Multi---PDF-knowledge-assistant
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your Groq API key:
```
GROQ_API_KEY=your_groq_api_key_here
```

Get your Groq API key from [Groq Console](https://console.groq.com)

## Usage

### 1. Prepare Your PDFs
Add your PDF files to the `data/` directory:
```
data/
├── document1.pdf
├── document2.pdf
└── document3.pdf
```

### 2. Ingest Documents
Process the PDFs and create embeddings:
```bash
python ingest.py
```

This will:
- Load all PDFs from the `data/` directory
- Split documents into chunks (1000 characters with 200 character overlap)
- Generate embeddings using HuggingFace
- Store vectors in ChromaDB

### 3. Run the Application
Start the Streamlit application:
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### 4. Ask Questions
- Type your question in the chat input
- The assistant will retrieve relevant document chunks and generate an answer
- Chat history is maintained for context-aware responses

## Project Structure

```
Multi-PDF Knowledge Assistant/
├── app.py                 # Streamlit web interface
├── ingest.py             # Document loading and embedding pipeline
├── rag.py                # RAG assistant and LLM configuration
├── requirements.txt      # Python dependencies
├── data/                 # Directory for PDF files
├── db/
│   └── chroma_db/       # Vector database storage
└── README.md            # Project documentation
```

## How It Works

1. **Document Ingestion**: PDFs are loaded and split into manageable chunks
2. **Embedding Generation**: Each chunk is converted to embeddings using HuggingFace models
3. **Vector Storage**: Embeddings are stored in ChromaDB for quick retrieval
4. **Query Processing**: User questions are converted to embeddings and matched against stored vectors
5. **Context Retrieval**: Top 4 most relevant chunks are retrieved based on similarity
6. **Answer Generation**: The LLM generates answers based on retrieved context and chat history

## Configuration

### Adjust Chunking Parameters
Edit `ingest.py` to modify:
- `chunk_size`: Size of text chunks (default: 1000)
- `chunk_overlap`: Overlap between chunks (default: 200)

### Retrieve Different Number of Documents
Edit `rag.py` to modify:
- `search_kwargs={"k": 4}`: Number of retrieved documents (default: 4)

### Change the Model
Edit `rag.py` to use different Groq models:
- Available models: `llama-3.3-70b-versatile`, `mixtral-8x7b-32768`, etc.

## Troubleshooting

### No results returned
- Ensure PDFs are in the `data/` directory
- Run `python ingest.py` to process documents
- Check that ChromaDB directory is not empty

### API Key errors
- Verify `GROQ_API_KEY` is set in `.env` file
- Ensure the key is valid from Groq console

### Memory issues with large PDFs
- Reduce `chunk_size` in `ingest.py`
- Process PDFs in batches
- Consider using a more efficient embedding model

## Future Enhancements

- Support for additional document formats (DOCX, TXT, etc.)
- Streaming responses for faster perceived performance
- Advanced document filtering and metadata handling
- Performance optimizations with indexing
- Multi-language support

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Author

Mohan Gattu

## Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

---

**Built with ❤️ using LangChain, Streamlit, and Groq**
